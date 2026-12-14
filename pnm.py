"""Python_Numerical_Methods 1.1.0. Run python pnm.py for the menu."""

import sys, json, argparse, math, heapq, zlib, hashlib, decimal, inspect
from collections import Counter
from fractions import Fraction
from pathlib import Path
import numpy as np
from numpy import array as arr, linspace as grid, exp, sin, cos, pi
import scipy, pywt
from scipy import (
    linalg as la,
    optimize as opt,
    special as sp,
    integrate as it,
    interpolate as ip,
    stats,
    signal,
    fft,
    sparse,
    odr,
)
from numpy.polynomial import Chebyshev, Polynomial

chapters = "Arithmetic|Linear systems|Interpolation|Quadrature|Evaluation|Special functions|Sampling|Sorting|Roots|Optimization|Eigenproblems|Transforms|Signals|Statistics|Regression|Initial values|Boundary values|Integral and inverse problems|PDEs|Coding and precision".split(
    "|"
)
registry = {}


def add(key, name, fn, **defaults):
    assert key not in registry
    registry[key] = (name, fn, defaults)


A = [[4.0, 1.0], [1.0, 3.0]]
b = [1.0, 2.0]
x = [0.0, 1.0, 2.0, 3.0, 4.0]
y = [1.0, 3.0, 4.0, 7.0, 9.0]


def elimination(A, b, full):
    M = np.column_stack((A, b)).astype(float)
    n = len(b)
    if M.shape != (n, n + 1):
        raise ValueError("Expected square A and vector b")
    for k in range(n):
        j = k + np.argmax(abs(M[k:, k]))
        M[[k, j]] = M[[j, k]]
        if M[k, k] == 0:
            raise ValueError("Singular matrix")
        M[k] /= M[k, k]
        for i in range(0 if full else k + 1, n):
            if i != k:
                M[i] -= M[i, k] * M[k]
    for i in reversed(range(n)):
        if not full:
            M[i, -1] -= M[i, i + 1 : n] @ M[i + 1 :, -1]
    return M[:, -1]


def refine(A, b):
    u = la.solve(A, b).astype("f").astype(float)
    return u + la.solve(A, b - A @ u)


def strassen(a, b):
    a, b = arr(a), arr(b)
    if a.shape != b.shape or a.shape[0] != a.shape[1] or len(a) & (len(a) - 1):
        raise ValueError("Equal square power-of-two matrices required")
    if len(a) == 1:
        return a * b

    def split(v):
        return [q for w in np.vsplit(v, 2) for q in np.hsplit(w, 2)]

    e, f, g, h = split(a)
    i, j, k, l = split(b)
    p, q, r, s, t, u, v = [
        strassen(*pair)
        for pair in [
            (e + h, i + l),
            (g + h, i),
            (e, j - l),
            (h, k - i),
            (e + f, l),
            (g - e, i + j),
            (f - h, k + l),
        ]
    ]
    return np.block([[p + s - t + v, r + t], [q + s, p - q + r + u]])


add("1.1", "Cumulative sums", np.cumsum, a=y)
add(
    "1.2",
    "Ordinary and compensated sums",
    lambda a: [sum(a), math.fsum(a)],
    a=[1e16, 1, -1e16],
)
for k, (label, f) in enumerate(
    [
        ("Gauss-Jordan", lambda A, b: elimination(A, b, True)),
        ("Gaussian elimination", lambda A, b: elimination(A, b, False)),
        ("LU solve", lambda A, b: la.lu_solve(la.lu_factor(A), b)),
        ("Banded solve", lambda A, b: la.solve_banded((1, 1), A, b)),
        ("Mixed precision refinement", refine),
        (
            "SVD least squares",
            lambda A, b: la.lstsq(arr(A), arr(b), lapack_driver="gelsd")[0],
        ),
        ("Sparse solve", lambda A, b: sparse.linalg.spsolve(sparse.csr_matrix(A), b)),
        ("Toeplitz solve", lambda A, b: la.solve_toeplitz(A, b)),
        ("Cholesky solve", lambda A, b: la.cho_solve(la.cho_factor(arr(A)), arr(b))),
        ("QR solve", lambda A, b: la.solve_triangular(la.qr(A)[1], la.qr(A)[0].T @ b)),
    ],
    1,
):
    add(f"2.{k}", label, f, A={4: [[0, 1], [4, 3], [1, 0]], 8: [4, 1]}.get(k, A), b=b)
add("2.8v", "Vandermonde solve", lambda x, b: la.solve(np.vander(x), b), x=x, b=y)
add("2.11", "Strassen product", strassen, a=A, b=A)
for k, (name, fn) in enumerate(
    [
        ("Barycentric polynomial", ip.BarycentricInterpolator),
        ("Floater-Hormann rational", ip.FloaterHormannInterpolator),
        ("Cubic spline", ip.CubicSpline),
    ],
    1,
):
    add(f"3.{k}", name, lambda x, y, t, f=fn: f(x, y)(t), x=x, y=y, t=1.5)
add("3.4", "Ordered insertion index", np.searchsorted, a=x, v=2.4)
add(
    "3.5",
    "Polynomial coefficients, descending",
    lambda x, y: ip.lagrange(x, y).c,
    x=x,
    y=y,
)
add(
    "3.6",
    "Bilinear interpolation",
    lambda z, t: ip.interpn(tuple(map(np.arange, np.shape(z))), z, [t]),
    z=A,
    t=[0.3, 0.7],
)


