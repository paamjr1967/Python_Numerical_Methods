# Numerical methods reference · 1.1.0

[Open calculator](https://paamjr1967.github.io/Python_Numerical_Methods/) · [User guide](README.md) · [Phone guide](Mobile.md)

The first 20 groups cover 152 numbered non-introductory sections. A suffix identifies an additional workflow. A single entry can implement multiple variants. Every JSON example is an input file for the terminal. Select a listed option on a phone or type its exact spelling on the desktop. Numeric vectors use one column in the browser.

## Finding related variants

The same routine may cover more than one section. The following cross-references complement the numbered entries.

- 2.8a also returns the Newton coefficients for 3.5.
- 4.2a includes iterative Romberg for 4.3.
- 5.8c and 5.9c cover differentiation, integration and conversion for 5.9–5.10.
- 6.6v includes the variable-order Bessel functions for 6.5–6.7.
- 7.8v also handles plain integration for 7.6.
- 9.1s handles scalar variants in 9.1–9.4. Use 9.7g for 9.6 and 9.7.
- 10.3d covers 10.1–10.3 and 10.6g covers 10.4–10.7.
- 12.2r and 12.5t provide inverse transforms. 13.6b includes the Burg all-pole estimate for 13.7.
- 15.2w covers weighted maximum likelihood in 15.1.
- 16.7a also integrates systems by RK4. 17.3r offers both shooting variants.
- 18.1n covers the Volterra and singular variants in 18.2 and 18.3.

## 1. Arithmetic

### 1.1 · Cumulative sums

~~~json
{"a": [1.0, 3.0, 4.0, 7.0, 9.0]}
~~~

### 1.1c · Scientific calculator

Type or tap a formula. Use * to multiply. Angles in radians.

~~~json
{"formula": "sqrt(3^2+4^2)", "x": 0.0, "y": 0.0, "z": 0.0}
~~~

### 1.2 · Ordinary and compensated sums

~~~json
{"a": [1e+16, 1, -1e+16]}
~~~

### 1.2a · Perturbation and conditioning

Relative perturbation, relative solution change and 2-norm condition number.

~~~json
{"matrix": [[4.0, 1.0, 0.0], [1.0, 4.0, 1.0], [0.0, 1.0, 4.0]], "rhs": [1.0, 2.0, 3.0], "delta": [0, 0, 1e-06]}
~~~


## 2. Linear systems

### 2.1 · Gauss-Jordan

~~~json
{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}
~~~

### 2.1a · Pivoted Gauss-Jordan inverse and solution

~~~json
{"matrix": [[4.0, 1.0, 0.0], [1.0, 4.0, 1.0], [0.0, 1.0, 4.0]], "rhs": [1.0, 2.0, 3.0]}
~~~

### 2.2 · Gaussian elimination

~~~json
{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}
~~~

### 2.3 · LU solve

Enter a square matrix A and a right-hand vector b of matching length.

~~~json
{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}
~~~

### 2.3a · Pivoted Crout LU, multiple solves, determinant and inverse

P A = L U. U has unit diagonal.

~~~json
{"matrix": [[4.0, 1.0, 0.0], [1.0, 4.0, 1.0], [0.0, 1.0, 4.0]], "rhs": [[1, 2], [2, 4], [3, 6]]}
~~~

### 2.4 · Banded solve

Three rows store the padded upper, main and lower diagonals.

~~~json
{"A": [[0, 1], [4, 3], [1, 0]], "b": [1.0, 2.0]}
~~~

### 2.4a · Thomas tridiagonal elimination

~~~json
{"lower": [1, 1], "diagonal": [4, 4, 4], "upper": [1, 1], "rhs": [1.0, 2.0, 3.0]}
~~~

### 2.4b · General banded system

Store A[i,j] in ab[u+i-j,j].

~~~json
{"ab": [[0, 1, 1], [4, 4, 4], [1, 1, 0]], "l": 1, "u": 1, "rhs": [1.0, 2.0, 3.0]}
~~~

### 2.5 · Mixed precision refinement

~~~json
{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}
~~~

### 2.5a · Iterative mixed precision correction

~~~json
{"matrix": [[4.0, 1.0, 0.0], [1.0, 4.0, 1.0], [0.0, 1.0, 4.0]], "rhs": [1.0, 2.0, 3.0], "steps": 4}
~~~

### 2.6 · SVD least squares

~~~json
{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}
~~~

### 2.6a · Golub-Reinsch SVD and pseudoinverse

~~~json
{"matrix": [[4.0, 1.0, 0.0], [1.0, 4.0, 1.0], [0.0, 1.0, 4.0]]}
~~~

### 2.7 · Sparse solve

~~~json
{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}
~~~

### 2.7a · Sparse PCG, GMRES, BiCGSTAB and SOR

Select pcg, gmres, bicgstab or sor. PCG assumes positive definiteness.

Options for method include pcg, gmres, bicgstab, sor.

~~~json
{"matrix": [[4.0, 1.0, 0.0], [1.0, 4.0, 1.0], [0.0, 1.0, 4.0]], "rhs": [1.0, 2.0, 3.0], "method": "pcg", "omega": 1.1, "tol": 1e-10}
~~~

### 2.8 · Toeplitz solve

~~~json
{"A": [4, 1], "b": [1.0, 2.0]}
~~~

### 2.8a · Quadratic-cost Vandermonde via divided differences

Returns Newton and ascending power coefficients.

~~~json
{"table": "0 1;1 2;2 5;3 10"}
~~~

### 2.8d · Levinson-Durbin recursion

~~~json
{"c": [1, 0.6, 0.3, 0.1]}
~~~

### 2.8v · Vandermonde solve

~~~json
{"x": [0.0, 1.0, 2.0, 3.0, 4.0], "b": [1.0, 3.0, 4.0, 7.0, 9.0]}
~~~

### 2.9 · Cholesky solve

~~~json
{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}
~~~

### 2.9a · Cholesky factors

~~~json
{"matrix": [[4.0, 1.0, 0.0], [1.0, 4.0, 1.0], [0.0, 1.0, 4.0]]}
~~~

### 2.10 · QR solve

~~~json
{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}
~~~

### 2.10a · Householder, Givens and modified Gram-Schmidt QR

Use householder, givens or mgs for full column rank matrices.

Options for method include givens, householder, mgs.

~~~json
{"matrix": [[4.0, 1.0, 0.0], [1.0, 4.0, 1.0], [0.0, 1.0, 4.0]], "method": "givens", "rhs": [1.0, 2.0, 3.0]}
~~~

### 2.11 · Strassen product

~~~json
{"a": [[4.0, 1.0], [1.0, 3.0]], "b": [[4.0, 1.0], [1.0, 3.0]]}
~~~

### 2.11a · Recursive block inversion by Schur complements

~~~json
{"matrix": [[4.0, 1.0, 0.0], [1.0, 4.0, 1.0], [0.0, 1.0, 4.0]]}
~~~


## 3. Interpolation

### 3.1 · Barycentric polynomial

~~~json
{"x": [0.0, 1.0, 2.0, 3.0, 4.0], "y": [1.0, 3.0, 4.0, 7.0, 9.0], "t": 1.5}
~~~

### 3.1n · Neville, Newton and Lagrange interpolation

~~~json
{"table": "0 1;1 2;2 5;3 10", "t": 1.5}
~~~

### 3.1t · Barycentric polynomial from table

~~~json
{"table": "0 1; 1 3; 2 4; 3 7; 4 9", "t": 1.5}
~~~

### 3.2 · Floater-Hormann rational

~~~json
{"x": [0.0, 1.0, 2.0, 3.0, 4.0], "y": [1.0, 3.0, 4.0, 7.0, 9.0], "t": 1.5}
~~~

### 3.2b · Bulirsch-Stoer rational interpolation

~~~json
{"table": "0 1;1 0.5;2 0.34;3 0.26", "t": 1.5}
~~~

### 3.2t · Floater-Hormann rational from table

~~~json
{"table": "0 1; 1 3; 2 4; 3 7; 4 9", "t": 1.5}
~~~

### 3.3 · Cubic spline

~~~json
{"x": [0.0, 1.0, 2.0, 3.0, 4.0], "y": [1.0, 3.0, 4.0, 7.0, 9.0], "t": 1.5}
~~~

### 3.3c · Natural and clamped cubic splines

~~~json
{"table": "0 1;1 2;2 5;3 10", "t": 1.5, "slopes": [0, 6]}
~~~

### 3.3t · Cubic spline from table

Enter distinct x values and the target t. The spline uses not-a-knot endpoints.

~~~json
{"table": "0 1; 1 3; 2 4; 3 7; 4 9", "t": 1.5}
~~~

### 3.4 · Ordered insertion index

~~~json
{"a": [0.0, 1.0, 2.0, 3.0, 4.0], "v": 2.4}
~~~

### 3.4h · Locate and exponential hunt

Return lower interval index, including -1 below the table.

~~~json
{"x": [1, 2, 4, 8, 16], "t": 6, "start": 1}
~~~

### 3.5 · Polynomial coefficients, descending

~~~json
{"x": [0.0, 1.0, 2.0, 3.0, 4.0], "y": [1.0, 3.0, 4.0, 7.0, 9.0]}
~~~

### 3.6 · Bilinear interpolation

~~~json
{"z": [[4.0, 1.0], [1.0, 3.0]], "t": [0.3, 0.7]}
~~~

### 3.6c · Tensor grid linear and cubic interpolation

Choose linear or cubic. Cubic needs four samples per dimension.

Options for method include linear, cubic.

~~~json
{"axes": [[0, 1, 2, 3], [0, 1, 2, 3]], "z": [[0, 1, 2, 3], [1, 2, 3, 4], [4, 5, 6, 7], [9, 10, 11, 12]], "target": [1.5, 1.5], "method": "cubic"}
~~~

### 3.6s · Scattered multidimensional interpolation

~~~json
{"coords": [[0, 0], [0, 1], [1, 0], [1, 1]], "values": [1, 2, 3, 5], "target": [0.4, 0.4]}
~~~


## 4. Quadrature

### 4.1 · Simpson integral of exp(x) on [0,1]

~~~json
{"n": 16}
~~~

### 4.1f · Integrate a formula

Enter f(x), the limits and the interval count. Simpson requires an even n. Romberg requires a power of two.

Options for rule include simpson, trapezoid, romberg.

~~~json
{"formula": "exp(x)", "a": 0.0, "b": 1.0, "n": 16, "rule": "simpson"}
~~~

### 4.1n · Open and closed composite Newton-Cotes

Use 1 to 10 interior nodes or 2 to 10 closed nodes.

~~~json
{"formula": "exp(x)", "a": 0.0, "b": 1.0, "nodes": 3, "panels": 4, "opened": false}
~~~

### 4.2 · trapezoid integral of exp(x) on [0,1]

~~~json
{"n": 16}
~~~

### 4.2a · Refined trapezoid, Simpson and Romberg

Use trapezoid, simpson or romberg. Stop on successive change.

Options for rule include simpson, trapezoid, romberg.

~~~json
{"formula": "exp(x)", "a": 0.0, "b": 1.0, "rule": "simpson", "tol": 1e-08}
~~~

### 4.2t · Trapezoids from ordered points

~~~json
{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}
~~~

### 4.3 · Romberg integral of exp(x) on [0,1]

~~~json
{"n": 16}
~~~

### 4.4 · Improper exponential tail

~~~json
{"rate": 2}
~~~

### 4.4m · Open midpoint with infinite or singular substitution

infinite maps to [a,infinity). left and right handle endpoint singularities on [a,b].

Options for mode include infinite, left, right.

~~~json
{"formula": "exp(-x)", "a": 0.0, "b": 1.0, "mode": "infinite", "n": 1024}
~~~

### 4.5 · Gauss-Legendre exponential

~~~json
{"n": 5}
~~~

### 4.5g · Gaussian rules and orthogonal nodes

legendre, laguerre, hermite and chebyshev use their classical weight and domain.

Options for family include legendre, laguerre, hermite, chebyshev.

~~~json
{"formula": "x^2", "family": "legendre", "n": 5}
~~~

### 4.6 · Unit square integral of (x+y)^p

~~~json
{"p": 2}
~~~

### 4.6t · Iterated integration with variable bounds

Use x in y limits and x,y in z limits.

~~~json
{"formula": "x+y+z", "limits": [0, 1], "y_bounds": ["0", "x"], "z_bounds": ["0", "x+y"]}
~~~


## 5. Evaluation

### 5.1 · Exponential series

~~~json
{"x": 0.5, "n": 12}
~~~

### 5.1e · Euler acceleration and least-term truncation

Enter unsigned alternating magnitudes. Stop the raw asymptotic sum at its least term.

~~~json
{"terms": [1, 0.5, 0.3333333333333333, 0.25, 0.2, 0.16666666666666666], "tol": 1e-12}
~~~

### 5.2 · Finite continued fraction

~~~json
{"a": [1, 2, 2, 2]}
~~~

### 5.2l · Modified Lentz continued fraction

b[0] + a[0]/(b[1]+...).

~~~json
{"a": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], "b": [1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2], "tol": 1e-12}
~~~

