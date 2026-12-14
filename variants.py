"""Additional numerical kernels. Each registered signature is a reproducible example."""

import math, inspect, tempfile, itertools, cmath, binascii, decimal, heapq
from fractions import Fraction
from collections import Counter
import numpy as np
from numpy import asarray as ar, linspace as grid, pi
from numpy.polynomial import Polynomial as Poly, Chebyshev as Cheb
from scipy import (
    linalg as la,
    sparse,
    integrate as it,
    interpolate as ip,
    special as sp,
    stats,
    signal,
    fft,
    optimize as opt,
    odr,
)
from scipy.sparse import linalg as sl
import pywt
from inputs import expression, points

items = {}


def entry(key, title):
    def attach(f):
        defaults = {k: p.default for k, p in inspect.signature(f).parameters.items()}
        assert key not in items
        items[key] = (title, f, defaults)
        return f

    return attach


A = [[4.0, 1.0, 0.0], [1.0, 4.0, 1.0], [0.0, 1.0, 4.0]]
b = [1.0, 2.0, 3.0]
table0 = "0 1;1 2;2 5;3 10"


def checked(r):
    if not r.success:
        raise ArithmeticError(r.message)
    return r.x


@entry("1.2a", "Perturbation and conditioning")
def errors(matrix=A, rhs=b, delta=[0, 0, 1e-6]):
    """Relative perturbation, relative solution change and 2-norm condition number."""
    x = la.solve(matrix, rhs)
    u = la.solve(matrix, ar(rhs) + delta)
    return dict(
        input_change=la.norm(delta) / la.norm(rhs),
        output_change=la.norm(u - x) / la.norm(x),
        condition=np.linalg.cond(matrix),
    )


@entry("2.1a", "Pivoted Gauss-Jordan inverse and solution")
def gj(matrix=A, rhs=b):
    M = np.c_[matrix, np.eye(len(matrix)), rhs].astype(float)
    for i in range(len(M)):
        j = i + abs(M[i:, i]).argmax()
        if M[j, i] == 0:
            raise la.LinAlgError("Singular")
        M[[i, j]] = M[[j, i]]
        M[i] /= M[i, i]
        v = M[:, i].copy()
        v[i] = 0
        M -= v[:, None] * M[i]
    return dict(inverse=M[:, len(M) : -1], solution=M[:, -1])


@entry("2.3a", "Pivoted Crout LU, multiple solves, determinant and inverse")
def crout(matrix=A, rhs=[[1, 2], [2, 4], [3, 6]]):
    """P A = L U. U has unit diagonal."""
    M = ar(matrix, float).copy()
    P = np.eye(len(M))
    sign = 1
    for k in range(len(M)):
        j = k + abs(M[k:, k]).argmax()
        if j != k:
            sign *= -1
        M[[j, k]] = M[[k, j]]
        P[[j, k]] = P[[k, j]]
        if not M[k, k]:
            raise la.LinAlgError("Singular")
        M[k, k + 1 :] /= M[k, k]
        M[k + 1 :, k + 1 :] -= np.outer(M[k + 1 :, k], M[k, k + 1 :])
    L = np.tril(M)
    U = np.triu(M, 1) + np.eye(len(M))
    inv = la.solve_triangular(U, la.solve_triangular(L, P, lower=True))
    return dict(
        P=P,
        L=L,
        U=U,
        determinant=sign * np.prod(M.diagonal()),
        inverse=inv,
        solution=inv @ rhs,
    )


@entry("2.4a", "Thomas tridiagonal elimination")
def thomas(lower=[1, 1], diagonal=[4, 4, 4], upper=[1, 1], rhs=b):
    d = ar(diagonal, float).copy()
    v = ar(rhs, float).copy()
    for i in range(1, len(d)):
        if not d[i - 1]:
            raise ValueError("Thomas requires nonzero pivots")
        s = lower[i - 1] / d[i - 1]
        d[i] -= s * upper[i - 1]
        v[i] -= s * v[i - 1]
    for i in reversed(range(len(d))):
        if not d[i]:
            raise ValueError("Zero pivot")
        if i < len(d) - 1:
            v[i] -= upper[i] * v[i + 1]
        v[i] /= d[i]
    return v


@entry("2.4b", "General banded system")
def band(ab=[[0, 1, 1], [4, 4, 4], [1, 1, 0]], l=1, u=1, rhs=b):
    """Store A[i,j] in ab[u+i-j,j]."""
    return la.solve_banded((l, u), ab, rhs)


@entry("2.5a", "Iterative mixed precision correction")
def refine(matrix=A, rhs=b, steps=4):
    factors = la.lu_factor(ar(matrix, "f"))
    x = la.lu_solve(factors, ar(rhs, "f")).astype(float)
    history = []
    for _ in range(steps):
        r = ar(rhs) - matrix @ x
        history.append(la.norm(r))
        x += la.lu_solve(factors, r.astype("f"))
    return dict(x=x, residuals=history)


@entry("2.6a", "Golub-Reinsch SVD and pseudoinverse")
def svd(matrix=A):
    u, s, v = la.svd(matrix, full_matrices=False, lapack_driver="gesvd")
    inv, rank = la.pinv(matrix, return_rank=True)
    return dict(U=u, S=s, Vh=v, pseudoinverse=inv, rank=rank)


@entry("2.7a", "Sparse PCG, GMRES, BiCGSTAB and SOR")
def krylov(matrix=A, rhs=b, method="pcg", omega=1.1, tol=1e-10):
    """Select pcg, gmres, bicgstab or sor. PCG assumes positive definiteness."""
    M = sparse.csr_matrix(matrix, dtype=float)
    d = M.diagonal()
    if method == "sor":
        x = np.zeros(len(rhs))
        for _ in range(10000):
            for i in range(len(x)):
                x[i] += omega * (rhs[i] - (M.getrow(i) @ x)[0]) / d[i]
            if la.norm(M @ x - rhs) < tol:
                return x
        raise ArithmeticError("SOR did not converge")
    x, info = {"pcg": sl.cg, "gmres": sl.gmres, "bicgstab": sl.bicgstab}[method](
        M, rhs, M=sparse.diags(1 / d), rtol=tol
    )
    if info:
        raise ArithmeticError(info)
    return x


@entry("2.8a", "Quadratic-cost Vandermonde via divided differences")
def vandermonde(table=table0):
    """Returns Newton and ascending power coefficients."""
    x, c = points(table).copy()
    if len(set(x)) != len(x):
        raise ValueError("Repeated abscissa")
    for k in range(1, len(c)):
        c[k:] = np.diff(c[k - 1 :]) / (x[k:] - x[:-k])
    p = Poly([c[-1]])
    for i in range(len(x) - 2, -1, -1):
        p = p * Poly([-x[i], 1]) + c[i]
    return dict(newton=c, power=p.coef)


@entry("2.8d", "Levinson-Durbin recursion")
def durbin(c=[1, 0.6, 0.3, 0.1]):
    v = c[0]
    a = np.array([])
    refs = []
    for k in range(1, len(c)):
        r = (c[k] - a @ c[1:k][::-1]) / v
        a = np.r_[a - r * a[::-1], r]
        refs.append(r)
        v *= 1 - r * r
        if v <= 0:
            raise ArithmeticError("Invalid autocovariance")
    return dict(predictor=a, reflection=refs, variance=v)


@entry("2.9a", "Cholesky factors")
def chol(matrix=A):
    return la.cholesky(matrix, lower=True)


def rotate(M, i, j, k):
    a, b = M[i, k], M[j, k]
    h = math.hypot(a, b)
    return np.array([[a, b], [-b, a]]) / h if h else np.eye(2)


@entry("2.10a", "Householder, Givens and modified Gram-Schmidt QR")
def qr(matrix=A, method="givens", rhs=b):
    """Use householder, givens or mgs for full column rank matrices."""
    R = ar(matrix, float).copy()
    m, n = R.shape
    Q = np.eye(m)
    if method == "givens":
        for k in range(n):
            for j in range(m - 1, k, -1):
                g = rotate(R, k, j, k)
                R[[k, j]] = g @ R[[k, j]]
                Q[:, [k, j]] = Q[:, [k, j]] @ g.T
    elif method == "householder":
        Q, R = la.qr(R)
    elif method == "mgs":
        Q = R
        R = np.zeros((n, n))
        for j in range(n):
            R[j, j] = la.norm(Q[:, j])
            Q[:, j] /= R[j, j]
            for k in range(j + 1, n):
                R[j, k] = Q[:, j] @ Q[:, k]
                Q[:, k] -= R[j, k] * Q[:, j]
    else:
        raise ValueError(method)
    return dict(Q=Q, R=R, x=la.solve_triangular(R[:n], (Q.T @ rhs)[:n]))


@entry("2.11a", "Recursive block inversion by Schur complements")
def blockinv(matrix=A):
    a = ar(matrix, float)
    k = len(a) // 2
    if k == 0:
        return la.inv(a)
    try:
        h = blockinv(a[:k, :k])
        v = h @ a[:k, k:]
        w = a[k:, :k] @ h
        s = blockinv(a[k:, k:] - w @ a[:k, k:])
        return np.block([[h + v @ s @ w, -v @ s], [-s @ w, s]])
    except la.LinAlgError:
        return la.inv(a)


@entry("3.1n", "Neville, Newton and Lagrange interpolation")
def neville(table=table0, t=1.5):
    x, y = points(table)
    p = y.copy()
    for k in range(1, len(x)):
        p[k:] = ((t - x[:-k]) * p[k:] - (t - x[k:]) * p[k - 1 : -1]) / (x[k:] - x[:-k])
    c = vandermonde(table)["newton"]
    u = c[-1]
    for j in range(len(c) - 2, -1, -1):
        u = c[j] + (t - x[j]) * u
    return dict(neville=p[-1], newton=u, lagrange=ip.lagrange(x, y)(t))


@entry("3.2b", "Bulirsch-Stoer rational interpolation")
def bs(table="0 1;1 0.5;2 0.34;3 0.26", t=1.5):
    x, y = points(table)
    if t in x:
        return y[list(x).index(t)]
    old = np.zeros(len(x) + 1)
    p = y.copy()
    for k in range(1, len(x)):
        a = p[:-1]
        b = p[1:]
        d = b - old[1:-1]
        with np.errstate(divide="ignore", invalid="ignore"):
            q = b + (b - a) / ((t - x[:-k]) / (t - x[k:]) * (1 - (b - a) / d) - 1)
        old, p = p, np.where(a == b, a, q)
    if not np.isfinite(p[0]):
        raise ArithmeticError("Rational interpolation breakdown")
    return p[0]


@entry("3.3c", "Natural and clamped cubic splines")
def spline(table=table0, t=1.5, slopes=[0, 6]):
    x, y = points(table)
    return dict(
        natural=ip.CubicSpline(x, y, bc_type="natural")(t),
        clamped=ip.CubicSpline(x, y, bc_type=((1, slopes[0]), (1, slopes[1])))(t),
    )