def quad(n, rule):
    t = grid(0, 1, n + 1)
    if rule == "Simpson" and n % 2:
        raise ValueError("Use an even n")
    return {"Simpson": it.simpson, "trapezoid": it.trapezoid, "Romberg": it.romb}[rule](
        exp(t), dx=1 / n
    )


for i, r in enumerate(["Simpson", "trapezoid", "Romberg"], 1):
    add(f"4.{i}", r + " integral of exp(x) on [0,1]", lambda n, r=r: quad(n, r), n=16)
add(
    "4.4",
    "Improper exponential tail",
    lambda rate: it.quad(lambda t: exp(-rate * t), 0, np.inf)[0],
    rate=2,
)
add(
    "4.5", "Gauss-Legendre exponential", lambda n: it.fixed_quad(exp, 0, 1, n=n)[0], n=5
)
add(
    "4.6",
    "Unit square integral of (x+y)^p",
    lambda p: it.dblquad(lambda y, x: (x + y) ** p, 0, 1, 0, 1)[0],
    p=2,
)


def cf(a):
    t = a[-1]
    for v in a[-2::-1]:
        t = v + 1 / t
    return t


def rational(n, t):
    z = np.cos(pi * (np.arange(2 * n + 1) + 0.5) / (2 * n + 1))
    V = np.polynomial.chebyshev.chebvander(z, n)
    c = la.solve(np.column_stack([V, -exp(z[:, None]) * V[:, 1:]]), exp(z))
    return Chebyshev(c[: n + 1])(t) / Chebyshev(np.r_[1, c[n + 1 :]])(t)


add(
    "5.1",
    "Exponential series",
    lambda x, n: math.fsum(x**i / math.factorial(i) for i in range(n)),
    x=0.5,
    n=12,
)
add("5.2", "Finite continued fraction", cf, a=[1, 2, 2, 2])
add(
    "5.3",
    "Rational polynomial",
    lambda a, b, x: Polynomial(a)(x) / Polynomial(b)(x),
    a=b,
    b=[2, 1],
    x=2.0,
)
add("5.4", "Complex square root", lambda re, im: np.sqrt(complex(re, im)), re=-1, im=2)
add("5.5", "Clenshaw evaluation", lambda c, t: Chebyshev(c)(t), c=y, t=0.3)
add("5.6", "Polynomial roots", np.roots, p=[1, -3, 2])
add(
    "5.7",
    "Central derivative of exp",
    lambda x, h: (exp(x + h) - exp(x - h)) / (2 * h),
    x=1.0,
    h=1e-5,
)
for i, (label, f) in enumerate(
    [
        ("Chebyshev coefficients", lambda p: p.coef),
        ("Derivative and primitive", lambda p: [p.deriv().coef, p.integ().coef]),
        ("Power coefficients", lambda p: p.convert(kind=Polynomial).coef),
        (
            "Economized polynomial",
            lambda p: p.truncate(4).convert(kind=Polynomial).coef,
        ),
    ],
    8,
):
    add(
        f"5.{i}",
        label + " for exp",
        lambda n, f=f: f(Chebyshev.interpolate(exp, n)),
        n=8,
    )
add(
    "5.12",
    "Pade approximation of exp",
    lambda m, t: (lambda p, q: p(t) / q(t))(
        *ip.pade([1 / math.factorial(i) for i in range(2 * m + 1)], m)
    ),
    m=3,
    t=0.5,
)
add("5.13", "Rational Chebyshev collocation of exp", rational, n=3, t=0.5)
add(
    "5.14",
    "Complex exponential by path integration",
    lambda z: 1
    + it.quad(lambda t: complex(*z) * exp(t * complex(*z)), 0, 1, complex_func=True)[0],
    z=[0, 1],
)
for i, (label, f) in enumerate(
    [
        (
            "Gamma, beta, factorial and binomial",
            lambda t: [sp.gamma(t), sp.beta(t, 2), sp.factorial(t), sp.binom(t, 2)],
        ),
        (
            "Incomplete gamma, erf, chi-square and Poisson CDF",
            lambda t: [
                sp.gammainc(2, t),
                sp.erf(t),
                stats.chi2.cdf(t, 3),
                stats.poisson.cdf(t, 2),
            ],
        ),
        ("Exponential integral", sp.expi),
        (
            "Incomplete beta and t, F, binomial CDF",
            lambda t: [
                sp.betainc(2, 3, t / 10),
                stats.t.cdf(t, 4),
                stats.f.cdf(t, 4, 5),
                stats.binom.cdf(t, 10, 0.4),
            ],
        ),
        ("Bessel J and Y", lambda t: [sp.jv(1, t), sp.yv(1, t)]),
        ("Modified Bessel I and K", lambda t: [sp.iv(1, t), sp.kv(1, t)]),
        (
            "Fractional J, Airy and spherical Bessel",
            lambda t: [sp.jv(0.3, t), sp.airy(t), sp.spherical_jn(1, t)],
        ),
        ("Spherical harmonic Y21", lambda t: sp.sph_harm_y(2, 1, t, 0.2)),
        ("Fresnel, Si and Ci", lambda t: [sp.fresnel(t), sp.sici(t)]),
        ("Dawson integral", sp.dawsn),
        (
            "Elliptic and Jacobi functions",
            lambda t: [sp.ellipk(0.5), sp.ellipe(0.5), sp.ellipj(t, 0.5)],
        ),
        ("Hypergeometric function", lambda t: sp.hyp2f1(1, 2, 3, t / 10)),
    ],
    1,
):
    add(f"6.{i}", label, lambda t, f=f: f(t), t=3)