### 5.3 · Rational polynomial

~~~json
{"a": [1.0, 2.0], "b": [2, 1], "x": 2.0}
~~~

### 5.3h · Horner rational evaluation

Coefficients descend in degree.

~~~json
{"numerator": [1, 0, 1], "denominator": [1, 2], "x": 2.0}
~~~

### 5.4 · Complex square root

~~~json
{"re": -1, "im": 2}
~~~

### 5.4d · Scaled complex quotient and modulus

~~~json
{"a": [2, 1], "b": [3, 4]}
~~~

### 5.5 · Clenshaw evaluation

~~~json
{"c": [1.0, 3.0, 4.0, 7.0, 9.0], "t": 0.3}
~~~

### 5.5r · Legendre recurrence and reverse Clenshaw sum

~~~json
{"c": [1, 2, 3, 4], "x": 0.4}
~~~

### 5.6 · Polynomial roots

~~~json
{"p": [1, -3, 2]}
~~~

### 5.6s · Cancellation-resistant quadratic and scaled cubic

Descending coefficients. The cubic uses a balanced companion matrix and root polishing.

~~~json
{"c": [1.0, -100000000.0, 1.0]}
~~~

### 5.7 · Central derivative of exp

~~~json
{"x": 1.0, "h": 1e-05}
~~~