@entry("3.4h", "Locate and exponential hunt")
def hunt(x=[1, 2, 4, 8, 16], t=6, start=1):
    """Return lower interval index, including -1 below the table."""
    x = ar(x)
    if x[-1] < x[0]:
        x = -x
        t = -t
    if np.any(np.diff(x) < 0):
        raise ValueError("Unordered")
    lo = hi = start
    step = 1
    while hi < len(x) and x[hi] <= t:
        lo = hi
        hi += step
        step *= 2
    while lo >= 0 and x[lo] > t:
        hi = lo
        lo -= step
        step *= 2
    lo = max(lo, -1)
    hi = min(hi, len(x))
    while hi - lo > 1:
        j = (lo + hi) // 2
        if x[j] <= t:
            lo = j
        else:
            hi = j
    return lo


@entry("3.6c", "Tensor grid linear and cubic interpolation")
def tensor(
    axes=[[0, 1, 2, 3]] * 2,
    z=[[i * i + j for j in range(4)] for i in range(4)],
    target=[1.5, 1.5],
    method="cubic",
):
    """Choose linear or cubic. Cubic needs four samples per dimension."""
    return ip.interpn(axes, ar(z), [target], method=method)[0]


@entry("3.6s", "Scattered multidimensional interpolation")
def scattered(
    coords=[[0, 0], [0, 1], [1, 0], [1, 1]], values=[1, 2, 3, 5], target=[0.4, 0.4]
):
    return ip.LinearNDInterpolator(coords, values)(target)


@entry("4.1n", "Open and closed composite Newton-Cotes")
def nc(formula="exp(x)", a=0.0, b=1.0, nodes=3, panels=4, opened=False):
    """Use 1 to 10 interior nodes or 2 to 10 closed nodes."""
    if not 1 + int(not opened) <= nodes <= 10:
        raise ValueError("Invalid node count")
    x = grid(0, 1, nodes + 2)[1:-1] if opened else grid(0, 1, nodes)
    w = la.solve(np.vander(x, increasing=True).T, 1 / np.arange(1, nodes + 1))
    h = (b - a) / panels
    f = expression(formula)
    return h * sum(w @ [f(a + h * (j + t)) for t in x] for j in range(panels))


@entry("4.2a", "Refined trapezoid, Simpson and Romberg")
def adaptive(formula="exp(x)", a=0.0, b=1.0, rule="simpson", tol=1e-8):
    """Use trapezoid, simpson or romberg. Stop on successive change."""
    f = expression(formula)
    prev = [(b - a) * (f(a) + f(b)) / 2]
    last = None
    for k in range(1, 21):
        n = 2**k
        h = (b - a) / n
        row = [prev[0] / 2 + h * sum(f(a + h * i) for i in range(1, n, 2))]
        for j in range(k):
            row.append(row[-1] + (row[-1] - prev[j]) / (4 ** (j + 1) - 1))
        v = row[{"romberg": -1, "simpson": 1, "trapezoid": 0}[rule]]
        if last is not None and abs(v - last) < tol:
            return dict(value=v, n=n)
        last = v
        prev = row
    raise ArithmeticError("Refinement limit")


@entry("4.4m", "Open midpoint with infinite or singular substitution")
def improper(formula="exp(-x)", a=0.0, b=1.0, mode="infinite", n=1024):
    """infinite maps to [a,infinity). left and right handle endpoint singularities on [a,b]."""
    f = expression(formula)

    def v(t):
        if mode == "infinite":
            return f(a + t / (1 - t)) / (1 - t) ** 2
        x = a + (b - a) * t * t if mode == "left" else b - (b - a) * t * t
        return f(x) * 2 * t * (b - a)

    return sum(v((j + 0.5) / n) for j in range(n)) / n


@entry("4.5g", "Gaussian rules and orthogonal nodes")
def gauss(formula="x^2", family="legendre", n=5):
    """legendre, laguerre, hermite and chebyshev use their classical weight and domain."""
    x, w = {
        "legendre": sp.roots_legendre,
        "laguerre": sp.roots_laguerre,
        "hermite": sp.roots_hermite,
        "chebyshev": sp.roots_chebyt,
    }[family](n)
    return dict(nodes=x, weights=w, value=w @ list(map(expression(formula), x)))


@entry("4.6t", "Iterated integration with variable bounds")
def triple(formula="x+y+z", limits=[0, 1], y_bounds=["0", "x"], z_bounds=["0", "x+y"]):
    """Use x in y limits and x,y in z limits."""
    f = expression(formula, "xyz")
    y = [expression(s) for s in y_bounds]
    z = [expression(s, "xy") for s in z_bounds]
    return it.tplquad(lambda z, y, x: f(x, y, z), *limits, *y, *z)


@entry("5.1e", "Euler acceleration and least-term truncation")
def series(terms=[1, 0.5, 1 / 3, 0.25, 0.2, 1 / 6], tol=1e-12):
    """Enter unsigned alternating magnitudes. Stop the raw asymptotic sum at its least term."""
    d = ar(terms, float)
    a = 0.0
    m = np.argmin(abs(d)) + 1
    for j in range(len(terms)):
        inc = d[0] * 0.5 ** (j + 1)
        a += inc
        d = -np.diff(d)
        if abs(inc) < tol:
            break
    return dict(
        euler=a, least_term_sum=sum((-1) ** i * t for i, t in enumerate(terms[:m]))
    )


@entry("5.2l", "Modified Lentz continued fraction")
def lentz(a=[1] * 12, b=[1] + [2] * 12, tol=1e-12):
    """b[0] + a[0]/(b[1]+...)."""
    if len(b) != len(a) + 1:
        raise ValueError("Supply one extra denominator")
    f = C = b[0] or 1e-100
    D = 0.0
    for u, v in zip(a, b[1:]):
        D = 1 / ((v + u * D) or 1e-100)
        C = (v + u / C) or 1e-100
        f *= C * D
        if abs(C * D - 1) < tol:
            break
    return f


@entry("5.3h", "Horner rational evaluation")
def horner(numerator=[1, 0, 1], denominator=[1, 2], x=2.0):
    """Coefficients descend in degree."""

    def value(c):
        v = 0
        for a in c:
            v = v * x + a
        return v

    return value(numerator) / value(denominator)


@entry("5.4d", "Scaled complex quotient and modulus")
def divide(a=[2, 1], b=[3, 4]):
    z, w = complex(*a), complex(*b)
    s = max(map(abs, b))
    return dict(quotient=(z / s) / (w / s), modulus=math.hypot(*a))


@entry("5.5r", "Legendre recurrence and reverse Clenshaw sum")
def recurrence(c=[1, 2, 3, 4], x=0.4):
    p = [1, x]
    for i in range(2, len(c)):
        p.append(((2 * i - 1) * x * p[-1] - (i - 1) * p[-2]) / i)
    return dict(forward=p[: len(c)], clenshaw=np.polynomial.legendre.legval(x, c))


@entry("5.6s", "Cancellation-resistant quadratic and scaled cubic")
def roots(c=[1.0, -1e8, 1.0]):
    """Descending coefficients. The cubic uses a balanced companion matrix and root polishing."""
    if len(c) == 3:
        a, b, c = c
        s = max(abs(a), abs(b), abs(c))
        a, b, c = a / s, b / s, c / s
        q = -0.5 * (b + math.copysign(1, b) * cmath.sqrt(b * b - 4 * a * c))
        return [q / a, c / q if q else 0]
    if len(c) != 4 or not c[0]:
        raise ValueError("Use degree 2 or 3")
    M, _ = la.matrix_balance(la.companion(c))
    z = la.eigvals(M)
    for j, r in enumerate(z):
        v = np.polyval(np.polyder(c), r)
        if v and abs(np.polyval(c, r - np.polyval(c, r) / v)) < abs(np.polyval(c, r)):
            z[j] -= np.polyval(c, r) / v
    return z


@entry("5.7d", "Forward, backward, centred and extrapolated differences")
def deriv(formula="exp(x)", x=1.0, h=0.0):
    f = expression(formula)
    h = h or np.finfo(float).eps ** (1 / 3) * max(1, abs(x))
    d = lambda t: (f(x + t) - f(x - t)) / (2 * t)
    return dict(
        h=h,
        forward=(f(x + h) - f(x)) / h,
        backward=(f(x) - f(x - h)) / h,
        centred=d(h),
        richardson=(4 * d(h / 2) - d(h)) / 3,
    )


@entry("5.8c", "Chebyshev approximation and calculus on an interval")
def cheby(formula="exp(x)", a=-1.0, b=1.0, degree=7):
    p = Cheb.interpolate(np.vectorize(expression(formula)), degree, domain=[a, b])
    return dict(
        coefficients=p.coef,
        derivative=p.deriv().coef,
        primitive=p.integ(lbnd=a).coef,
        power=p.convert(kind=Poly).coef,
    )


@entry("5.11e", "Economization with uniform error bound")
def economy(c=[1, 1, 0.5, 0.16, 0.04, 0.008], degree=3):
    """Ascending powers on [-1,1]."""
    p = Poly(c).convert(kind=Cheb)
    return dict(
        coefficients=p.truncate(degree + 1).convert(kind=Poly).coef,
        bound=sum(abs(p.coef[degree + 1 :])),
    )


@entry("5.12p", "Pade from Taylor coefficients")
def pade(c=[1, 1, 0.5, 1 / 6, 1 / 24], m=2):
    a, b = ip.pade(c, m)
    return dict(numerator=a.c, denominator=b.c)


@entry("5.13r", "Rational Remez exchange")
def remez(formula="exp(x)", a=-1.0, b=1.0, m=2, n=1, tol=1e-9):
    """Numerical minimax exchange on a dense grid. Q has constant term one."""
    f = np.vectorize(expression(formula))
    N = m + n + 2
    z = grid(a, b, 8193)
    y = f(z)
    x = (a + b) / 2 - (b - a) / 2 * np.cos(grid(0, pi, N))
    sign = (-1.0) ** np.arange(N)
    v = np.zeros(N)
    for _ in range(35):
        p = lambda v, t: np.polynomial.polynomial.polyval(t, v[: m + 1])
        q = lambda v, t: np.polynomial.polynomial.polyval(t, np.r_[1, v[m + 1 : -1]])
        F = lambda v: p(v, x) - (f(x) + v[-1] * sign) * q(v, x)
        r = opt.root(F, v)
        v = r.x
        if la.norm(F(v)) > tol or min(q(v, z)) * max(q(v, z)) <= 0:
            raise ArithmeticError("Exchange failed or pole detected")
        e = p(v, z) / q(v, z) - y
        if max(abs(e)) - abs(v[-1]) <= tol:
            return dict(
                P=v[: m + 1], Q=np.r_[1, v[m + 1 : -1]], peak=max(abs(e)), alternation=x
            )
        idx = []
        for j in np.r_[0, signal.find_peaks(abs(e))[0], len(z) - 1]:
            if idx and e[j] * e[idx[-1]] >= 0:
                if abs(e[j]) > abs(e[idx[-1]]):
                    idx[-1] = j
            else:
                idx.append(j)
        while len(idx) > N:
            idx.pop(0 if abs(e[idx[0]]) < abs(e[idx[-1]]) else -1)
        if len(idx) != N:
            raise ArithmeticError("Insufficient alternating extrema")
        x = z[idx]
    raise ArithmeticError("Exchange limit")