def adaptive(rng, n, a=0.0, b=1.0):
    if n < 32:
        return (b - a) * np.mean(exp(rng.uniform(a, b, n)))
    m = (a + b) / 2
    s = np.std(exp(rng.uniform(a, m, 8)))
    t = np.std(exp(rng.uniform(m, b, 8)))
    k = int(np.clip(round((n - 16) * s / (s + t)), 4, n - 20))
    return adaptive(rng, k, a, m) + adaptive(rng, n - 16 - k, m, b)


for i, (name, fn) in enumerate(
    [
        ("Uniform", lambda g, n: g.random(n)),
        (
            "Exponential and Gaussian",
            lambda g, n: [g.exponential(size=n), g.normal(size=n)],
        ),
        (
            "Gamma, Poisson and binomial",
            lambda g, n: [g.gamma(2, size=n), g.poisson(2, n), g.binomial(5, 0.3, n)],
        ),
        ("Random bits", lambda g, n: g.integers(2, size=n)),
        (
            "Hash counter uniforms",
            lambda g, n: [
                int.from_bytes(
                    hashlib.sha256(f"{g.integers(2**32)}-{j}".encode()).digest()[:6],
                    "big",
                )
                / 2**48
                for j in range(n)
            ],
        ),
        ("Monte Carlo integral of exp", lambda g, n: np.mean(exp(g.random(n)))),
        ("Scrambled Sobol points", lambda g, n: stats.qmc.Sobol(2, seed=g).random(n)),
        ("Recursive stratified integral of exp", adaptive),
    ],
    1,
):
    add(
        f"7.{i}",
        name,
        lambda n, seed, f=fn: f(np.random.default_rng(seed), n),
        n=256 if i in (6, 8) else 8,
        seed=42,
    )


def shell(a, gaps):
    a = list(a)
    for g in gaps:
        for i in range(g, len(a)):
            while i >= g and a[i - g] > a[i]:
                a[i - g], a[i] = a[i], a[i - g]
                i -= g
    return a


def classes(edges):
    d = {v: v for e in edges for v in e}
    for i, j in edges:
        a, b = d[i], d[j]
        d = {k: a if v == b else v for k, v in d.items()}
    return d


for k, (name, f) in enumerate(
    [
        ("Insertion and Shell", lambda a: [shell(a, [1]), shell(a, [5, 3, 1])]),
        ("Quicksort", lambda a: np.sort(a, kind="quicksort")),
        ("Heapsort", lambda a: np.sort(a, kind="heapsort")),
        ("Index and rank", lambda a: [np.argsort(a), stats.rankdata(a)]),
    ],
    1,
):
    add(f"8.{k}", name, f, a=[4, 1, 2, 7, 3, 6])
add("8.5", "Mth largest", lambda a, m: np.partition(a, -m)[-m], a=y, m=2)
add("8.6", "Equivalence classes", classes, edges=[[1, 2], [3, 4], [2, 5]])


def false_position(f, a, b):
    if f(a) * f(b) > 0:
        raise ValueError("No sign change")
    for i in range(200):
        c = a - f(a) * (b - a) / (f(b) - f(a))
        if abs(f(c)) < 1e-12:
            return c
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    raise ValueError("No convergence")


for k, m in [
    ("1", "bisect"),
    ("2", "secant"),
    ("2f", "false position"),
    ("2r", "ridder"),
    ("3", "brentq"),
    ("4", "newton"),
]:

    def root(a, b, m=m):
        f = lambda t: cos(t) - t
        if m == "false position":
            return false_position(f, a, b)
        res = opt.root_scalar(
            f, method=m, bracket=[a, b], x0=a, x1=b, fprime=lambda t: -sin(t) - 1
        )
        if not res.converged:
            raise ArithmeticError(res.flag)
        return res.root

    add("9." + k, m + " for cos(x) - x", root, a=0.0, b=1.0)
add("9.5", "Polynomial zeros", np.roots, p=[1, 0, 0, -1])


def system(v, damp):
    u = arr(v, float)
    f = lambda u: arr([u @ u - 1, u[0] - u[1]])
    for _ in range(80):
        if la.norm(f(u)) < 1e-12:
            return u
        s = la.solve([2 * u, [1, -1]], f(u))
        while damp and la.norm(f(u - s)) >= la.norm(f(u)):
            s /= 2
            if la.norm(s) < 1e-16:
                raise ArithmeticError("Line search failed")
        u -= s
    raise ArithmeticError("No convergence")


for k in (6, 7):
    add(
        f"9.{k}",
        ("Damped " if k == 7 else "") + "Newton on circle and diagonal",
        lambda v, k=k: system(v, k == 7),
        v=[0.3, 0.9],
    )