### 5.7d · Forward, backward, centred and extrapolated differences

~~~json
{"formula": "exp(x)", "x": 1.0, "h": 0.0}
~~~

### 5.7f · Differentiate a formula

~~~json
{"formula": "sin(x)", "x": 0.5, "h": 1e-05}
~~~

### 5.8 · Chebyshev coefficients for exp

~~~json
{"n": 8}
~~~

### 5.8c · Chebyshev approximation and calculus on an interval

~~~json
{"formula": "exp(x)", "a": -1.0, "b": 1.0, "degree": 7}
~~~

### 5.9 · Derivative and primitive for exp

~~~json
{"n": 8}
~~~

### 5.9c · Differentiate, integrate and convert a Chebyshev series

~~~json
{"c": [1.0, 2.0, 3.0], "limits": [-1, 1]}
~~~

### 5.10 · Power coefficients for exp

~~~json
{"n": 8}
~~~

### 5.11 · Economized polynomial for exp

~~~json
{"n": 8}
~~~

### 5.11e · Economization with uniform error bound

Ascending powers on [-1,1].

~~~json
{"c": [1, 1, 0.5, 0.16, 0.04, 0.008], "degree": 3}
~~~

### 5.12 · Pade approximation of exp

~~~json
{"m": 3, "t": 0.5}
~~~

### 5.12p · Pade from Taylor coefficients

~~~json
{"c": [1, 1, 0.5, 0.16666666666666666, 0.041666666666666664], "m": 2}
~~~

### 5.13 · Rational Chebyshev collocation of exp

~~~json
{"n": 3, "t": 0.5}
~~~

### 5.13r · Rational Remez exchange

Numerical minimax exchange on a dense grid. Q has constant term one.

~~~json
{"formula": "exp(x)", "a": -1.0, "b": 1.0, "m": 2, "n": 1, "tol": 1e-09}
~~~

### 5.14 · Complex exponential by path integration

~~~json
{"z": [0, 1]}
~~~

### 5.14p · Complex ODE along a polygonal path

For z=x+iy and solution u+iv supply real and imaginary parts of the derivative.

~~~json
{"vertices": [[0, 0], [0.3, 0.5], [0, 1]], "initial": [1, 0], "real": "u", "imag": "v"}
~~~


## 6. Special functions

### 6.1 · Gamma, beta, factorial and binomial

~~~json
{"t": 3}
~~~

### 6.1l · Lanczos log gamma

~~~json
{"x": 4.5}
~~~

### 6.2 · Incomplete gamma, erf, chi-square and Poisson CDF

~~~json
{"t": 3}
~~~

### 6.2p · Gamma tails, error functions and probabilities

~~~json
{"a": 2.0, "x": 1.0, "n": 5}
~~~

### 6.3 · Exponential integral

~~~json
{"t": 3}
~~~

### 6.3n · Exponential integrals of variable order

~~~json
{"n": 3, "x": 1.0}
~~~

### 6.4 · Incomplete beta and t, F, binomial CDF

~~~json
{"t": 3}
~~~

### 6.4p · Beta and distribution parameters

~~~json
{"a": 3, "b": 5, "x": 0.4, "k": 1}
~~~

### 6.5 · Bessel J and Y

~~~json
{"t": 3}
~~~

### 6.5m · Miller backward Bessel recurrence

~~~json
{"n": 4, "x": 2.0}
~~~

### 6.6 · Modified Bessel I and K

~~~json
{"t": 3}
~~~

### 6.6v · Cylindrical, modified and spherical Bessel functions

~~~json
{"order": 2.5, "n": 2, "x": 1.0}
~~~

### 6.7 · Fractional J, Airy and spherical Bessel

~~~json
{"t": 3}
~~~

### 6.7a · Airy functions via fractional Bessel functions

~~~json
{"x": 1.0}
~~~

### 6.8 · Spherical harmonic Y21

~~~json
{"t": 3}
~~~

### 6.8l · Associated Legendre and spherical harmonics

~~~json
{"l": 3, "m": 1, "theta": 0.7, "phi": 0.2}
~~~

### 6.9 · Fresnel, Si and Ci

~~~json
{"t": 3}
~~~

### 6.10 · Dawson integral

~~~json
{"t": 3}
~~~

### 6.11 · Elliptic and Jacobi functions

~~~json
{"t": 3}
~~~

### 6.11c · Carlson symmetric and Legendre elliptic forms

~~~json
{"x": 1.0, "y": 2.0, "z": 3.0, "p": 4.0, "phi": 0.5, "m": 0.3}
~~~

### 6.12 · Hypergeometric function

~~~json
{"t": 3}
~~~

### 6.12h · Gauss hypergeometric function