@entry("5.14p", "Complex ODE along a polygonal path")
def path(vertices=[[0, 0], [0.3, 0.5], [0, 1]], initial=[1, 0], real="u", imag="v"):
    """For z=x+iy and solution u+iv supply real and imaginary parts of the derivative."""
    f, g = [expression(s, "xyuv") for s in [real, imag]]
    y = complex(*initial)
    for a, b in zip(vertices, vertices[1:]):
        z = complex(*a)
        dz = complex(*b) - z

        def ode(t, w):
            v = z + t * dz
            args = (v.real, v.imag, w[0].real, w[0].imag)
            return [dz * complex(f(*args), g(*args))]

        r = it.solve_ivp(ode, [0, 1], [y], rtol=1e-10, atol=1e-12)
        if not r.success:
            raise ArithmeticError(r.message)
        y = r.y[0, -1]
    return y


@entry("6.1l", "Lanczos log gamma")
def lanczos(x=4.5):
    if x <= 0:
        raise ValueError("Use positive x")
    if x < 0.5:
        return math.log(pi / math.sin(pi * x)) - lanczos(1 - x)
    c = [
        676.5203681218851,
        -1259.1392167224028,
        771.3234287776531,
        -176.6150291621406,
        12.507343278686905,
        -0.13857109526572012,
        9.984369578019572e-6,
        1.5056327351493116e-7,
    ]
    t = x + 6.5
    return (
        0.5 * math.log(2 * pi)
        + (x - 0.5) * math.log(t)
        - t
        + math.log(0.9999999999998099 + sum(v / (x + i) for i, v in enumerate(c)))
    )


@entry("6.2p", "Gamma tails, error functions and probabilities")
def tails(a=2.0, x=1.0, n=5):
    return dict(
        P=sp.gammainc(a, x),
        Q=sp.gammaincc(a, x),
        erf=sp.erf(x),
        erfc=sp.erfc(x),
        chi_square=stats.chi2.cdf(x, n),
        poisson=stats.poisson.cdf(n, a),
    )


@entry("6.3n", "Exponential integrals of variable order")
def eint(n=3, x=1.0):
    return dict(E1=sp.exp1(x), En=sp.expn(n, x), Ei=sp.expi(x))


@entry("6.4p", "Beta and distribution parameters")
def beta(a=3, b=5, x=0.4, k=1):
    return dict(
        beta=sp.beta(a, b),
        regularized=sp.betainc(a, b, x),
        student=stats.t.cdf(x, a),
        F=stats.f.cdf(x, a, b),
        binomial=stats.binom.cdf(k, b, x),
    )


@entry("6.5m", "Miller backward Bessel recurrence")
def miller(n=4, x=2.0):
    if x == 0:
        return float(n == 0)
    m = int(n + abs(x) + 48)
    v = np.zeros(m + 2)
    v[m] = 1
    for j in range(m, 0, -1):
        if abs(v[j]) > 1e120:
            v[j:] *= 1e-120
        v[j - 1] = 2 * j / x * v[j] - v[j + 1]
    return v[n] / (v[0] + 2 * sum(v[2::2]))


@entry("6.6v", "Cylindrical, modified and spherical Bessel functions")
def bessel(order=2.5, n=2, x=1.0):
    return dict(
        J=sp.jv(order, x),
        Y=sp.yv(order, x),
        I=sp.iv(n, x),
        K=sp.kv(n, x),
        j=sp.spherical_jn(n, x),
        y=sp.spherical_yn(n, x),
    )


@entry("6.7a", "Airy functions via fractional Bessel functions")
def airy(x=1.0):
    t = 2 * abs(x) ** 1.5 / 3
    if x == 0:
        return sp.airy(0)[::2]
    if x > 0:
        return math.sqrt(x / 3) * sp.kv(1 / 3, t) / pi, math.sqrt(x / 3) * (
            sp.iv(-1 / 3, t) + sp.iv(1 / 3, t)
        )
    return math.sqrt(-x) / 3 * (sp.jv(-1 / 3, t) + sp.jv(1 / 3, t)), math.sqrt(
        -x / 3
    ) * (sp.jv(-1 / 3, t) - sp.jv(1 / 3, t))


@entry("6.8l", "Associated Legendre and spherical harmonics")
def legendre(l=3, m=1, theta=0.7, phi=0.2):
    return dict(P=sp.lpmv(m, l, math.cos(theta)), Y=sp.sph_harm_y(l, m, theta, phi))


@entry("6.11c", "Carlson symmetric and Legendre elliptic forms")
def carlson(x=1.0, y=2.0, z=3.0, p=4.0, phi=0.5, m=0.3):
    return dict(
        RF=sp.elliprf(x, y, z),
        RD=sp.elliprd(x, y, z),
        RJ=sp.elliprj(x, y, z, p),
        RC=sp.elliprc(x, y),
        F=sp.ellipkinc(phi, m),
        E=sp.ellipeinc(phi, m),
        K=sp.ellipk(m),
        Jacobi=sp.ellipj(phi, m),
    )


@entry("6.12h", "Gauss hypergeometric function")
def hyper(a=1.0, b=2.0, c=3.0, z=0.6):
    return sp.hyp2f1(a, b, c, z)


@entry("7.1g", "LCG, subtractive and combined L Ecuyer generators")
def uniform(seed=37, second=59, n=10):
    a, b, v = seed, second, seed
    state = np.random.default_rng(seed).integers(0, 2**31, 55).tolist()
    u = []
    s = []
    c = []
    for i in range(n):
        a = 40014 * a % 2147483563
        b = 40692 * b % 2147483399
        c.append(((a - b - 1) % 2147483562 + 1) / 2147483563)
        v = (1664525 * v + 1013904223) % 2**32
        u.append(v / 2**32)
        j = i % 55
        state[j] = (state[j] - state[(i - 24) % 55]) % 2**31
        s.append(state[j] / 2**31)
    return dict(lcg=u, subtractive=s, combined=c)


@entry("7.2b", "Inverse exponential and Box-Muller pairs")
def box(seed=42, n=5):
    u, v = np.random.default_rng(seed).random((2, n))
    r = -np.log1p(-u)
    return dict(
        exponential=r,
        normal_pair=[
            np.sqrt(2 * r) * np.cos(2 * pi * v),
            np.sqrt(2 * r) * np.sin(2 * pi * v),
        ],
    )


@entry("7.3r", "Rejection samplers for gamma, Poisson and binomial")
def reject(alpha=2.0, rate=4.0, trials=12, prob=0.4, n=6, seed=37):
    """Gamma shape at least one. Poisson uses a geometric envelope, binomial a discrete uniform envelope."""
    if alpha < 1 or rate <= 0 or not 0 < prob < 1:
        raise ValueError("Check shape, rate and probability")
    g = np.random.default_rng(seed)
    d = alpha - 1 / 3
    out = []
    while len(out) < n:
        x = g.normal()
        v = (1 + x / math.sqrt(9 * d)) ** 3
        if v > 0 and math.log(g.random()) < x * x / 2 + d * (1 - v + math.log(v)):
            out.append(d * v)

    def sample(pmf, proposal, q, mode):
        M = pmf(mode) / q(mode)
        values = []
        while len(values) < n:
            j = proposal()
            if g.random() * M * q(j) < pmf(j):
                values.append(j)
        return values

    p = 1 / (1 + rate)
    return dict(
        gamma=out,
        poisson=sample(
            stats.poisson(rate).pmf,
            lambda: g.geometric(p) - 1,
            lambda k: p * (1 - p) ** k,
            int(rate / (1 - p)),
        ),
        binomial=sample(
            stats.binom(trials, prob).pmf,
            lambda: g.integers(trials + 1),
            lambda k: 1 / (trials + 1),
            int((trials + 1) * prob),
        ),
    )


@entry("7.4l", "LFSR and von Neumann bit extraction")
def lfsr(state=19, mask=184, n=64):
    bits = []
    for _ in range(n):
        bit = state & 1
        bits.append(bit)
        state = (state >> 1) ^ (mask if bit else 0)
    return dict(
        bits=bits, extracted=[a for a, b in zip(bits[::2], bits[1::2]) if a != b]
    )


@entry("7.5c", "Block cipher counter sequence")
def ctr(seed=42, counter=0, n=8, cipher="AES"):
    """AES or legacy DES for reproducible numerical simulations only."""
    from Crypto.Cipher import AES, DES

    C = {"AES": AES, "DES": DES}[cipher]
    size = C.block_size
    enc = C.new(int(seed).to_bytes(size, "big"), C.MODE_ECB)
    return [
        int.from_bytes(enc.encrypt(i.to_bytes(size, "big"))[:6], "big") / 2**48
        for i in range(counter, counter + n)
    ]


@entry("7.7h", "Sobol and Halton sequences")
def qmc(dim=2, power=3, seed=3):
    return dict(
        sobol=stats.qmc.Sobol(dim, seed=seed).random_base2(power),
        halton=stats.qmc.Halton(dim, seed=seed).random(2**power),
    )


@entry("7.8v", "VEGAS, MISER and plain Monte Carlo")
def mc(
    formula="exp(x+y)",
    bounds=[[0, 1], [0, 1]],
    method="vegas",
    samples=2048,
    rounds=4,
    seed=42,
):
    """Choose vegas, miser or plain. Use x, y, z in up to three dimensions. VEGAS uses samples per round."""
    g = np.random.default_rng(seed)
    d = len(bounds)
    f = expression(formula, "xyz"[:d])
    a, b = ar(bounds, float).T
    if not 1 <= d <= 3 or samples < 32 or min(b - a) <= 0:
        raise ValueError("Check limits or sample count")

    def values(X):
        return ar([f(*x) for x in X])

    def sample(a, b, n):
        return values(g.uniform(a, b, (n, d))) * np.prod(b - a)

    def split(a, b, n):
        if n < 128 or method == "plain":
            v = sample(a, b, n)
            return v.mean(), v.var(ddof=1) / n
        m = (a + b) / 2
        k = n // 8
        X = g.uniform(a, b, (k, d))
        v = values(X)
        scores = []
        for j in range(d):
            mask = X[:, j] < m[j]
            scores.append(
                [
                    np.std(v[w]) ** (2 / 3) + 1e-14 if w.sum() > 1 else 1e10
                    for w in (mask, ~mask)
                ]
            )
        j = np.argmin(np.sum(scores, axis=1))
        l, r = scores[j]
        n -= k
        h = int(np.clip(n * l / (l + r), 16, n - 16))
        c = b.copy()
        c[j] = m[j]
        e = a.copy()
        e[j] = m[j]
        return np.add(split(a, c, h), split(e, b, n - h))

    if method == "vegas":
        B = 16
        edges = grid(a, b, B + 1)
        means = []
        weights = []
        for _ in range(rounds):
            idx = g.integers(B, size=(samples, d))
            j = np.arange(d)
            dx = np.diff(edges, axis=0)[idx, j]
            X = edges[idx, j] + dx * g.random(dx.shape)
            v = values(X) * np.prod(B * dx, axis=1)
            means.append(v.mean())
            weights.append(samples / max(v.var(ddof=1), 1e-24))
            for j in range(d):
                mass = (
                    np.sqrt(np.bincount(idx[:, j], weights=v * v, minlength=B)) + 1e-10
                )
                c = np.r_[0, np.cumsum(mass)]
                edges[:, j] = 0.5 * (
                    edges[:, j] + np.interp(grid(0, c[-1], B + 1), c, edges[:, j])
                )
        return dict(
            estimate=np.average(means, weights=weights),
            standard_error=1 / math.sqrt(sum(weights)),
            rounds=means,
        )
    if method not in ["miser", "plain"]:
        raise ValueError(method)
    value, var = split(a, b, samples)
    return dict(estimate=value, standard_error=math.sqrt(var))