for k, m in enumerate(
    ["golden", "brent", "BFGS", "Nelder-Mead", "Powell", "CG", "BFGS"], 1
):

    def minimum(v, m=m, k=k):
        if k < 3:
            r = opt.minimize_scalar(lambda t: (t - v) ** 2, method=m)
        elif k == 3:
            r = opt.minimize(
                lambda t: (t[0] - v) ** 2, [0.0], jac=lambda t: 2 * (t - v), method=m
            )
        else:
            r = opt.minimize(opt.rosen, v, method=m)
        if not r.success:
            raise ArithmeticError(r.message)
        return r.x

    add(
        f"10.{k}",
        m + (" quadratic" if k < 4 else " Rosenbrock"),
        minimum,
        v=2 if k < 4 else [-1.2, 1.0],
    )
add(
    "10.8",
    "Dual simplex linear program",
    lambda c, A, b: opt.linprog(c, A, b, method="highs-ds").x,
    c=[-1, -2],
    A=A,
    b=b,
)
add(
    "10.9",
    "Dual annealing Rosenbrock",
    lambda seed: opt.dual_annealing(opt.rosen, [(-2, 2)] * 2, seed=seed, maxiter=50).x,
    seed=42,
)


def jacobi(A):
    M = arr(A, float)
    for _ in range(500):
        i, j = np.unravel_index(np.triu(abs(M), 1).argmax(), M.shape)
        if i == j or abs(M[i, j]) < 1e-13:
            return np.diag(M)
        t = 0.5 * np.arctan2(2 * M[i, j], M[j, j] - M[i, i])
        R = np.eye(len(M))
        R[i, i] = R[j, j] = cos(t)
        R[i, j] = sin(t)
        R[j, i] = -sin(t)
        M = R.T @ M @ R
    raise ArithmeticError("No convergence")


def inverse(A, shift, n):
    v = np.ones(len(A))
    for _ in range(n):
        v = la.solve(arr(A) - shift * np.eye(len(v)), v)
        v /= la.norm(v)
    return [v @ A @ v, v]


add("11.1", "Jacobi rotations", jacobi, A=A)
add(
    "11.2",
    "Symmetric Householder reduction",
    la.hessenberg,
    a=[[3, 1, 2], [1, 2, 1], [2, 1, 4]],
)
add("11.3", "Tridiagonal eigenpairs", la.eigh_tridiagonal, d=[2, 2, 2], e=[-1, -1])
add("11.4", "Hermitian eigenpairs", la.eigh, a=A)
add("11.5", "Hessenberg reduction", la.hessenberg, a=A)
add("11.6", "Real Schur decomposition", la.schur, a=A)
add("11.7", "Inverse iteration", inverse, A=A, shift=2, n=16)


def dft(a):
    j = np.arange(len(a))
    return exp(-2j * pi * np.outer(j, j) / len(a)) @ a


for k, (name, f) in enumerate(
    [
        ("Direct DFT", dft),
        ("FFT", fft.fft),
        (
            "Real, sine and cosine transforms",
            lambda a: [fft.rfft(a), fft.dst(a), fft.dct(a)],
        ),
        ("Multidimensional FFT", fft.fftn),
        ("Real multidimensional FFT", fft.rfftn),
        (
            "Row-wise then column-wise FFT",
            lambda a: fft.fft(fft.fft(a, axis=1), axis=0),
        ),
    ],
    1,
):
    add(f"12.{k}", name, lambda a, f=f: f(a), a=y if k <= 3 else A)


def ar(a, p):
    v = arr(a) - np.mean(a)
    c = np.correlate(v, v, "full")[len(v) - 1 :] / len(v)
    w = la.solve_toeplitz(c[:p], c[1 : p + 1])
    return w, c[0] - w @ c[1 : p + 1]


def spectrum(a, p):
    w, s = ar(a, p)
    f, h = signal.freqz([1], np.r_[1, -w])
    return [f, s * abs(h) ** 2]


wave = [0, 1, 2, 1, 0, -1, -2, -1] * 2
add(
    "13.1",
    "FFT convolution and regularized recovery",
    lambda a, h, r: (
        lambda F, H: [
            fft.irfft(F * H, n=len(a)),
            fft.irfft(F * H * H.conj() / (abs(H) ** 2 + r), n=len(a)),
        ]
    )(fft.rfft(a), fft.rfft(h, len(a))),
    a=wave,
    h=[0.7, 0.3],
    r=0.01,
)
add(
    "13.2",
    "FFT correlation",
    lambda a, b: signal.correlate(a, b, method="fft"),
    a=wave,
    b=wave,
)
add(
    "13.3",
    "Spectral Wiener shrinkage",
    lambda a, noise: (lambda F: fft.ifft(F * abs(F) ** 2 / (abs(F) ** 2 + noise)).real)(
        fft.fft(a)
    ),
    a=wave,
    noise=0.1,
)
add("13.4", "Periodogram", lambda a, fs: signal.periodogram(a, fs), a=wave, fs=8)
add("13.5", "FIR filter", lambda a, h: signal.lfilter(h, [1], a), a=wave, h=[0.5, 0.5])
add("13.6", "Linear prediction coefficients and variance", ar, a=wave, p=3)
add("13.7", "All-pole spectrum", spectrum, a=wave, p=3)
add(
    "13.8",
    "Lomb-Scargle power",
    lambda t, y, w: signal.lombscargle(arr(t, float), arr(y, float), arr(w, float)),
    t=[0, 0.6, 2, 3, 4],
    y=y,
    w=[0.1, 1, 2],
)
add(
    "13.9",
    "Fourier integral by rectangular sampling",
    lambda a, dt: dt * fft.fft(a),
    a=wave,
    dt=0.1,
)
add("13.10", "Haar wavelet transform", lambda a: pywt.dwt(a, "haar"), a=wave)
add("13.11", "Bandlimited resampling", lambda a, n: signal.resample(a, n), a=wave, n=32)