~~~json
{"a": 1.0, "b": 2.0, "c": 3.0, "z": 0.6}
~~~


## 7. Sampling

### 7.1 · Uniform

~~~json
{"n": 8, "seed": 42}
~~~

### 7.1g · LCG, subtractive and combined L Ecuyer generators

~~~json
{"seed": 37, "second": 59, "n": 10}
~~~

### 7.2 · Exponential and Gaussian

~~~json
{"n": 8, "seed": 42}
~~~

### 7.2b · Inverse exponential and Box-Muller pairs

~~~json
{"seed": 42, "n": 5}
~~~

### 7.3 · Gamma, Poisson and binomial

~~~json
{"n": 8, "seed": 42}
~~~

### 7.3r · Rejection samplers for gamma, Poisson and binomial

Gamma shape at least one. Poisson uses a geometric envelope, binomial a discrete uniform envelope.

~~~json
{"alpha": 2.0, "rate": 4.0, "trials": 12, "prob": 0.4, "n": 6, "seed": 37}
~~~

### 7.4 · Random bits

~~~json
{"n": 8, "seed": 42}
~~~

### 7.4l · LFSR and von Neumann bit extraction

~~~json
{"state": 19, "mask": 184, "n": 64}
~~~

### 7.5 · Hash counter uniforms

~~~json
{"n": 8, "seed": 42}
~~~

### 7.5c · Block cipher counter sequence

AES or legacy DES for reproducible numerical simulations only.

Options for cipher include AES, DES.

~~~json
{"seed": 42, "counter": 0, "n": 8, "cipher": "AES"}
~~~

### 7.6 · Monte Carlo integral of exp

~~~json
{"n": 256, "seed": 42}
~~~

### 7.7 · Scrambled Sobol points

~~~json
{"n": 8, "seed": 42}
~~~

### 7.7h · Sobol and Halton sequences

~~~json
{"dim": 2, "power": 3, "seed": 3}
~~~

### 7.8 · Recursive stratified integral of exp

~~~json
{"n": 256, "seed": 42}
~~~

### 7.8v · VEGAS, MISER and plain Monte Carlo

Choose vegas, miser or plain. Use x, y, z in up to three dimensions. VEGAS uses samples per round.

Options for method include vegas, miser, plain.

~~~json
{"formula": "exp(x+y)", "bounds": [[0, 1], [0, 1]], "method": "vegas", "samples": 2048, "rounds": 4, "seed": 42}
~~~


## 8. Sorting

### 8.1 · Insertion and Shell

~~~json
{"a": [4, 1, 2, 7, 3, 6]}
~~~

### 8.2 · Quicksort

~~~json
{"a": [4, 1, 2, 7, 3, 6]}
~~~

### 8.3 · Heapsort

~~~json
{"a": [4, 1, 2, 7, 3, 6]}
~~~

### 8.4 · Index and rank

~~~json
{"a": [4, 1, 2, 7, 3, 6]}
~~~

### 8.5 · Mth largest

~~~json
{"a": [1.0, 3.0, 4.0, 7.0, 9.0], "m": 2}
~~~

### 8.5q · Quickselect by ascending or descending rank

~~~json
{"values": [4, 1, 8, 3, 5, 2], "k": 2, "largest": true}
~~~

### 8.6 · Equivalence classes

~~~json
{"edges": [[1, 2], [3, 4], [2, 5]]}
~~~

### 8.6u · Union-find with path compression

~~~json
{"n": 6, "edges": [[0, 1], [2, 3], [1, 2]]}
~~~


## 9. Roots

### 9.1 · bisect for cos(x) - x

~~~json
{"a": 0.0, "b": 1.0}
~~~

### 9.1s · Bracket scan and scalar root methods

scan, safe, newton, bisect, secant, ridder, false, brentq. Only Newton methods need the derivative.

Options for method include safe, scan, newton, bisect, secant, ridder, false, brentq.

~~~json
{"formula": "cos(x)-x", "a": 0.0, "b": 1.0, "method": "safe", "derivative": "-sin(x)-1", "tol": 1e-11}
~~~

### 9.2 · secant for cos(x) - x

~~~json
{"a": 0.0, "b": 1.0}
~~~

### 9.2f · false position for cos(x) - x

~~~json
{"a": 0.0, "b": 1.0}
~~~

### 9.2r · ridder for cos(x) - x

~~~json
{"a": 0.0, "b": 1.0}
~~~

### 9.3 · brentq for cos(x) - x

~~~json
{"a": 0.0, "b": 1.0}
~~~

### 9.3f · Bracketed root of a formula

Choose a continuous function with opposite signs at a and b.

~~~json
{"formula": "cos(x)-x", "a": 0.0, "b": 1.0}
~~~

### 9.4 · newton for cos(x) - x

~~~json
{"a": 0.0, "b": 1.0}
~~~

### 9.5 · Polynomial zeros

~~~json
{"p": [1, 0, 0, -1]}
~~~

### 9.5l · Laguerre and Bairstow deflation

Descending coefficients. Choose laguerre or bairstow.

Options for method include laguerre, bairstow.

~~~json
{"c": [1.0, 0.0, 0.0, -1.0], "method": "laguerre", "start": [0.1, 0.2]}
~~~

### 9.6 · Newton on circle and diagonal

~~~json
{"v": [0.3, 0.9]}
~~~

### 9.7 · Damped Newton on circle and diagonal

~~~json
{"v": [0.3, 0.9]}
~~~

### 9.7g · Newton, backtracking, Broyden and trust region

Use x,y,z for up to three equations. Methods newton, line, broyden or trust.

Options for method include line, newton, broyden, trust.

~~~json
{"formulas": ["x*x+y*y-1", "x-y"], "start": [0.4, 0.8], "method": "line", "tol": 1e-09}
~~~


## 10. Optimization

### 10.1 · golden quadratic

~~~json
{"v": 2}
~~~

### 10.2 · brent quadratic

~~~json
{"v": 2}
~~~

### 10.2f · Bounded minimum of a formula

~~~json
{"formula": "(x-2)^2", "a": -1.0, "b": 4.0}
~~~

### 10.3 · BFGS quadratic

~~~json
{"v": 2}
~~~

### 10.3d · Golden, parabolic, Brent and derivative Brent search

Supply a bracketing triple. Select dbrent, parabolic, golden or brent.

Options for method include dbrent, golden, parabolic, brent.