@entry("8.5q", "Quickselect by ascending or descending rank")
def quickselect(values=[4, 1, 8, 3, 5, 2], k=2, largest=True):
    v = list(values)
    k = len(v) - k if largest else k - 1
    if not 0 <= k < len(v):
        raise ValueError("Rank starts at one")
    while True:
        pivot = v[len(v) // 2]
        l = [x for x in v if x < pivot]
        r = [x for x in v if x > pivot]
        if k < len(l):
            v = l
        elif k >= len(v) - len(r):
            k -= len(v) - len(r)
            v = r
        else:
            return pivot


@entry("8.6u", "Union-find with path compression")
def union(n=6, edges=[[0, 1], [2, 3], [1, 2]]):
    par = list(range(n))

    def find(i):
        while i != par[i]:
            par[i] = par[par[i]]
            i = par[i]
        return i

    for i, j in edges:
        par[find(i)] = find(j)
    return [find(i) for i in range(n)]


@entry("9.1s", "Bracket scan and scalar root methods")
def scalar(
    formula="cos(x)-x", a=0.0, b=1.0, method="safe", derivative="-sin(x)-1", tol=1e-11
):
    """scan, safe, newton, bisect, secant, ridder, false, brentq. Only Newton methods need the derivative."""
    f = expression(formula)
    if method == "scan":
        t = grid(a, b, 101)
        return [[i, j] for i, j in zip(t, t[1:]) if f(i) * f(j) < 0] + [
            [i, i] for i in t if f(i) == 0
        ]
    if method in ("safe", "newton"):
        df = expression(derivative)
        if method == "newton":
            return opt.newton(f, (a + b) / 2, fprime=df, tol=tol)
    if method in ("safe", "false"):
        u, v = f(a), f(b)
        x = (a + b) / 2
        if u * v > 0:
            raise ValueError("No sign change")
        if not u or not v:
            return a if not u else b
        for _ in range(250):
            if method == "false":
                x = a - u * (b - a) / (v - u)
            z = f(x)
            if abs(z) < tol or b - a < tol:
                return x
            if z * u < 0:
                b, v = x, z
            else:
                a, u = x, z
            if method == "safe":
                d = df(x)
                q = x - z / d if d else a
                x = q if a < q < b and abs(q - x) < 0.75 * (b - a) else (a + b) / 2
        raise ArithmeticError("No convergence")
    r = opt.root_scalar(f, bracket=[a, b], x0=a, x1=b, method=method, xtol=tol)
    if not r.converged:
        raise ArithmeticError(r.flag)
    return r.root


@entry("9.5l", "Laguerre and Bairstow deflation")
def deflate(c=[1.0, 0.0, 0.0, -1.0], method="laguerre", start=[0.1, 0.2]):
    """Descending coefficients. Choose laguerre or bairstow."""
    a = ar(c, complex)
    out = []
    while len(a) > 3:
        if method == "bairstow":
            rem = lambda v: np.pad(
                np.polydiv(a, np.r_[1, v])[1].real,
                (2 - len(np.polydiv(a, np.r_[1, v])[1]), 0),
            )
            v = checked(opt.root(rem, start))
            factor = np.r_[1, v]
            out.extend(np.roots(factor))
        else:
            x = complex(*start)
            n = len(a) - 1
            for _ in range(100):
                y = np.polyval(a, x)
                if abs(y) < 1e-12:
                    break
                g = np.polyval(np.polyder(a), x) / y
                h = g * g - np.polyval(np.polyder(a, 2), x) / y
                s = cmath.sqrt((n - 1) * (n * h - g * g))
                den = max([g + s, g - s], key=abs)
                x -= n / den if den else complex(0.2, 0.3)
            else:
                raise ArithmeticError("Laguerre failed")
            factor = [1, -x]
            out.append(x)
        a = np.polydiv(a, factor)[0]
    return out + list(np.roots(a))


def jac(f, x):
    h = 1e-6
    return np.stack(
        [(f(x + h * v) - f(x - h * v)) / (2 * h) for v in np.eye(len(x))], axis=-1
    )


@entry("9.7g", "Newton, backtracking, Broyden and trust region")
def nonlinear(formulas=["x*x+y*y-1", "x-y"], start=[0.4, 0.8], method="line", tol=1e-9):
    """Use x,y,z for up to three equations. Methods newton, line, broyden or trust."""
    fs = [expression(s, "xyz"[: len(start)]) for s in formulas]
    f = lambda x: ar([g(*x) for g in fs])
    x = ar(start, float)
    if method == "broyden":
        return checked(opt.root(f, x, method="broyden1", options={"fatol": tol}))
    if method == "trust":
        x = checked(opt.least_squares(f, x, method="trf", gtol=tol * 1e-2))
        if la.norm(f(x)) > tol:
            raise ArithmeticError("Residual above tolerance")
        return x
    for _ in range(100):
        v = f(x)
        if la.norm(v) < tol:
            return x
        d = la.solve(jac(f, x), v)
        if method == "line":
            while la.norm(f(x - d)) >= la.norm(v):
                d /= 2
                if la.norm(d) < 1e-15:
                    raise ArithmeticError("Line search stalled")
        x -= d
    raise ArithmeticError("Newton limit")


@entry("10.3d", "Golden, parabolic, Brent and derivative Brent search")
def dbrent(
    formula="(x-2)^2+1",
    derivative="2*(x-2)",
    bounds=[0.0, 1.0, 4.0],
    method="dbrent",
    maximize=False,
):
    """Supply a bracketing triple. Select dbrent, parabolic, golden or brent."""
    s = -1 if maximize else 1
    g = expression(formula)
    dg = expression(derivative)
    f = lambda t: s * g(t)
    df = lambda t: s * dg(t)
    a, x, b = bounds
    if method in ("golden", "brent"):
        return checked(opt.minimize_scalar(f, bracket=bounds, method=method))
    w = v = x
    last = b - a
    for _ in range(200):
        h = 1e-10 * (1 + abs(x))
        mid = (a + b) / 2
        if b - a < 4 * h:
            return x
        if method == "parabolic":
            poly = ip.lagrange([a, x, b], list(map(f, [a, x, b])))
            t = -poly[1] / (2 * poly[2]) if poly[2] > 0 else a
            if abs(t - x) < h:
                return x
            if not a < t < b:
                t = (x + (a if x > mid else b)) / 2
        else:
            d = df(x)
            if abs(d) < 1e-13:
                return x
            candidates = [x - d * (x - y) / (d - df(y)) for y in (w, v) if df(y) != d]
            valid = [
                t
                for t in candidates
                if a < t < b and (t - x) * d <= 0 and abs(t - x) <= abs(last) / 2
            ]
            t = (
                min(valid, key=lambda t: abs(t - x))
                if valid
                else (x + (a if d > 0 else b)) / 2
            )
        last = t - x
        if abs(last) < h:
            t = x + math.copysign(h, last)
        if not a < t < b:
            return x
        if f(t) <= f(x):
            if t > x:
                a = x
            else:
                b = x
            v, w, x = w, x, t
        else:
            if t > x:
                b = t
            else:
                a = t
            if w == x or f(t) <= f(w):
                v, w = w, t
            elif v == x or v == w or f(t) < f(v):
                v = t
    raise ArithmeticError("Search limit")


@entry("10.6g", "Fletcher-Reeves, Polak-Ribiere, DFP and BFGS")
def descent(
    formula="(x-1)^2+2*(y+2)^2", start=[3.0, 1.0], method="DFP", maximize=False
):
    """FR, PR, DFP, BFGS, Nelder-Mead and Powell. Variables x,y,z."""
    fun = expression(formula, "xyz"[: len(start)])
    f = lambda x: fun(*x) * (-1 if maximize else 1)
    x = ar(start, float)
    if method in ["BFGS", "Nelder-Mead", "Powell"]:
        return checked(opt.minimize(f, x, method=method))
    if method not in ["FR", "PR", "DFP"]:
        raise ValueError(method)
    H = np.eye(len(x))
    g = jac(f, x)
    d = -g
    for i in range(500):
        if la.norm(g) < 1e-6:
            return x
        if d @ g >= 0:
            d = -g
        alpha = opt.minimize_scalar(lambda t: f(x + t * d), method="brent").x
        s = alpha * d
        x += s
        u = jac(f, x)
        y = u - g
        if method == "DFP":
            if s @ y > 1e-18:
                H += np.outer(s, s) / (s @ y) - np.outer(H @ y, H @ y) / (y @ H @ y)
            d = -H @ u
        else:
            d = -u + max(0, u @ (y if method == "PR" else u) / (g @ g)) * d
        g = u
    raise ArithmeticError("Gradient limit")


@entry("10.8s", "Primal simplex tableau with slack basis")
def simplex(c=[3.0, 2.0], matrix=[[1, 1], [1, 0], [0, 1]], rhs=[4, 2, 3]):
    """Maximise c dot x under A x <= rhs, x >= 0, rhs >= 0."""
    m, n = len(rhs), len(c)
    basis = list(range(n, n + m))
    if min(rhs) < 0:
        raise ValueError("Requires a feasible slack basis")
    T = np.vstack([np.c_[matrix, np.eye(m), rhs], np.r_[-ar(c), np.zeros(m + 1)]])
    for _ in range(2000):
        js = np.where(T[-1, :-1] < -1e-12)[0]
        if not len(js):
            x = np.zeros(n + m)
            x[basis] = T[:-1, -1]
            return dict(x=x[:n], maximum=T[-1, -1], tableau=T)
        j = js[0]
        rows = np.where(T[:-1, j] > 1e-12)[0]
        if not len(rows):
            raise ValueError("Unbounded")
        k = min(rows, key=lambda i: (T[i, -1] / T[i, j], basis[i]))
        basis[k] = j
        T[k] /= T[k, j]
        v = T[:, j].copy()
        v[k] = 0
        T -= np.outer(v, T[k])
    raise ArithmeticError("Pivot limit")


@entry("10.9a", "Geometric annealing on vectors or tours")
def anneal(
    points=[[0, 0], [1, 1], [0, 1], [1, 0]],
    seed=42,
    temperature=1.0,
    cooling=0.92,
    tour=True,
):
    """Tour minimises closed path length. Continuous mode minimises the squared norm of the first point."""
    rng = np.random.default_rng(seed)
    P = ar(points, float)
    x = np.arange(len(P)) if tour else P[0].copy()
    cost = lambda v: sum(la.norm(P[v] - P[np.roll(v, 1)], axis=1)) if tour else v @ v
    best = x.copy()
    for _ in range(125):
        for j in range(20):
            y = x.copy()
            if tour:
                l, r = rng.choice(len(x), 2, replace=False)
                y[l], y[r] = y[r], y[l]
            else:
                y += rng.normal(size=len(x)) * math.sqrt(temperature)
            if cost(y) - cost(x) < -temperature * math.log(rng.random()):
                x = y
            if cost(x) < cost(best):
                best = x.copy()
        temperature *= cooling
    return dict(state=best, energy=cost(best))


@entry("11.2g", "Symmetric Givens tridiagonalization")
def tridiagonal(matrix=[[3, 1, 2], [1, 2, 1], [2, 1, 4]]):
    T = ar(matrix, float).copy()
    Q = np.eye(len(T))
    for i in range(len(T) - 2):
        for j in range(i + 2, len(T)):
            k = [i + 1, j]
            g = rotate(T, *k, i)
            T[k] = g @ T[k]
            T[:, k] = T[:, k] @ g.T
            Q[:, k] = Q[:, k] @ g.T
    return dict(T=T, Q=Q)


@entry("11.3q", "Implicit shifted QL or QR")
def implicit(d=[2.0, 2.0, 2.0], e=[-1.0, -1.0], direction="QL"):
    """Implicit symmetric tridiagonal iteration. Reverse the axes for QR."""
    reverse = direction == "QR"
    a = ar(d[::-1] if reverse else d, float).copy()
    b = np.r_[e[::-1] if reverse else e, 0.0]
    V = np.eye(len(d))
    for l in range(len(d)):
        for _ in range(80):
            m = l
            while m < len(d) - 1 and abs(b[m]) > 1e-15 * (
                1 + abs(a[m]) + abs(a[m + 1])
            ):
                m += 1
            if m == l:
                break
            g = (a[l + 1] - a[l]) / (2 * b[l])
            g = a[m] - a[l] + b[l] / (g + math.copysign(math.hypot(1, g), g))
            c = s = 1.0
            p = 0.0
            for i in range(m - 1, l - 1, -1):
                f = s * b[i]
                u = c * b[i]
                r = math.hypot(f, g)
                b[i + 1] = r
                if r == 0:
                    raise ArithmeticError("Degenerate rotation")
                s, c = f / r, g / r
                g = a[i + 1] - p
                h = (a[i] - g) * s + 2 * c * u
                p = s * h
                a[i + 1] = g + p
                g = c * h - u
                V[:, i : i + 2] = V[:, i : i + 2] @ ar([[c, s], [-s, c]])
            a[l] -= p
            b[l] = g
            b[m] = 0
        else:
            raise ArithmeticError("QL limit")
    j = np.argsort(a)
    return dict(values=a[j], vectors=(V[::-1] if reverse else V)[:, j])


@entry("11.4r", "Hermitian real symmetric embedding")
def hermitian(real=[[2, 1], [1, 3]], imag=[[0, 1], [-1, 0]]):
    a, b = ar(real), ar(imag)
    if not np.allclose(a, a.T) or not np.allclose(b, -b.T):
        raise ValueError("Not Hermitian")
    M = np.block([[a, -b], [b, a]])
    return dict(
        real_block=M, values=la.eigvalsh(M)[::2], vectors=la.eigh(a + 1j * b)[1]
    )


@entry("11.6f", "Francis real double-shift iteration")
def francis(matrix=[[3, 1, 2], [1, 2, 1], [0, 1, 4]]):
    """Implicit bulge chase with one- and two-row deflation."""
    H = la.hessenberg(ar(matrix, float))
    out = []
    for _ in range(500):
        n = len(H)
        if n <= 2:
            return out + list(la.eigvals(H)) if n else out
        if abs(H[-1, -2]) < 1e-12 * (1 + abs(H[-1, -1])):
            out.append(H[-1, -1])
            H = H[:-1, :-1]
            continue
        if abs(H[-2, -3]) < 1e-12 * (1 + abs(H[-2, -2])):
            out.extend(la.eigvals(H[-2:, -2:]))
            H = H[:-2, :-2]
            continue
        B = H[-2:, -2:]
        v = H @ H[:, 0] - np.trace(B) * H[:, 0]
        v[0] += la.det(B)
        for k in range(n - 1):
            slc = slice(k, min(n, k + 3))
            x = (H[slc, k - 1] if k else v[:3]).copy()
            x[0] += math.copysign(la.norm(x), x[0])
            if la.norm(x) == 0:
                continue
            x /= la.norm(x)
            G = np.eye(len(x)) - 2 * np.outer(x, x)
            H[slc] = G @ H[slc]
            H[:, slc] = H[:, slc] @ G
    raise ArithmeticError("Francis iteration limit")


@entry("12.2r", "Radix-2 Cooley-Tukey, direct DFT and inverse")
def radix(real=[1, 2, 3, 4, 5, 6, 7, 8], imag=[], inverse=False, method="fft"):
    x = ar(real) + 1j * (ar(imag) if imag else 0)
    n = len(x)
    sign = 1 if inverse else -1

    def rec(x):
        m = len(x)
        if m == 1:
            return x
        if m == 0 or m % 2:
            raise ValueError("Use a power of two")
        a = rec(x[::2])
        b = rec(x[1::2]) * np.exp(sign * 2j * pi * np.arange(m // 2) / m)
        return np.r_[a + b, a - b]

    k = np.arange(n)
    v = rec(x) if method == "fft" else np.exp(sign * 2j * pi * np.outer(k, k) / n) @ x
    return v / n if inverse else v


@entry("12.6d", "Four-step FFT with temporary file storage")
def external(data=list(range(16)), rows=4):
    """Disk-backed intermediate on desktop, virtual filesystem in the browser. Supply a row count dividing length."""
    n = len(data)
    m = n // rows
    if n % rows:
        raise ValueError("rows must divide length")
    with tempfile.TemporaryFile() as f:
        f.truncate(16 * n)
        z = np.memmap(f, dtype=complex, mode="r+", shape=(rows, m))
        z[:] = ar(data).reshape(rows, m)
        for j in range(m):
            z[:, j] = fft.fft(z[:, j])
        for k in range(rows):
            z[k] = fft.fft(z[k] * np.exp(-2j * pi * k * np.arange(m) / n))
        result = z.T.flatten()
        del z
    return result


wave = [0, 1, 2, 1, 0, -1, -2, -1] * 4


@entry("13.3w", "FFT Wiener deconvolution and autocorrelation")
def wiener(data=wave, response=[0.8, 0.2], noise=0.2, power=1.0):
    H = fft.fft(response, len(data))
    X = fft.fft(data)
    return dict(
        restored=fft.ifft(X * H.conj() * power / (power * abs(H) ** 2 + noise)).real,
        autocorrelation=signal.correlate(data, data, method="fft"),
    )


@entry("13.4w", "Welch and Bartlett spectra")
def welch(data=wave, fs=8.0, segment=16, window="hann"):
    f, p = signal.welch(
        ar(data), fs=fs, nperseg=segment, window=window, noverlap=segment // 2
    )
    return dict(
        frequency=f,
        welch=p,
        bartlett=signal.welch(
            ar(data), fs=fs, nperseg=segment, window="boxcar", noverlap=0
        )[1],
    )


@entry("13.5i", "Recursive IIR and FIR filtering")
def iir(data=wave, b=[0.2], a=[1, -0.8]):
    return signal.lfilter(b, a, data)


@entry("13.6b", "Burg LPC, prediction and maximum entropy spectrum")
def burg(data=wave, order=3):
    x = ar(data, float)
    f = x[1:]
    b = x[:-1]
    p = np.mean(x * x)
    a = ar([1.0])
    for j in range(order):
        k = -2 * f @ b / (f @ f + b @ b)
        p *= 1 - k * k
        a = np.r_[a, 0] + k * np.r_[0, a[::-1]]
        f, b = (f + k * b)[1:], (b + k * f)[:-1]
    w, h = signal.freqz([1], a, worN=128)
    e = signal.lfilter(a, [1], x)
    return dict(
        coefficients=a,
        innovation=e,
        prediction=x - e,
        variance=p,
        frequency=w,
        power=p * abs(h) ** 2,
    )


@entry("13.9f", "Filon Fourier integral and FFT endpoint correction")
def filon(formula="exp(-x)", a=0.0, b=1.0, omega=3.0, panels=16):
    """Integrates a quadratic on each pair of subintervals against exp(-i omega x)."""
    n = 2 * panels
    t = grid(a, b, n + 1)
    v = ar(list(map(expression(formula), t)))
    h = (b - a) / n
    z = -1j * h * omega
    if abs(z) < 0.1:
        M = [
            sum(
                z**j / math.factorial(j) * ((1 - (-1) ** (j + k + 1)) / (j + k + 1))
                for j in range(16)
            )
            for k in range(3)
        ]
    else:
        M = [(np.exp(z) - np.exp(-z)) / z]
        for j in (1, 2):
            M.append((np.exp(z) - (-1) ** j * np.exp(-z) - j * M[-1]) / z)
    l, c, r = v[:-1:2], v[1::2], v[2::2]
    val = (
        h
        * np.exp(-1j * omega * t[1::2])
        @ (c * M[0] + (r - l) * M[1] / 2 + (l + r - 2 * c) * M[2] / 2)
    )
    w = 2 * pi * fft.fftfreq(n, h)
    return dict(
        filon=val,
        frequency=w,
        corrected_fft=h * np.exp(-1j * w * a) * (fft.fft(v[:-1]) + (v[-1] - v[0]) / 2),
    )


@entry("13.10m", "Mallat wavelet pyramid and reconstruction")
def mallat(data=wave, wavelet="db2", level=2):
    c = pywt.wavedec(data, wavelet, level=level)
    return dict(coefficients=c, reconstructed=pywt.waverec(c, wavelet)[: len(data)])


@entry("13.11s", "Finite Shannon sinc reconstruction")
def sinc(data=wave, dt=1.0, t=[0.5, 1.0, 1.5]):
    return np.sinc(ar(t)[:, None] / dt - np.arange(len(data))) @ data


@entry("1.1c", "Scientific calculator")
def calculator(formula="sqrt(3^2+4^2)", x=0.0, y=0.0, z=0.0):
    """Enter an expression, optionally using x, y, z. Angles are in radians."""
    return expression(formula, "xyz")(x, y, z)


@entry("14.1m", "Two-pass central moments")
def moments(data=[1, 2, 3, 4, 6]):
    n = len(data)
    m = math.fsum(data) / n
    v, s, k = [math.fsum((x - m) ** p for x in data) / n for p in range(2, 5)]
    return dict(
        mean=m, variance=v * n / (n - 1), skewness=s / v**1.5, excess=k / v**2 - 3
    )


@entry("14.2f", "Student, paired t and variance ratio F tests")
def tests(a=[1, 2, 3, 5], b=[2, 4, 5, 6]):
    F = np.var(a, ddof=1) / np.var(b, ddof=1)
    f = stats.f(len(a) - 1, len(b) - 1)
    r = dict(student=stats.ttest_ind(a, b), F=F, p=2 * min(f.cdf(F), f.sf(F)))
    if len(a) == len(b):
        r["paired"] = stats.ttest_rel(a, b)
    return r


@entry("14.4g", "Likelihood ratio G, chi-square and mutual information")
def contingency(counts=[[12, 4], [5, 9]]):
    g = stats.chi2_contingency(counts, correction=False, lambda_="log-likelihood")
    return dict(
        G=g[:3],
        chi_square=stats.chi2_contingency(counts, correction=False)[:3],
        information_nats=g.statistic / (2 * np.sum(counts)),
    )


@entry("14.7p", "Peacock and Fasano-Franceschini permutation test")
def ks2(
    a=[[0, 0], [1, 2], [2, 1], [3, 2]],
    b=[[0, 1], [1, 3], [2, 2], [3, 4]],
    method="ff",
    permutations=99,
    seed=37,
):
    """ff averages maxima across sample origins. peacock uses the full coordinate grid. Ties enter the lower half-plane."""
    z = np.vstack([a, b])
    n = len(a)
    g = np.random.default_rng(seed)
    o = z if method == "ff" else ar(list(itertools.product(*z.T)))
    d = z[None, :, :] <= o[:, None, :]
    X, Y = d.transpose(2, 0, 1)
    quadrants = np.stack((X & Y, X & ~Y, ~X & Y, ~X & ~Y))

    def statistic(i):
        x, y = i[:n], i[n:]
        v = abs(quadrants[:, :, x].mean(2) - quadrants[:, :, y].mean(2)).max(0)
        return (max(v[x]) + max(v[y])) / 2 if method == "ff" else max(v)

    D = statistic(np.arange(len(z)))
    return dict(
        D=D,
        p=(1 + sum(statistic(g.permutation(len(z))) >= D for _ in range(permutations)))
        / (1 + permutations),
    )


@entry("14.8d", "Savitzky-Golay differentiation")
def sg(data=wave, window=5, degree=2, order=1, dt=1.0):
    return signal.savgol_filter(data, window, degree, deriv=order, delta=dt)


sample = "0 1;1 2.7;2 5.1;3 6.9;4 9.2;5 10.8"


@entry("15.2w", "Weighted line fit, chi-square and covariance")
def weighted(table=sample, sigma=[0.2] * 6):
    x, y = points(table)
    X = np.c_[np.ones(len(x)), x] / ar(sigma)[:, None]
    v = y / sigma
    c = la.lstsq(X, v)[0]
    q = la.norm(X @ c - v) ** 2
    return dict(
        intercept=c[0],
        slope=c[1],
        covariance=la.inv(X.T @ X),
        chi_square=q,
        p=stats.chi2.sf(q, len(y) - 2),
    )


@entry("15.3e", "Errors in both coordinates")
def eiv(table=sample, sx=[0.1] * 6, sy=[0.2] * 6):
    x, y = points(table)
    fit = odr.ODR(
        odr.RealData(x, y, sx=sx, sy=sy), odr.unilinear, beta0=[1.0, 0.0]
    ).run()
    return dict(slope_intercept=fit.beta, standard_errors=fit.sd_beta)


@entry("15.4g", "General linear fit by SVD or normal equations")
def linear(
    design=[[1, 0], [1, 1], [1, 2], [1, 3]], observations=[1, 3, 4, 7], method="svd"
):
    X = ar(design, float)
    y = ar(observations, float)
    return (
        la.lstsq(X, y, lapack_driver="gelss")[0]
        if method == "svd"
        else la.solve(X.T @ X, X.T @ y)
    )


@entry("15.5l", "Levenberg-Marquardt nonlinear fit")
def lm(table=sample, model="a*exp(b*x)", start=[1.0, 0.5]):
    x, y = points(table)
    f = expression(model, "x" + "abcdef"[: len(start)])
    r = opt.least_squares(lambda c: ar([f(t, *c) for t in x]) - y, start, method="lm")
    return dict(parameters=checked(r), sum_squares=2 * r.cost)


@entry("15.6b", "Bootstrap, Monte Carlo and delta chi-square region")
def bootstrap(table=sample, sigma=0.2, n=500, seed=42):
    """Known equal standard deviation. Outputs 95% slope limits and joint intercept-slope contour."""
    x, y = points(table)
    g = np.random.default_rng(seed)
    X = np.c_[np.ones(len(x)), x]
    pin = la.pinv(X)
    c = pin @ y
    cov = pin @ pin.T * sigma**2
    t = grid(0, 2 * pi, 65)
    contour = c[:, None] + la.cholesky(cov, lower=True) @ np.vstack(
        (np.cos(t), np.sin(t))
    ) * math.sqrt(stats.chi2.ppf(0.95, 2))
    ids = g.integers(len(x), size=(n, len(x)))
    slopes = [np.polyfit(x[j], y[j], 1)[0] for j in ids if np.ptp(x[j]) > 0]
    sim = c[1] + g.normal(0, sigma, (n, len(x))) @ pin[1]
    return dict(
        bootstrap=np.percentile(slopes, [2.5, 97.5]),
        simulation=np.percentile(sim, [2.5, 97.5]),
        ellipse=contour.T,
    )


@entry("15.7r", "Least absolute deviations and Huber M-estimation")
def robust(table=sample, loss="L1", scale=1.0):
    x, y = points(table)
    X = np.c_[np.ones(len(x)), x]
    n = len(x)
    if loss == "L1":
        I = np.eye(n)
        return checked(
            opt.linprog(
                np.r_[0, 0, np.ones(n)],
                np.block([[X, -I], [-X, -I]]),
                np.r_[y, -y],
                bounds=[(None, None)] * 2 + [(0, None)] * n,
            )
        )[:2]
    return checked(
        opt.least_squares(lambda c: X @ c - y, [0.0, 1.0], loss="huber", f_scale=scale)
    )


def rhs_functions(formulas):
    fs = [expression(s, "t" + "yuv"[: len(formulas)]) for s in formulas]
    return lambda t, y: ar([f(t, *y) for f in fs])


def rkstep(f, t, y, h):
    a = f(t, y)
    b = f(t + h / 2, y + h * a / 2)
    c = f(t + h / 2, y + h * b / 2)
    d = f(t + h, y + h * c)
    return y + h * (a + 2 * b + 2 * c + d) / 6


@entry("16.2c", "Adaptive Cash-Karp 5(4)")
def cash(formulas=["-y"], initial=[1.0], T=1.0, tol=1e-8):
    """Use t and states y,u,v. Local absolute and relative tolerances share one scale."""
    f = rhs_functions(formulas)
    y = ar(initial, float)
    t = 0.0
    h = T / 8
    history = [t]
    stages = [
        [],
        [1 / 5],
        [3 / 40, 9 / 40],
        [3 / 10, -9 / 10, 6 / 5],
        [-11 / 54, 5 / 2, -70 / 27, 35 / 27],
        [1631 / 55296, 175 / 512, 575 / 13824, 44275 / 110592, 253 / 4096],
    ]
    for _ in range(50000):
        if t >= T:
            return dict(endpoint=y, times=history)
        h = min(h, T - t)
        K = []
        for row in stages:
            K.append(h * f(t + h * sum(row), y + sum(a * k for a, k in zip(row, K))))
        high = y + ar([37 / 378, 0, 250 / 621, 125 / 594, 0, 512 / 1771]) @ K
        low = (
            y
            + ar([2825 / 27648, 0, 18575 / 48384, 13525 / 55296, 277 / 14336, 1 / 4])
            @ K
        )
        err = max(abs(high - low) / (tol * (1 + abs(high))))
        if err <= 1:
            t += h
            y = high
            history.append(t)
        h *= np.clip(0.9 / max(err, 1e-18) ** 0.2, 0.15, 4)
    raise ArithmeticError("Step limit")


@entry("16.4b", "Bulirsch-Stoer midpoint extrapolation")
def bulirsch(formula="-y", y0=1.0, T=1.0, steps=4, levels=4, mode="polynomial"):
    """Use polynomial or rational extrapolation at squared substep zero."""
    f = expression(formula, "ty")
    h = T / steps
    y = y0
    for i in range(steps):
        estimates = []
        t = i * h
        for m in range(2, 2 * levels + 1, 2):
            d = h / m
            a = y
            b = y + d * f(t, y)
            for j in range(1, m):
                a, b = b, a + 2 * d * f(t + j * d, b)
            estimates.append([d * d, (a + b + d * f(t + h, b)) / 2])
        y = (
            bs(estimates, 0.0)
            if mode == "rational"
            else neville(estimates, 0.0)["neville"]
        )
    return y


@entry("16.5v", "Stormer-Verlet with user acceleration")
def stormer(formula="-x", x=1.0, v=0.0, h=0.01, steps=100):
    f = expression(formula)
    for _ in range(steps):
        v += h * f(x) / 2
        x += h * v
        v += h * f(x) / 2
    return dict(position=x, velocity=v)


@entry("16.6r", "Rosenbrock-Euler for stiff systems")
def rosen(formulas=["-100*y+u", "-u"], initial=[1.0, 1.0], T=1.0, steps=100):
    """Linearly implicit first-order Rosenbrock. Variables t,y,u,v."""
    f = rhs_functions(formulas)
    h = T / steps
    y = ar(initial, float)
    for i in range(steps):
        J = jac(lambda v: f(i * h, v), y)
        y += la.solve(np.eye(len(y)) - h * J, h * f(i * h, y))
    return y


@entry("16.7a", "Adams-Bashforth-Moulton PECE and RK4")
def abm(formulas=["-y"], initial=[1.0], T=1.0, steps=32, method="abm"):
    """Use abm or rk4 with t,y,u,v. RK4 seeds three steps."""
    f = rhs_functions(formulas)
    y = ar(initial, float)
    h = T / steps
    F = []
    for i in range(steps):
        t = i * h
        F.append(f(t, y))
        if i < 3 or method == "rk4":
            y = rkstep(f, t, y, h)
        else:
            predicted = y + h / 24 * (55 * F[-1] - 59 * F[-2] + 37 * F[-3] - 9 * F[-4])
            y = y + h / 24 * (9 * f(t + h, predicted) + 19 * F[-1] - 5 * F[-2] + F[-3])
    return y


@entry("17.3r", "Block Newton relaxation and shooting")
def boundary(formula="y", endpoints=[0.0, 1.0], n=24, method="relax", match=0.5):
    """Solve y double prime = f(t,y,v) on [0,1]. Choose relax, shoot or match."""
    f = expression(formula, "tyv")
    a, b = endpoints

    def rhs(t, y):
        return ar([y[1], f(t, *y)])

    def march(t, z, u, s):
        r = it.solve_ivp(rhs, [t, z], [u, s], rtol=1e-9, atol=1e-11)
        if not r.success:
            raise ArithmeticError(r.message)
        return r.y[:, -1]

    if method == "shoot":
        return opt.newton(lambda s: march(0, 1, a, s)[0] - b, b - a)
    if method == "match":
        return checked(
            opt.root(
                lambda v: march(0, match, a, v[0]) - march(1, match, b, v[1]),
                [b - a] * 2,
            )
        )
    t = grid(0, 1, n + 1)
    Y = np.c_[grid(a, b, n + 1), np.full(n + 1, b - a)]
    for _ in range(20):
        M = sparse.lil_matrix((2 * n + 2, 2 * n + 2))
        r = np.zeros(2 * n + 2)
        M[0, 0] = M[-1, -2] = 1
        for j in range(n):
            z = Y[j : j + 2].mean(0)
            u = (j + 0.5) / n
            G = jac(lambda w: rhs(u, w), z) / (2 * n)
            k = 2 * j
            M[k + 1 : k + 3, k : k + 4] = np.hstack((-np.eye(2) - G, np.eye(2) - G))
            r[k + 1 : k + 3] = Y[j + 1] - Y[j] - rhs(u, z) / n
        if la.norm(r) < 1e-10:
            return dict(t=t, state=Y)
        Y -= sl.spsolve(M.tocsr(), r).reshape(-1, 2)
    raise ArithmeticError("Relaxation limit")


@entry("17.4e", "Spheroidal eigenvalue and unknown BVP parameter")
def eigenbvp(m=0, n=2, c=1.0, mode="prolate"):
    """prolate or oblate returns the characteristic value. string solves a unit vibrating string with unknown frequency."""
    if mode == "string":
        x = grid(0, 1, 20)
        r = it.solve_bvp(
            lambda t, y, p: np.vstack((y[1], -p[0] ** 2 * y[0])),
            lambda a, b, p: ar([a[0], b[0], a[1] - 1]),
            x,
            np.vstack((np.sin(pi * x) / pi, np.cos(pi * x))),
            p=[3.0],
            tol=1e-7,
        )
        if not r.success:
            raise ArithmeticError(r.message)
        return r.p
    return (sp.pro_cv if mode == "prolate" else sp.obl_cv)(m, n, c)


@entry("17.5m", "Gradient equidistribution of mesh points")
def redistribute(table=sample, n=16):
    x, y = points(table)
    s = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(y)))]
    return np.interp(grid(0, s[-1], n + 1), s, x)