from inputs import expression, points
import matplotlib.pyplot as plt


def distance2(a, b):
    a, b = arr(a), arr(b)
    return max(
        abs(
            np.mean(np.all((a - z) * s >= 0, axis=1))
            - np.mean(np.all((b - z) * s >= 0, axis=1))
        )
        for z in np.vstack((a, b))
        for s in [[1, 1], [1, -1], [-1, 1], [-1, -1]]
    )


add(
    "14.1",
    "Mean, sample variance, skewness and excess kurtosis",
    lambda a: [np.mean(a), np.var(a, ddof=1), stats.skew(a), stats.kurtosis(a)],
    a=y,
)
for k, (label, f) in enumerate(
    [
        (
            "Welch and Levene tests",
            lambda a, b: [stats.ttest_ind(a, b, equal_var=False), stats.levene(a, b)],
        ),
        ("Two-sample KS test", stats.ks_2samp),
        ("Contingency chi-square", lambda a, b: stats.chi2_contingency([a, b])[:3]),
        ("Pearson correlation", stats.pearsonr),
        (
            "Spearman and Kendall correlations",
            lambda a, b: [stats.spearmanr(a, b), stats.kendalltau(a, b)],
        ),
    ],
    2,
):
    add(f"14.{k}", label, lambda a, b, f=f: f(a, b), a=y, b=[1, 4, 2, 6, 5])
add("14.7", "Maximum empirical quadrant difference", distance2, a=A, b=[[1, 2], [2, 3]])
add(
    "14.8",
    "Savitzky-Golay smoothing",
    lambda a, w, p: signal.savgol_filter(a, w, p),
    a=wave,
    w=5,
    p=2,
)
rows = "0 1; 1 3; 2 4; 3 7; 4 9"


def fit(table, model, start):
    x, y = points(table)
    f = expression(model, ["x"] + list("abcdef")[: len(start)])
    return opt.curve_fit(lambda x, *p: [f(t, *p) for t in x], x, y, p0=start)[0]


def interval(x, y):
    r = stats.linregress(x, y)
    return r.slope + arr([-1, 1]) * stats.t.ppf(0.975, len(x) - 2) * r.stderr


for k, label, f in [
    (1, "Gaussian MLE slope and intercept", lambda x, y: np.polyfit(x, y, 1)),
    (2, "Slope, intercept, r, p and slope SE", stats.linregress),
    (
        3,
        "Orthogonal line fit",
        lambda x, y: odr.ODR(odr.RealData(x, y), odr.unilinear, beta0=[1, 0])
        .run()
        .beta,
    ),
    (4, "Quadratic least squares", lambda x, y: np.polyfit(x, y, 2)),
    (6, "Slope interval at 95 percent", interval),
    (7, "Theil-Sen regression", stats.theilslopes),
]:
    add(f"15.{k}", label, lambda table, f=f: f(*points(table)), table=rows)
add("15.5", "Custom model fit", fit, table=rows, model="a*exp(b*x)", start=[1, 0.5])


def evolve(formula, y0, T, n, scheme):
    f = expression(formula, ("t", "y"))
    h = T / n
    u = y0
    if scheme in ("RK45", "Radau", "BDF"):
        r = it.solve_ivp(
            lambda t, v: [f(t, v[0])],
            (0, T),
            [u],
            method=scheme,
            rtol=1e-9,
            atol=1e-12,
            max_step=h,
        )
        if not r.success:
            raise ArithmeticError(r.message)
        return r.y[0, -1]

    def mid(t, u, h, m):
        d = h / m
        a = u
        b = u + d * f(t, u)
        for j in range(1, m):
            a, b = b, a + 2 * d * f(t + j * d, b)
        return (a + b + d * f(t + h, b)) / 2

    for i in range(n):
        t = i * h
        if scheme == "RK4":
            a = f(t, u)
            b = f(t + h / 2, u + h * a / 2)
            c = f(t + h / 2, u + h * b / 2)
            d = f(t + h, u + h * c)
            u += h * (a + 2 * b + 2 * c + d) / 6
        elif scheme == "midpoint":
            u = mid(t, u, h, 2)
        else:
            u = (4 * mid(t, u, h, 4) - mid(t, u, h, 2)) / 3
    return u


for k, name in [
    (1, "RK4"),
    (2, "RK45"),
    (3, "midpoint"),
    (4, "Richardson midpoint"),
    (6, "Radau"),
    (7, "BDF"),
]:
    add(
        f"16.{k}",
        name + " endpoint",
        lambda formula, y0, T, n, name=name: evolve(formula, y0, T, n, name),
        formula="-y",
        y0=1.0,
        T=1.0,
        n=10,
    )