~~~json
{"formula": "(x-2)^2+1", "derivative": "2*(x-2)", "bounds": [0.0, 1.0, 4.0], "method": "dbrent", "maximize": false}
~~~

### 10.4 · Nelder-Mead Rosenbrock

~~~json
{"v": [-1.2, 1.0]}
~~~

### 10.5 · Powell Rosenbrock

~~~json
{"v": [-1.2, 1.0]}
~~~

### 10.6 · CG Rosenbrock

~~~json
{"v": [-1.2, 1.0]}
~~~

### 10.6g · Fletcher-Reeves, Polak-Ribiere, DFP and BFGS

FR, PR, DFP, BFGS, Nelder-Mead and Powell. Variables x,y,z.

Options for method include DFP, BFGS, FR, PR, Nelder-Mead, Powell.

~~~json
{"formula": "(x-1)^2+2*(y+2)^2", "start": [3.0, 1.0], "method": "DFP", "maximize": false}
~~~

### 10.7 · BFGS Rosenbrock

~~~json
{"v": [-1.2, 1.0]}
~~~

### 10.8 · Dual simplex linear program

~~~json
{"c": [-1, -2], "A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}
~~~

### 10.8s · Primal simplex tableau with slack basis

Maximise c dot x under A x <= rhs, x >= 0, rhs >= 0.

~~~json
{"c": [3.0, 2.0], "matrix": [[1, 1], [1, 0], [0, 1]], "rhs": [4, 2, 3]}
~~~

### 10.9 · Dual annealing Rosenbrock

~~~json
{"seed": 42}
~~~

### 10.9a · Geometric annealing on vectors or tours

Tour minimises closed path length. Continuous mode minimises the squared norm of the first point.

~~~json
{"points": [[0, 0], [1, 1], [0, 1], [1, 0]], "seed": 42, "temperature": 1.0, "cooling": 0.92, "tour": true}
~~~


## 11. Eigenproblems

### 11.1 · Jacobi rotations

~~~json
{"A": [[4.0, 1.0], [1.0, 3.0]]}
~~~

### 11.1v · Jacobi eigenpairs by plane rotations

~~~json
{"matrix": [[4.0, 1.0, 0.0], [1.0, 4.0, 1.0], [0.0, 1.0, 4.0]], "tol": 1e-12}
~~~

### 11.2 · Symmetric Householder reduction

~~~json
{"a": [[3, 1, 2], [1, 2, 1], [2, 1, 4]]}
~~~

### 11.2g · Symmetric Givens tridiagonalization

~~~json
{"matrix": [[3, 1, 2], [1, 2, 1], [2, 1, 4]]}
~~~

### 11.3 · Tridiagonal eigenpairs

~~~json
{"d": [2, 2, 2], "e": [-1, -1]}
~~~

### 11.3q · Implicit shifted QL or QR

Implicit symmetric tridiagonal iteration. Reverse the axes for QR.

Options for direction include QL, QR.

~~~json
{"d": [2.0, 2.0, 2.0], "e": [-1.0, -1.0], "direction": "QL"}
~~~

### 11.4 · Hermitian eigenpairs

~~~json
{"a": [[4.0, 1.0], [1.0, 3.0]]}
~~~

### 11.4r · Hermitian real symmetric embedding

~~~json
{"real": [[2, 1], [1, 3]], "imag": [[0, 1], [-1, 0]]}
~~~

### 11.5 · Hessenberg reduction

~~~json
{"a": [[4.0, 1.0], [1.0, 3.0]]}
~~~

### 11.6 · Real Schur decomposition

~~~json
{"a": [[4.0, 1.0], [1.0, 3.0]]}
~~~

### 11.6f · Francis real double-shift iteration

Implicit bulge chase with one- and two-row deflation.

~~~json
{"matrix": [[3, 1, 2], [1, 2, 1], [0, 1, 4]]}
~~~

### 11.7 · Inverse iteration

~~~json
{"A": [[4.0, 1.0], [1.0, 3.0]], "shift": 2, "n": 16}
~~~

### 11.7t · Shifted inverse iteration with residual tolerance

~~~json
{"matrix": [[4.0, 1.0, 0.0], [1.0, 4.0, 1.0], [0.0, 1.0, 4.0]], "shift": 2.5, "tol": 1e-10}
~~~


## 12. Transforms

### 12.1 · Direct DFT

~~~json
{"a": [1.0, 3.0, 4.0, 7.0, 9.0]}
~~~

### 12.2 · FFT

~~~json
{"a": [1.0, 3.0, 4.0, 7.0, 9.0]}
~~~

### 12.2r · Radix-2 Cooley-Tukey, direct DFT and inverse

Options for method include fft, dft.

~~~json
{"real": [1, 2, 3, 4, 5, 6, 7, 8], "imag": [], "inverse": false, "method": "fft"}
~~~

### 12.3 · Real, sine and cosine transforms

~~~json
{"a": [1.0, 3.0, 4.0, 7.0, 9.0]}
~~~

### 12.4 · Multidimensional FFT

~~~json
{"a": [[4.0, 1.0], [1.0, 3.0]]}
~~~

### 12.5 · Real multidimensional FFT

~~~json
{"a": [[4.0, 1.0], [1.0, 3.0]]}
~~~

### 12.5t · Real or complex tensor transform and inverse

Real input array of any dimension. Returns spectrum and round-trip reconstruction.

~~~json
{"data": [[[1, 2], [3, 4]], [[4, 3], [2, 1]]], "real": true}
~~~

### 12.6 · Row-wise then column-wise FFT

~~~json
{"a": [[4.0, 1.0], [1.0, 3.0]]}
~~~

### 12.6d · Four-step FFT with temporary file storage

Disk-backed intermediate on desktop, virtual filesystem in the browser. Supply a row count dividing length.

~~~json
{"data": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "rows": 4}
~~~


## 13. Signals

### 13.1 · FFT convolution and regularized recovery

~~~json
{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "h": [0.7, 0.3], "r": 0.01}
~~~

### 13.1d · Linear convolution and FFT deconvolution of observations

Returns linear convolution and separately estimates the source of circularly blurred input data.

~~~json
{"data": [1, 2, 1, 0], "kernel": [0.75, 0.25], "regularization": 1e-08}
~~~

### 13.2 · FFT correlation

~~~json
{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "b": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1]}
~~~

### 13.3 · Spectral Wiener shrinkage

~~~json
{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "noise": 0.1}
~~~

### 13.3w · FFT Wiener deconvolution and autocorrelation