@entry("17.6s", "Regular singular radial equation by series start")
def singular(epsilon=1e-5, end=1.0, k=1.0):
    """Unit central value, y double prime + 2 y prime / x + k squared y = 0."""
    h = epsilon
    r = it.solve_ivp(
        lambda x, y: [y[1], -2 * y[1] / x - k * k * y[0]],
        [h, end],
        [1 - (k * h) ** 2 / 6, -k * k * h / 3],
        rtol=1e-10,
        atol=1e-12,
    )
    if not r.success:
        raise ArithmeticError(r.message)
    return r.y[:, -1]


@entry("18.1n", "Nystrom, Volterra and singularity subtraction")
def integral(
    kernel="x*y", formula="1+x", factor=0.2, n=12, method="fredholm", bounds=[0.0, 1.0]
):
    """u = f + factor integral K u. fredholm uses Gaussian nodes, volterra uses trapezoids, singular divides by sqrt(abs(x-y))."""
    K = expression(kernel, "xy")
    f = expression(formula)
    a, b = bounds
    if method == "volterra":
        t = grid(a, b, n + 1)
        h = (b - a) / n
        u = [f(a)]
        for i, x in enumerate(t[1:], 1):
            v = sum((0.5 if j == 0 else 1) * K(x, t[j]) * u[j] for j in range(i))
            u.append((f(x) + factor * h * v) / (1 - factor * h * K(x, x) / 2))
        return dict(nodes=t, solution=u)
    z, w = sp.roots_legendre(n)
    t = a + (z + 1) * (b - a) / 2
    w = w * (b - a) / 2
    M = np.vectorize(K)(t[:, None], t) * w
    if method == "singular":
        D = abs(t[:, None] - t)
        np.fill_diagonal(D, 1)
        M /= np.sqrt(D)
        M += np.diag(
            np.diag(np.vectorize(K)(t[:, None], t))
            * (2 * (np.sqrt(t - a) + np.sqrt(b - t)) - (w / np.sqrt(D)).sum(1))
        )
    return dict(nodes=t, solution=la.solve(np.eye(n) - factor * M, list(map(f, t))))