def verlet(q, v, h, n):
    for _ in range(n):
        v -= h * q / 2
        q += h * v
        v -= h * q / 2
    return q, v


add("16.5", "Verlet oscillator", verlet, q=1, v=0, h=0.1, n=10)


def shoot(target, two):
    def end(a, v, t):
        return it.solve_ivp(
            lambda t, z: [z[1], z[0]], [0, t], [a, v], rtol=1e-10, atol=1e-12
        ).y[:, -1]

    if two:
        return opt.root(lambda v: end(0, v[0], 0.5) - end(target, v[1], -0.5), [1, 1]).x
    return opt.newton(lambda v: end(0, v, 1)[0] - target, 1.0)


add(
    "17.1",
    "Initial slope for u double prime = u",
    lambda target: shoot(target, False),
    target=1.0,
)
add(
    "17.2",
    "Matching slopes at half interval",
    lambda target: shoot(target, True),
    target=1.0,
)


def poisson(n):
    t = grid(0, 1, n + 1)[1:-1]
    return t, pi**2 * sin(pi * t) / n**2


def relax(n, sweeps):
    t, r = poisson(n)
    u = np.zeros(n + 1)
    for _ in range(sweeps):
        for j in (1, 2):
            i = np.arange(j, n, 2)
            u[i] = (r[i - 1] + u[i - 1] + u[i + 1]) / 2
    return u[1:-1]


add("17.3", "Relaxation for sine forcing", relax, n=16, sweeps=500)
add(
    "17.4",
    "Prolate spheroidal harmonic and derivative",
    lambda m, n, c, t: sp.pro_ang1(m, n, c, t),
    m=0,
    n=2,
    c=1,
    t=0.3,
)


def mesh(k):
    t = grid(0, 1, 5)
    r = it.solve_bvp(
        lambda t, u: np.vstack((u[1], k**2 * u[0])),
        lambda a, b: [a[0], b[0] - 1],
        t,
        np.zeros((2, 5)),
        tol=1e-5,
    )
    if not r.success:
        raise ArithmeticError(r.message)
    return r.x, r.y[0]


add("17.5", "Adaptive boundary mesh", mesh, k=10)
add(
    "17.6",
    "Internal Dirichlet node, piecewise linear solution",
    lambda n, t, u: np.interp(grid(0, 1, n + 1), [0, t, 1], [0, u, 0]),
    n=10,
    t=0.4,
    u=1,
)


def integral(n, kind):
    t = (np.arange(n) + 0.5) / n
    K = np.outer(t, t) / n
    if kind == 2:
        K = np.tril(K, -1) + np.diag(np.diag(K)) / 2
    if kind == 3:
        z = grid(0, 1, n + 1) - t[:, None]
        K = np.diff(2 * np.sign(z) * np.sqrt(abs(z)), axis=1)
    return la.solve(np.eye(n) + K, 1 + t)


for k, label in enumerate(
    ["Fredholm midpoint", "Volterra midpoint", "Weak singularity product integration"],
    1,
):
    add(f"18.{k}", label, lambda n, k=k: integral(n, k), n=10)
add(
    "18.4",
    "Gaussian prior posterior mean",
    lambda A, b, prior: la.solve(
        np.transpose(A) @ A + np.eye(len(prior)), np.transpose(A) @ b + prior
    ),
    A=A,
    b=b,
    prior=[1, 1],
)
add(
    "18.5",
    "Tikhonov solution",
    lambda A, b, r: la.solve(
        np.transpose(A) @ A + r * np.eye(len(A[0])), np.transpose(A) @ b
    ),
    A=A,
    b=b,
    r=0.1,
)


def backus(A, t, r):
    A = arr(A)
    x = grid(0, 1, A.shape[1])
    s = A.sum(axis=1)
    w = la.solve((A * (x - t) ** 2) @ A.T + r * np.eye(len(s)), s)
    return w / (s @ w)


add("18.6", "Backus-Gilbert weights", backus, A=A, t=0.3, r=0.01)


def entropy(A, b, r):
    res = opt.minimize(
        lambda u: la.norm(A @ u - b) ** 2 + r * np.sum(u * np.log(u)),
        np.ones(len(A[0])),
        bounds=[(1e-10, None)] * len(A[0]),
    )
    if not res.success:
        raise ArithmeticError(res.message)
    return res.x


add("18.7", "Entropy regularization for flattened pixels", entropy, A=A, b=b, r=0.1)


def step(a, r, n, k):
    u = arr(a, float)
    if not 0 <= r <= (1 if k == 1 else 0.5 / u.ndim):
        raise ValueError("Unstable step ratio")
    for _ in range(n):
        if k == 1:
            u += r * (np.roll(u, 1) - u)
        else:
            u += r * sum(
                np.roll(u, 1, i) + np.roll(u, -1, i) - 2 * u for i in range(u.ndim)
            )
    return u


for k, name in enumerate(["Periodic upwind", "Heat equation", "Heat equation 2D"], 1):
    add(
        f"19.{k}",
        name,
        lambda a, r, n, k=k: step(a, r, n, k),
        a=wave if k < 3 else A,
        r=0.2,
        n=5,
    )