~~~json
{"data": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "response": [0.8, 0.2], "noise": 0.2, "power": 1.0}
~~~

### 13.4 · Periodogram

~~~json
{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "fs": 8}
~~~

### 13.4w · Welch and Bartlett spectra

Options for window include hann, hamming, boxcar, blackman.

~~~json
{"data": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "fs": 8.0, "segment": 16, "window": "hann"}
~~~

### 13.5 · FIR filter

~~~json
{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "h": [0.5, 0.5]}
~~~

### 13.5i · Recursive IIR and FIR filtering

~~~json
{"data": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "b": [0.2], "a": [1, -0.8]}
~~~

### 13.6 · Linear prediction coefficients and variance

~~~json
{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "p": 3}
~~~

### 13.6b · Burg LPC, prediction and maximum entropy spectrum

~~~json
{"data": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "order": 3}
~~~

### 13.7 · All-pole spectrum

~~~json
{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "p": 3}
~~~

### 13.8 · Lomb-Scargle power

~~~json
{"t": [0, 0.6, 2, 3, 4], "y": [1.0, 3.0, 4.0, 7.0, 9.0], "w": [0.1, 1, 2]}
~~~

### 13.9 · Fourier integral by rectangular sampling

~~~json
{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "dt": 0.1}
~~~

### 13.9f · Filon Fourier integral and FFT endpoint correction

Integrates a quadratic on each pair of subintervals against exp(-i omega x).

~~~json
{"formula": "exp(-x)", "a": 0.0, "b": 1.0, "omega": 3.0, "panels": 16}
~~~

### 13.10 · Haar wavelet transform

~~~json
{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1]}
~~~

### 13.10m · Mallat wavelet pyramid and reconstruction

Options for wavelet include db2, haar, db3, sym2.

~~~json
{"data": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "wavelet": "db2", "level": 2}
~~~

### 13.11 · Bandlimited resampling

~~~json
{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "n": 32}
~~~

### 13.11s · Finite Shannon sinc reconstruction

~~~json
{"data": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "dt": 1.0, "t": [0.5, 1.0, 1.5]}
~~~


## 14. Statistics

### 14.1 · Mean, sample variance, skewness and excess kurtosis

~~~json
{"a": [1.0, 3.0, 4.0, 7.0, 9.0]}
~~~

### 14.1m · Two-pass central moments

~~~json
{"data": [1, 2, 3, 4, 6]}
~~~

### 14.2 · Welch and Levene tests

~~~json
{"a": [1.0, 3.0, 4.0, 7.0, 9.0], "b": [1, 4, 2, 6, 5]}
~~~

### 14.2f · Student, paired t and variance ratio F tests

~~~json
{"a": [1, 2, 3, 5], "b": [2, 4, 5, 6]}
~~~

### 14.3 · Two-sample KS test

~~~json
{"a": [1.0, 3.0, 4.0, 7.0, 9.0], "b": [1, 4, 2, 6, 5]}
~~~

### 14.4 · Contingency chi-square

~~~json
{"a": [1.0, 3.0, 4.0, 7.0, 9.0], "b": [1, 4, 2, 6, 5]}
~~~

### 14.4g · Likelihood ratio G, chi-square and mutual information

~~~json
{"counts": [[12, 4], [5, 9]]}
~~~

### 14.5 · Pearson correlation

~~~json
{"a": [1.0, 3.0, 4.0, 7.0, 9.0], "b": [1, 4, 2, 6, 5]}
~~~

### 14.6 · Spearman and Kendall correlations

~~~json
{"a": [1.0, 3.0, 4.0, 7.0, 9.0], "b": [1, 4, 2, 6, 5]}
~~~

### 14.7 · Maximum empirical quadrant difference

~~~json
{"a": [[4.0, 1.0], [1.0, 3.0]], "b": [[1, 2], [2, 3]]}
~~~

### 14.7p · Peacock and Fasano-Franceschini permutation test

ff averages maxima across sample origins. peacock uses the full coordinate grid. Ties enter the lower half-plane.

Options for method include ff, peacock.

~~~json
{"a": [[0, 0], [1, 2], [2, 1], [3, 2]], "b": [[0, 1], [1, 3], [2, 2], [3, 4]], "method": "ff", "permutations": 99, "seed": 37}
~~~

### 14.8 · Savitzky-Golay smoothing

~~~json
{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "w": 5, "p": 2}
~~~

### 14.8d · Savitzky-Golay differentiation

~~~json
{"data": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "window": 5, "degree": 2, "order": 1, "dt": 1.0}
~~~


## 15. Regression

### 15.1 · Gaussian MLE slope and intercept

~~~json
{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}
~~~

### 15.2 · Slope, intercept, r, p and slope SE

~~~json
{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}
~~~

### 15.2w · Weighted line fit, chi-square and covariance

~~~json
{"table": "0 1;1 2.7;2 5.1;3 6.9;4 9.2;5 10.8", "sigma": [0.2, 0.2, 0.2, 0.2, 0.2, 0.2]}
~~~

### 15.3 · Orthogonal line fit

~~~json
{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}
~~~

### 15.3e · Errors in both coordinates

~~~json
{"table": "0 1;1 2.7;2 5.1;3 6.9;4 9.2;5 10.8", "sx": [0.1, 0.1, 0.1, 0.1, 0.1, 0.1], "sy": [0.2, 0.2, 0.2, 0.2, 0.2, 0.2]}
~~~

### 15.4 · Quadratic least squares

~~~json
{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}
~~~

### 15.4g · General linear fit by SVD or normal equations

Options for method include svd, normal.

~~~json
{"design": [[1, 0], [1, 1], [1, 2], [1, 3]], "observations": [1, 3, 4, 7], "method": "svd"}
~~~

### 15.5 · Custom model fit

Use x and parameters a through f in order. Provide one initial value per parameter.

~~~json
{"table": "0 1; 1 3; 2 4; 3 7; 4 9", "model": "a*exp(b*x)", "start": [1, 0.5]}
~~~

### 15.5l · Levenberg-Marquardt nonlinear fit

~~~json
{"table": "0 1;1 2.7;2 5.1;3 6.9;4 9.2;5 10.8", "model": "a*exp(b*x)", "start": [1.0, 0.5]}
~~~

### 15.6 · Slope interval at 95 percent

~~~json
{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}
~~~

### 15.6b · Bootstrap, Monte Carlo and delta chi-square region