@entry("18.4c", "Gaussian MAP with covariance matrices")
def mapfit(
    matrix=A,
    data=b,
    prior=[0, 0, 0],
    noise=np.eye(3).tolist(),
    covariance=np.eye(3).tolist(),
):
    M = ar(matrix, float)
    C = ar(covariance, float)
    return ar(prior) + C @ M.T @ la.solve(M @ C @ M.T + noise, ar(data) - M @ prior)


@entry("18.5t", "General Tikhonov and truncated SVD")
def regularize(matrix=A, data=b, penalty=[[1, -1, 0], [0, 1, -1]], weight=0.1, rank=2):
    M = ar(matrix, float)
    L = ar(penalty, float)
    u, s, v = la.svd(M, full_matrices=False)
    return dict(
        tikhonov=la.solve(M.T @ M + weight * (L.T @ L), M.T @ data),
        truncated=v[:rank].T @ ((u[:, :rank].T @ data) / s[:rank]),
    )


@entry("18.6c", "Backus-Gilbert with correlated noise")
def bg(matrix=A, noise=np.eye(3).tolist(), target=0.5, weight=0.1):
    G = ar(matrix, float)
    R = G.sum(1)
    x = grid(0, 1, G.shape[1])
    w = la.solve((G * (x - target) ** 2) @ G.T + weight * ar(noise), R)
    w /= R @ w
    return dict(weights=w, resolution=w @ G, variance=w @ noise @ w)