def spectral(n):
    t, r = poisson(n)
    return fft.idst(fft.dst(r, type=1) / (4 * sin(pi * t / 2) ** 2), type=1)


def vcycle(r):
    n = len(r) - 1
    if n == 2:
        return r / 2
    u = np.zeros_like(r)
    for stage in range(2):
        for _ in range(3):
            u[1:-1] = (r[1:-1] + u[:-2] + u[2:] + u[1:-1]) / 3
        if stage == 0:
            e = r.copy()
            e[1:-1] += u[:-2] + u[2:] - 2 * u[1:-1]
            c = e[::2] * 2
            c[1:-1] += e[1:-1:2][:-1] + e[1:-1:2][1:]
            u += np.interp(np.arange(n + 1), np.arange(0, n + 1, 2), vcycle(c))
    return u


def multigrid(n, cycles):
    if n < 2 or n & (n - 1):
        raise ValueError("Use a power of two")
    u = np.zeros(n + 1)
    for _ in range(cycles):
        u += vcycle(np.r_[0, poisson(n)[1] + np.diff(u, 2), 0])
    return u[1:-1]


add("19.4", "Discrete sine Poisson solver", spectral, n=16)
add("19.5", "Red-black Poisson solver", relax, n=16, sweeps=500)
add("19.6", "Poisson V cycles", multigrid, n=16, cycles=12)


def huffman(text):
    q = [(v, {c: ""}) for c, v in Counter(text).items()]
    while len(q) > 1:
        q.sort(key=lambda t: t[0])
        m, a = q.pop(0)
        n, b = q.pop(0)
        q.append(
            (m + n, {k: str(i) + v for i, d in enumerate([a, b]) for k, v in d.items()})
        )
    codes = {c: v or "0" for c, v in q[0][1].items()}
    return codes, "".join(codes[c] for c in text)


def arithmetic(text):
    freq = Counter(text)
    lo = Fraction(0)
    hi = Fraction(1)
    for c in text:
        width = (hi - lo) / len(text)
        lo += width * sum(freq[j] for j in freq if j < c)
        hi = lo + width * freq[c]
    return str((hi + lo) / 2), dict(freq)


def high(t, digits):
    with decimal.localcontext() as ctx:
        ctx.prec = digits
        return str(decimal.Decimal(t).sqrt())


add(
    "20.1", "Floating point epsilon", lambda dtype: np.finfo(dtype).eps, dtype="float64"
)
add("20.2", "Gray encoding", lambda n: n ^ (n >> 1), n=12)
add(
    "20.3",
    "CRC32 and Adler32",
    lambda text: [zlib.crc32(text.encode()), zlib.adler32(text.encode())],
    text="sample",
)
add("20.4", "Huffman encoding", huffman, text="banana")
add("20.5", "Arithmetic encoding", arithmetic, text="banana")
add("20.6", "Decimal square root", high, t="2", digits=50)


from inputs import columns


def interpolate(table, t, kind):
    x, y = points(table)
    j = np.argsort(x)
    x = x[j]
    y = y[j]
    if np.any(np.diff(x) <= 0):
        raise ValueError("Interpolation requires distinct x values")
    return kind(x, y)(t)


for i, f in enumerate(
    [ip.BarycentricInterpolator, ip.FloaterHormannInterpolator, ip.CubicSpline], 1
):
    add(
        f"3.{i}t",
        registry[f"3.{i}"][0] + " from table",
        lambda table, t, f=f: interpolate(table, t, f),
        table=rows,
        t=1.5,
    )


def custom_quad(formula, a, b, n, rule):
    t = grid(a, b, n + 1)
    f = expression(formula)
    v = [f(x) for x in t]
    if rule == "simpson" and n % 2:
        raise ValueError("Use even n")
    return {"simpson": it.simpson, "trapezoid": it.trapezoid, "romberg": it.romb}[rule](
        v, dx=(b - a) / n
    )


add(
    "4.1f",
    "Integrate a formula",
    custom_quad,
    formula="exp(x)",
    a=0.0,
    b=1.0,
    n=16,
    rule="simpson",
)
add(
    "4.2t",
    "Trapezoids from ordered points",
    lambda table: (lambda x, y: it.trapezoid(y, x))(*points(table)),
    table=rows,
)
add(
    "5.7f",
    "Differentiate a formula",
    lambda formula, x, h: (expression(formula)(x + h) - expression(formula)(x - h))
    / (2 * h),
    formula="sin(x)",
    x=0.5,
    h=1e-5,
)
add(
    "9.3f",
    "Bracketed root of a formula",
    lambda formula, a, b: opt.brentq(expression(formula), a, b),
    formula="cos(x)-x",
    a=0.0,
    b=1.0,
)
add(
    "10.2f",
    "Bounded minimum of a formula",
    lambda formula, a, b: opt.minimize_scalar(
        expression(formula), bounds=(a, b), method="bounded"
    ).x,
    formula="(x-2)^2",
    a=-1.0,
    b=4.0,
)