Known equal standard deviation. Outputs 95% slope limits and joint intercept-slope contour.

~~~json
{"table": "0 1;1 2.7;2 5.1;3 6.9;4 9.2;5 10.8", "sigma": 0.2, "n": 500, "seed": 42}
~~~

### 15.7 · Theil-Sen regression

~~~json
{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}
~~~

### 15.7r · Least absolute deviations and Huber M-estimation

Options for loss include L1, huber.

~~~json
{"table": "0 1;1 2.7;2 5.1;3 6.9;4 9.2;5 10.8", "loss": "L1", "scale": 1.0}
~~~


## 16. Initial values

### 16.1 · RK4 endpoint

Enter the right side of dy/dt using t and y.

~~~json
{"formula": "-y", "y0": 1.0, "T": 1.0, "n": 10}
~~~

### 16.2 · RK45 endpoint

~~~json
{"formula": "-y", "y0": 1.0, "T": 1.0, "n": 10}
~~~

### 16.2c · Adaptive Cash-Karp 5(4)

Use t and states y,u,v. Local absolute and relative tolerances share one scale.

~~~json
{"formulas": ["-y"], "initial": [1.0], "T": 1.0, "tol": 1e-08}
~~~

### 16.3 · midpoint endpoint

~~~json
{"formula": "-y", "y0": 1.0, "T": 1.0, "n": 10}
~~~

### 16.4 · Richardson midpoint endpoint

~~~json
{"formula": "-y", "y0": 1.0, "T": 1.0, "n": 10}
~~~

### 16.4b · Bulirsch-Stoer midpoint extrapolation

Use polynomial or rational extrapolation at squared substep zero.

Options for mode include polynomial, rational.

~~~json
{"formula": "-y", "y0": 1.0, "T": 1.0, "steps": 4, "levels": 4, "mode": "polynomial"}
~~~

### 16.5 · Verlet oscillator

~~~json
{"q": 1, "v": 0, "h": 0.1, "n": 10}
~~~

### 16.5v · Stormer-Verlet with user acceleration

~~~json
{"formula": "-x", "x": 1.0, "v": 0.0, "h": 0.01, "steps": 100}
~~~

### 16.6 · Radau endpoint

~~~json
{"formula": "-y", "y0": 1.0, "T": 1.0, "n": 10}
~~~

### 16.6r · Rosenbrock-Euler for stiff systems

Linearly implicit first-order Rosenbrock. Variables t,y,u,v.

~~~json
{"formulas": ["-100*y+u", "-u"], "initial": [1.0, 1.0], "T": 1.0, "steps": 100}
~~~

### 16.7 · BDF endpoint

~~~json
{"formula": "-y", "y0": 1.0, "T": 1.0, "n": 10}
~~~

### 16.7a · Adams-Bashforth-Moulton PECE and RK4

Use abm or rk4 with t,y,u,v. RK4 seeds three steps.

Options for method include abm, rk4.

~~~json
{"formulas": ["-y"], "initial": [1.0], "T": 1.0, "steps": 32, "method": "abm"}
~~~


## 17. Boundary values

### 17.1 · Initial slope for u double prime = u

~~~json
{"target": 1.0}
~~~

### 17.2 · Matching slopes at half interval

~~~json
{"target": 1.0}
~~~

### 17.3 · Relaxation for sine forcing

~~~json
{"n": 16, "sweeps": 500}
~~~

### 17.3r · Block Newton relaxation and shooting

Solve y double prime = f(t,y,v) on [0,1]. Choose relax, shoot or match.

Options for method include relax, shoot, match.

~~~json
{"formula": "y", "endpoints": [0.0, 1.0], "n": 24, "method": "relax", "match": 0.5}
~~~

### 17.4 · Prolate spheroidal harmonic and derivative

~~~json
{"m": 0, "n": 2, "c": 1, "t": 0.3}
~~~

### 17.4e · Spheroidal eigenvalue and unknown BVP parameter

prolate or oblate returns the characteristic value. string solves a unit vibrating string with unknown frequency.

Options for mode include prolate, oblate, string.

~~~json
{"m": 0, "n": 2, "c": 1.0, "mode": "prolate"}
~~~

### 17.5 · Adaptive boundary mesh

~~~json
{"k": 10}
~~~

### 17.5m · Gradient equidistribution of mesh points

~~~json
{"table": "0 1;1 2.7;2 5.1;3 6.9;4 9.2;5 10.8", "n": 16}
~~~

### 17.6 · Internal Dirichlet node, piecewise linear solution

~~~json
{"n": 10, "t": 0.4, "u": 1}
~~~

### 17.6i · Internal boundary on a forced interval

Solve minus u double prime = f on each side of a prescribed interior value.

~~~json
{"formula": "sin(pi*x)", "ends": [0.0, 0.0], "node": 0.5, "value": 1.0, "n": 16}
~~~

### 17.6s · Regular singular radial equation by series start

Unit central value, y double prime + 2 y prime / x + k squared y = 0.

~~~json
{"epsilon": 1e-05, "end": 1.0, "k": 1.0}
~~~


## 18. Integral and inverse problems

### 18.1 · Fredholm midpoint

~~~json
{"n": 10}
~~~

### 18.1n · Nystrom, Volterra and singularity subtraction

u = f + factor integral K u. fredholm uses Gaussian nodes, volterra uses trapezoids, singular divides by sqrt(abs(x-y)).

Options for method include fredholm, volterra, singular.

~~~json
{"kernel": "x*y", "formula": "1+x", "factor": 0.2, "n": 12, "method": "fredholm", "bounds": [0.0, 1.0]}
~~~

### 18.2 · Volterra midpoint

~~~json
{"n": 10}
~~~

### 18.3 · Weak singularity product integration

~~~json
{"n": 10}
~~~

### 18.4 · Gaussian prior posterior mean

~~~json
{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0], "prior": [1, 1]}
~~~

### 18.4c · Gaussian MAP with covariance matrices

~~~json
{"matrix": [[4.0, 1.0, 0.0], [1.0, 4.0, 1.0], [0.0, 1.0, 4.0]], "data": [1.0, 2.0, 3.0], "prior": [0, 0, 0], "noise": [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]], "covariance": [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]]}
~~~

### 18.5 · Tikhonov solution

~~~json
{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0], "r": 0.1}
~~~

### 18.5t · General Tikhonov and truncated SVD