@entry("18.7m", "Maximum entropy image deconvolution")
def image(
    data=[[0.1, 0.2, 0.1], [0.2, 0.6, 0.2], [0.1, 0.2, 0.1]],
    psf=[[0, 0.1, 0], [0.1, 0.6, 0.1], [0, 0.1, 0]],
    prior=0.1,
    sigma=0.05,
    alpha=0.3,
):
    """Positive intensities and odd PSF dimensions. The prior may be a scalar or an image."""
    b = ar(data)
    p = ar(psf)
    m = np.broadcast_to(prior, b.shape)
    if min(p.shape) % 2 == 0 or not all(k % 2 for k in p.shape) or m.min() <= 0:
        raise ValueError("Use an odd PSF and positive prior")

    def objective(x):
        u = x.reshape(b.shape)
        r = signal.convolve2d(u, p, "same") - b
        return (
            0.5 * np.sum((r / sigma) ** 2) + alpha * np.sum(u * np.log(u / m) - u + m),
            (
                signal.correlate2d(r, p, "same") / sigma**2 + alpha * np.log(u / m)
            ).ravel(),
        )

    return checked(
        opt.minimize(
            objective,
            m.flatten(),
            jac=True,
            bounds=[(1e-10, None)] * b.size,
            method="L-BFGS-B",
        )
    ).reshape(b.shape)


@entry("19.1f", "Periodic Lax-Wendroff, upwind and TVD flux correction")
def advection(u=[0.0, 0.0, 1.0, 1.0, 0.0, 0.0], courant=0.5, steps=3, method="tvd"):
    """Use tvd (minmod limiter), upwind or lax. Absolute Courant number at most one."""
    c = abs(courant)
    if c > 1:
        raise ValueError("Courant limit exceeded")
    x = ar(u if courant >= 0 else u[::-1], float)
    for _ in range(steps):
        d = np.roll(x, -1) - x
        s = np.roll(d, 1)
        if method == "tvd":
            d = np.where(d * s > 0, np.sign(d) * np.minimum(abs(d), abs(s)), 0)
        if method == "upwind":
            d = np.zeros_like(d)
        F = c * (x + 0.5 * (1 - c) * d)
        x = x - F + np.roll(F, 1)
    return x if courant >= 0 else x[::-1]


def second(n):
    return np.diag(np.ones(n - 1), 1) + np.diag(np.ones(n - 1), -1) - 2 * np.eye(n)


@entry("19.2c", "Explicit, implicit and Crank-Nicolson diffusion")
def diffuse(u=[0.0, 1.0, 2.0, 1.0, 0.0], ratio=0.3, steps=3, method="cn"):
    """Fixed endpoints. ratio = diffusivity times dt divided by dx squared. Use explicit, implicit or cn."""
    t = {"cn": 0.5, "implicit": 1.0, "explicit": 0.0}[method]
    if ratio < 0 or (not t and ratio > 0.5):
        raise ValueError("Unstable ratio")
    x = ar(u, float).copy()
    M = ratio * second(len(x) - 2)
    B = np.eye(len(M)) - t * M
    for _ in range(steps):
        x[1:-1] += la.solve(B, ratio * np.diff(x, 2))
    return x


source = [[1.0, 2.0, 1.0], [2.0, 4.0, 2.0], [1.0, 2.0, 1.0]]


@entry("19.3a", "Alternating directions and operator splitting")
def adi(interior=source, rx=0.1, ry=0.1, steps=4, method="adi"):
    """Zero boundaries. Enter interior only. Select adi or split."""
    u = ar(interior, float)
    m, n = u.shape
    Y = ry * second(m)
    X = rx * second(n)
    I = np.eye(m)
    J = np.eye(n)
    for _ in range(steps):
        if method == "adi":
            v = la.solve(I - Y / 2, u @ (J + X / 2))
            u = la.solve(J - X / 2, ((I + Y / 2) @ v).T).T
        else:
            u = la.solve(J - X, la.solve(I - Y, u).T).T
    return u


def reduce_general(d, e, b):
    if len(d) == 1:
        return b / d
    a = d[1::2].copy()
    v = b[1::2].copy()
    for j, i in enumerate(range(1, len(d), 2)):
        for k in [i - 1, i + 1]:
            if k < len(d):
                t = e[min(i, k)] / d[k]
                a[j] -= t * e[min(i, k)]
                v[j] -= t * b[k]
    w = ar([-e[i] * e[i + 1] / d[i + 1] for i in range(1, len(d) - 2, 2)])
    x = np.zeros(len(d))
    x[1::2] = reduce_general(a, w, v)
    for i in range(0, len(d), 2):
        x[i] = (
            b[i]
            - (e[i - 1] * x[i - 1] if i else 0)
            - (e[i] * x[i + 1] if i + 1 < len(d) else 0)
        ) / d[i]
    return x