def plot(mode, formula="", table="", a=-3.0, b=3.0, n=81):
    if not 2 <= n <= 501:
        raise ValueError("Choose 2 to 501 samples per axis")
    t = grid(a, b, n)
    surface = mode in ("surface", "cloud")
    if mode == "curve":
        f = expression(formula)
        v = [f(x) for x in t]
    elif mode == "surface":
        f = expression(formula, ("x", "y"))
        X, Y = np.meshgrid(t, t)
        Z = np.vectorize(f)(X, Y)
    elif mode == "cloud":
        X, Y, Z = columns(table, 3)
    else:
        X, Y = points(table)
    fig = plt.figure(figsize=(7, 4.6), layout="constrained")
    ax = fig.add_subplot(projection="3d" if surface else None)
    if mode == "curve":
        ax.plot(t, v, color="#096078", lw=2)
    elif mode == "surface":
        ax.plot_surface(X, Y, Z, cmap="viridis", rcount=n, ccount=n)
    elif mode == "cloud":
        ax.scatter(X, Y, Z, c=Z, cmap="viridis")
    else:
        if mode == "spline":
            q = grid(X.min(), X.max(), 300)
            ax.plot(q, interpolate(table, q, ip.CubicSpline), color="#07667c")
        ax.scatter(X, Y, color="#c44b23", zorder=4)
    ax.set(xlabel="x", ylabel="y", title=formula or mode.capitalize())
    if surface:
        ax.set_zlabel("z")
    else:
        ax.grid(alpha=0.2)
    return fig


for k, m in enumerate(["curve", "surface", "scatter", "spline", "cloud"], 1):
    add(
        "21." + str(k),
        m.capitalize(),
        lambda m=m, **kw: plot(m, **kw),
        **(
            dict(formula="sin(x)" if k == 1 else "sin(x)*cos(y)", a=-3.0, b=3.0, n=81)
            if k < 3
            else dict(table=rows if k < 5 else "0 0 1;1 2 3;2 1 2;3 2 5")
        ),
    )
chapters.append("Graphs")


from display import present
from variants import items

for key, (label, fn, options) in items.items():
    add(key, label, fn, **options)


def native(v):
    if isinstance(v, np.ndarray):
        return native(v.tolist())
    if isinstance(v, np.generic):
        return native(v.item())
    if isinstance(v, complex):
        return dict(real=v.real, imag=v.imag)
    if isinstance(v, dict):
        return {str(k): native(w) for k, w in v.items()}
    if isinstance(v, (tuple, list)):
        return [native(w) for w in v]
    return v


def run(key, params):
    name, f, d = registry[key]
    if params.keys() - d.keys():
        raise ValueError("Unknown field")
    data = {**d, **params}
    result = f(**data)
    if isinstance(result, plt.Figure):
        return result
    if result is None:
        raise ArithmeticError("No feasible solution")
    return json.dumps(
        dict(version="1.1.0", id=key, method=name, inputs=data, result=native(result)),
        indent=2,
        ensure_ascii=False,
        allow_nan=False,
    )


def main():
    p = argparse.ArgumentParser()
    p.add_argument("key", nargs="?")
    p.add_argument("--params", default="{}")
    p.add_argument("--input", type=Path)
    p.add_argument("--out", type=Path)
    p.add_argument("--list", action="store_true")
    p.add_argument("--check", action="store_true")
    p.add_argument("--gui", action="store_true")
    p.add_argument(
        "--format",
        choices=["standard", "fixed", "scientific", "engineering"],
        default="standard",
    )
    p.add_argument("--places", type=int, choices=range(16), default=4)
    a = p.parse_args()
    if a.gui:
        from desktop import launch

        return launch(registry, chapters, run)
    if a.check or a.list:
        failures = []
        for k, (name, _, d) in registry.items():
            if a.list:
                print(k, name, json.dumps(d))
            if a.check:
                try:
                    v = run(k, {})
                    if isinstance(v, plt.Figure):
                        v.canvas.draw()
                        plt.close(v)
                except Exception as e:
                    failures.append((k, str(e)))
        if a.check:
            print(len(registry) - len(failures), "passed of", len(registry), failures)
            sys.exit(int(bool(failures)))
        return
    if a.key:
        v = run(
            a.key,
            json.loads(
                a.input.read_text(encoding="utf-8-sig") if a.input else a.params
            ),
        )
        if isinstance(v, str):
            if a.out:
                a.out.write_text(v, encoding="utf8")
            else:
                print(v if a.format == "standard" else present(v, a.format, a.places))
        elif a.out:
            v.savefig(a.out, dpi=200)
        else:
            plt.show()
        return
    while True:
        for i, c in enumerate(chapters, 1):
            print(i, c)
        c = input("Chapter (q quits): ").strip()
        if c == "q":
            return
        for k, (name, _, d) in registry.items():
            if k.split(".")[0] == c:
                print(k, name)
        k = input("Full method ID (Enter returns): ").strip()
        if k not in registry:
            continue
        try:
            data = {}
            for field, default in registry[k][2].items():
                s = input(f"{field} [{json.dumps(default)}]: ")
                if field == "table" and s:
                    print("Paste more lines, then press Enter on an empty line.")
                    s = "\n".join([s, *iter(input, "")])
                if s:
                    data[field] = s if isinstance(default, str) else json.loads(s)
            v = run(k, data)
            if isinstance(v, str):
                print(v if a.format == "standard" else present(v, a.format, a.places))
            else:
                plt.show()
        except Exception as e:
            print("Check inputs:", e)


if __name__ == "__main__":
    main()