~~~json
{"matrix": [[4.0, 1.0, 0.0], [1.0, 4.0, 1.0], [0.0, 1.0, 4.0]], "data": [1.0, 2.0, 3.0], "penalty": [[1, -1, 0], [0, 1, -1]], "weight": 0.1, "rank": 2}
~~~

### 18.6 · Backus-Gilbert weights

~~~json
{"A": [[4.0, 1.0], [1.0, 3.0]], "t": 0.3, "r": 0.01}
~~~

### 18.6c · Backus-Gilbert with correlated noise

~~~json
{"matrix": [[4.0, 1.0, 0.0], [1.0, 4.0, 1.0], [0.0, 1.0, 4.0]], "noise": [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]], "target": 0.5, "weight": 0.1}
~~~

### 18.7 · Entropy regularization for flattened pixels

~~~json
{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0], "r": 0.1}
~~~

### 18.7m · Maximum entropy image deconvolution

Positive intensities and odd PSF dimensions. The prior may be a scalar or an image.

~~~json
{"data": [[0.1, 0.2, 0.1], [0.2, 0.6, 0.2], [0.1, 0.2, 0.1]], "psf": [[0, 0.1, 0], [0.1, 0.6, 0.1], [0, 0.1, 0]], "prior": 0.1, "sigma": 0.05, "alpha": 0.3}
~~~


## 19. PDEs

### 19.1 · Periodic upwind

~~~json
{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "r": 0.2, "n": 5}
~~~

### 19.1f · Periodic Lax-Wendroff, upwind and TVD flux correction

Use tvd (minmod limiter), upwind or lax. Absolute Courant number at most one.

Options for method include tvd, upwind, lax.

~~~json
{"u": [0.0, 0.0, 1.0, 1.0, 0.0, 0.0], "courant": 0.5, "steps": 3, "method": "tvd"}
~~~

### 19.2 · Heat equation

~~~json
{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "r": 0.2, "n": 5}
~~~

### 19.2c · Explicit, implicit and Crank-Nicolson diffusion

Fixed endpoints. ratio = diffusivity times dt divided by dx squared. Use explicit, implicit or cn.

Options for method include cn, implicit, explicit.

~~~json
{"u": [0.0, 1.0, 2.0, 1.0, 0.0], "ratio": 0.3, "steps": 3, "method": "cn"}
~~~

### 19.3 · Heat equation 2D

~~~json
{"a": [[4.0, 1.0], [1.0, 3.0]], "r": 0.2, "n": 5}
~~~

### 19.3a · Alternating directions and operator splitting

Zero boundaries. Enter interior only. Select adi or split.

Options for method include adi, split.

~~~json
{"interior": [[1.0, 2.0, 1.0], [2.0, 4.0, 2.0], [1.0, 2.0, 1.0]], "rx": 0.1, "ry": 0.1, "steps": 4, "method": "adi"}
~~~

### 19.4 · Discrete sine Poisson solver

~~~json
{"n": 16}
~~~

### 19.4f · Fourier analysis and cyclic reduction

Solve minus Laplacian on a rectangular interior with homogeneous Dirichlet data.

~~~json
{"rhs": [[1.0, 2.0, 1.0], [2.0, 4.0, 2.0], [1.0, 2.0, 1.0]], "dx": 0.25, "dy": 0.25}
~~~

### 19.5 · Red-black Poisson solver

~~~json
{"n": 16, "sweeps": 500}
~~~

### 19.5s · Jacobi, Gauss-Seidel and red-black SOR

Interior data, zero boundary, minus Laplacian. Methods jacobi, gs, sor.

Options for method include sor, gs, jacobi.

~~~json
{"rhs": [[1.0, 2.0, 1.0], [2.0, 4.0, 2.0], [1.0, 2.0, 1.0]], "h": 0.25, "omega": 1.25, "method": "sor", "tol": 1e-10}
~~~

### 19.6 · Poisson V cycles

~~~json
{"n": 16, "cycles": 12}
~~~

### 19.6f · Full multigrid and two-dimensional V cycles

Unit square, zero boundary, power-of-two mesh. fmg or v.

Options for mode include fmg, v.

~~~json
{"n": 16, "cycles": 4, "formula": "2*pi^2*sin(pi*x)*sin(pi*y)", "mode": "fmg"}
~~~


## 20. Coding and precision

### 20.1 · Floating point epsilon

Options for dtype include float64, float32, float16.

~~~json
{"dtype": "float64"}
~~~

### 20.1m · Machine arithmetic diagnostics

~~~json
{}
~~~

### 20.2 · Gray encoding

~~~json
{"n": 12}
~~~

### 20.2d · Gray decoding and sequence

~~~json
{"code": 10, "bits": 4}
~~~

### 20.3 · CRC32 and Adler32

~~~json
{"text": "sample"}
~~~

### 20.3c · CRC-16 CCITT-FALSE, CRC-32 and checksum

~~~json
{"text": "123456789"}
~~~

### 20.4 · Huffman encoding

~~~json
{"text": "banana"}
~~~

### 20.4d · Huffman prefix decoding

~~~json
{"bits": "10011", "codes": {"a": "0", "b": "10", "c": "11"}}
~~~

### 20.5 · Arithmetic encoding

~~~json
{"text": "banana"}
~~~

### 20.5d · Exact arithmetic decoding

~~~json
{"value": "1/2", "frequencies": {"a": 3, "b": 1, "n": 2}}
~~~

### 20.6 · Decimal square root

~~~json
{"t": "2", "digits": 50}
~~~

### 20.6f · Arbitrary precision arithmetic and FFT digit product

Signed decimal integer strings. Save large outputs as text to preserve all digits.

~~~json
{"left": "12345678901234567890", "right": "9876543210", "digits": 60}
~~~


## 21. Graphs

### 21.1 · Curve

Enter f(x). Set the interval and number of samples.

~~~json
{"formula": "sin(x)", "a": -3.0, "b": 3.0, "n": 81}
~~~

### 21.2 · Surface

Enter f(x,y). Both axes use the same interval. Start with 41 to 81 samples per axis.

~~~json
{"formula": "sin(x)*cos(y)", "a": -3.0, "b": 3.0, "n": 81}
~~~

### 21.3 · Scatter

~~~json
{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}
~~~

### 21.4 · Spline

Use at least two points with distinct x coordinates.

~~~json
{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}
~~~

### 21.5 · Cloud

Supply three numeric columns for the point cloud.

~~~json
{"table": "0 0 1;1 2 3;2 1 2;3 2 5"}
~~~