@entry("19.4f", "Fourier analysis and cyclic reduction")
def facr(rhs=source, dx=0.25, dy=0.25):
    """Solve minus Laplacian on a rectangular interior with homogeneous Dirichlet data."""
    t = fft.dst(ar(rhs, float), type=1, axis=1)
    m, n = t.shape
    for j in range(n):
        d = 2 / dy**2 + 4 * math.sin(pi * (j + 1) / (2 * (n + 1))) ** 2 / dx**2
        t[:, j] = reduce_general(np.full(m, d), np.full(m - 1, -1 / dy**2), t[:, j])
    return fft.idst(t, type=1, axis=1)


@entry("19.5s", "Jacobi, Gauss-Seidel and red-black SOR")
def elliptic(rhs=source, h=0.25, omega=1.25, method="sor", tol=1e-10):
    """Interior data, zero boundary, minus Laplacian. Methods jacobi, gs, sor."""
    b = h * h * ar(rhs)
    u = np.pad(np.zeros_like(b), 1)
    red = np.indices(b.shape).sum(0) % 2 == 0

    def err():
        return (
            b
            + u[1:-1, :-2]
            + u[1:-1, 2:]
            + u[2:, 1:-1]
            + u[:-2, 1:-1]
            - 4 * u[1:-1, 1:-1]
        )

    for k in range(25000):
        r = err()
        if np.max(abs(r)) < tol:
            return dict(solution=u[1:-1, 1:-1], sweeps=k)
        if method == "jacobi":
            u[1:-1, 1:-1] += r / 4
        elif method == "gs":
            for i, j in np.ndindex(b.shape):
                u[i + 1, j + 1] = (
                    b[i, j]
                    + u[i, j + 1]
                    + u[i + 2, j + 1]
                    + u[i + 1, j]
                    + u[i + 1, j + 2]
                ) / 4
        else:
            for mask in [red, ~red]:
                u[1:-1, 1:-1][mask] += omega * err()[mask] / 4
    raise ArithmeticError("Relaxation limit")


@entry("19.6f", "Full multigrid and two-dimensional V cycles")
def fmg(n=16, cycles=4, formula="2*pi^2*sin(pi*x)*sin(pi*y)", mode="fmg"):
    """Unit square, zero boundary, power-of-two mesh. fmg or v."""
    if n < 2 or n & (n - 1):
        raise ValueError("Power of two required")

    def prolong(x):
        y = np.zeros((len(x) * 2 - 1,) * 2)
        y[::2, ::2] = x
        y[1::2, ::2] = (x[1:] + x[:-1]) / 2
        y[:, 1::2] = (y[:, ::2][:, :-1] + y[:, ::2][:, 1:]) / 2
        return y

    def restrict(x):
        return signal.convolve2d(x, np.outer([1, 2, 1], [1, 2, 1]) / 4, "same")[
            ::2, ::2
        ]

    def residual(x, b):
        return (
            b[1:-1, 1:-1]
            + x[1:-1, :-2]
            + x[1:-1, 2:]
            + x[:-2, 1:-1]
            + x[2:, 1:-1]
            - 4 * x[1:-1, 1:-1]
        )

    def cycle(x, b):
        if len(x) == 3:
            x[1, 1] = b[1, 1] / 4
            return x
        for phase in [0, 1]:
            for _ in range(4):
                x[1:-1, 1:-1] += residual(x, b) / 6
            if not phase:
                r = restrict(np.pad(residual(x, b), 1))
                x += prolong(cycle(np.zeros_like(r), r))
        return x

    def solve(b):
        x = (
            prolong(solve(restrict(b)))
            if mode == "fmg" and len(b) > 3
            else np.zeros_like(b)
        )
        for _ in range(cycles):
            x = cycle(x, b)
        return x

    t = grid(0, 1, n + 1)[1:-1]
    b = np.pad(np.vectorize(expression(formula, "xy"))(t, t[:, None]) / n**2, 1)
    x = solve(b)
    return dict(interior=x[1:-1, 1:-1], scaled_residual=abs(residual(x, b)).max())


@entry("20.1m", "Machine arithmetic diagnostics")
def machar():
    import sys

    a = 1.0
    digits = 0
    while a + 1 != a:
        a *= 2
        digits += 1
    b = 1.0
    while a + b == a:
        b *= 2
    eps = 1.0
    while 1 + eps / 2 != 1:
        eps /= 2
    t = 1.0
    while t / 2:
        t /= 2
    return dict(
        radix=int((a + b) - a),
        digits=digits,
        epsilon=eps,
        normal_min=sys.float_info.min,
        subnormal_min=t,
        maximum=sys.float_info.max,
    )


@entry("20.2d", "Gray decoding and sequence")
def gray(code=10, bits=4):
    if code < 0 or not 1 <= bits <= 16:
        raise ValueError("Nonnegative code and 1 to 16 bits required")
    v = code
    while code:
        code >>= 1
        v ^= code
    return dict(decoded=v, sequence=[j ^ (j >> 1) for j in range(2**bits)])


@entry("20.3c", "CRC-16 CCITT-FALSE, CRC-32 and checksum")
def crc(text="123456789"):
    d = text.encode()
    return dict(
        crc16=hex(binascii.crc_hqx(d, 65535)),
        crc32=hex(binascii.crc32(d)),
        sum8=sum(d) % 256,
    )


@entry("20.4d", "Huffman prefix decoding")
def decode(bits="10011", codes={"a": "0", "b": "10", "c": "11"}):
    inv = {v: k for k, v in codes.items()}
    s = ""
    out = ""
    if len(inv) != len(codes) or any(
        x.startswith(y) for x in inv for y in inv if x != y
    ):
        raise ValueError("Not prefix-free")
    for bit in bits:
        s += bit
        if s in inv:
            out += inv[s]
            s = ""
    if s:
        raise ValueError("Incomplete symbol")
    return out


@entry("20.5d", "Exact arithmetic decoding")
def arithmetic_decode(value="1/2", frequencies={"a": 3, "b": 1, "n": 2}):
    x = Fraction(value)
    n = sum(frequencies.values())
    out = ""
    if not 0 <= x < 1 or min(frequencies.values()) <= 0:
        raise ValueError("Invalid code or frequencies")
    for _ in range(n):
        j = 0
        for c, m in sorted(frequencies.items()):
            if n * x < j + m:
                x = (n * x - j) / m
                out += c
                break
            j += m
    return out


@entry("20.6f", "Arbitrary precision arithmetic and FFT digit product")
def big(left="12345678901234567890", right="9876543210", digits=60):
    """Signed decimal integer strings. FFT product checked against independent exact multiplication."""

    def unpack(s):
        s = s.lstrip("+-")
        if not s.isdigit():
            raise ValueError("Use integer strings")
        return [int(c) for c in reversed(s)]

    a, b = unpack(left), unpack(right)
    v = np.rint(signal.fftconvolve(a, b)).astype(np.int64)
    carry = 0
    out = []
    for k in v:
        carry, r = divmod(carry + int(k), 10)
        out.append(str(r))
    s = (str(carry) + "".join(out[::-1])).lstrip("0") or "0"
    x, y = decimal.Decimal(left), decimal.Decimal(right)
    if (x < 0) != (y < 0) and s != "0":
        s = "-" + s
    with decimal.localcontext() as ctx:
        ctx.prec = max(len(a) + len(b) + 1, digits)
        if decimal.Decimal(s) != x * y:
            raise ArithmeticError("FFT rounding check failed")
        add = str(x + y)
        sub = str(x - y)
        ctx.prec = digits
        return dict(
            sum=add,
            difference=sub,
            product=s,
            quotient=str(x / y) if y else None,
            sqrt_abs_left=str(abs(x).sqrt()),
        )


@entry("12.5t", "Real or complex tensor transform and inverse")
def tensor_fft(data=[[[1, 2], [3, 4]], [[4, 3], [2, 1]]], real=True):
    """Real input array of any dimension. Returns spectrum and round-trip reconstruction."""
    x = ar(data)
    y = fft.rfftn(x) if real else fft.fftn(x)
    return dict(
        spectrum=y, reconstructed=fft.irfftn(y, s=x.shape) if real else fft.ifftn(y)
    )


@entry("13.1d", "Linear convolution and FFT deconvolution of observations")
def fft_inverse(data=[1, 2, 1, 0], kernel=[0.75, 0.25], regularization=1e-8):
    """Returns linear convolution and separately estimates the source of circularly blurred input data."""
    x = ar(data)
    h = fft.fft(kernel, len(x))
    X = fft.fft(x)
    return dict(
        convolution=signal.fftconvolve(x, kernel),
        deconvolution=fft.ifft(X * h.conj() / (abs(h) ** 2 + regularization)).real,
    )


@entry("5.9c", "Differentiate, integrate and convert a Chebyshev series")
def chebops(c=[1.0, 2.0, 3.0], limits=[-1, 1]):
    p = Cheb(c, domain=limits)
    return dict(
        derivative=p.deriv().coef,
        primitive=p.integ(lbnd=limits[0]).coef,
        power=p.convert(kind=Poly).coef,
    )


@entry("11.1v", "Jacobi eigenpairs by plane rotations")
def jacobi_vectors(matrix=A, tol=1e-12):
    M = ar(matrix, float)
    Q = np.eye(len(M))
    if not np.allclose(M, M.T):
        raise ValueError("Use symmetric input")
    for _ in range(5000):
        i, j = np.unravel_index(np.triu(abs(M), 1).argmax(), M.shape)
        if i == j or abs(M[i, j]) <= tol:
            return dict(values=M.diagonal(), vectors=Q)
        t = 0.5 * math.atan2(2 * M[i, j], M[j, j] - M[i, i])
        R = np.eye(len(M))
        R[i, i] = R[j, j] = math.cos(t)
        R[i, j] = math.sin(t)
        R[j, i] = -math.sin(t)
        M = R.T @ M @ R
        Q = Q @ R
    raise ArithmeticError("Jacobi limit")


@entry("11.7t", "Shifted inverse iteration with residual tolerance")
def invstep(matrix=A, shift=2.5, tol=1e-10):
    M = ar(matrix, float)
    x = np.arange(1, len(M) + 1, dtype=float)
    B = M - shift * np.eye(len(M))
    for i in range(1000):
        v = la.solve(B, x)
        x = v / la.norm(v)
        val = x @ M @ x
        err = la.norm(M @ x - val * x)
        if err < tol:
            return dict(value=val, vector=x, residual=err, iterations=i + 1)
    raise ArithmeticError("No convergence")


@entry("17.6i", "Internal boundary on a forced interval")
def interior(formula="sin(pi*x)", ends=[0.0, 0.0], node=0.5, value=1.0, n=16):
    """Solve minus u double prime = f on each side of a prescribed interior value."""
    f = expression(formula)
    x = []
    y = []
    if not 0 < node < 1:
        raise ValueError("Node must be interior")
    for l, r, u, v in [(0, node, ends[0], value), (node, 1, value, ends[1])]:
        t = grid(l, r, n + 1)
        b = ar(list(map(f, t[1:-1]))) * ((r - l) / n) ** 2
        b[0] += u
        b[-1] += v
        x.extend(t[:-1])
        y.extend(np.r_[u, la.solve(-second(n - 1), b)])
    return dict(x=x + [1], y=y + [ends[1]])
