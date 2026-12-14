# Numerical methods reference

[User guide](README.md) · Version 1.0.0

Use the full ID after python pnm.py or select it from the desktop menu. Each JSON object is a working input file for --input. Defaults illustrate the expected shape. A suffix distinguishes variants. Graph entries return a figure. Complex numbers in output use real and imag fields.


## 1. Arithmetic

ID | Calculation | Example inputs
---|---|---
1.1 | Cumulative sums | `{"a": [1.0, 3.0, 4.0, 7.0, 9.0]}`
1.2 | Ordinary and compensated sums | `{"a": [1e+16, 1, -1e+16]}`

## 2. Linear systems

ID | Calculation | Example inputs
---|---|---
2.1 | Gauss-Jordan | `{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}`
2.2 | Gaussian elimination | `{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}`
2.3 | LU solve | `{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}`
2.4 | Banded solve | `{"A": [[0, 1], [4, 3], [1, 0]], "b": [1.0, 2.0]}`
2.5 | Mixed precision refinement | `{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}`
2.6 | SVD least squares | `{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}`
2.7 | Sparse solve | `{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}`
2.8 | Toeplitz solve | `{"A": [4, 1], "b": [1.0, 2.0]}`
2.9 | Cholesky solve | `{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}`
2.10 | QR solve | `{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}`
2.8v | Vandermonde solve | `{"x": [0.0, 1.0, 2.0, 3.0, 4.0], "b": [1.0, 3.0, 4.0, 7.0, 9.0]}`
2.11 | Strassen product | `{"a": [[4.0, 1.0], [1.0, 3.0]], "b": [[4.0, 1.0], [1.0, 3.0]]}`

## 3. Interpolation

ID | Calculation | Example inputs
---|---|---
3.1 | Barycentric polynomial | `{"x": [0.0, 1.0, 2.0, 3.0, 4.0], "y": [1.0, 3.0, 4.0, 7.0, 9.0], "t": 1.5}`
3.2 | Floater-Hormann rational | `{"x": [0.0, 1.0, 2.0, 3.0, 4.0], "y": [1.0, 3.0, 4.0, 7.0, 9.0], "t": 1.5}`
3.3 | Cubic spline | `{"x": [0.0, 1.0, 2.0, 3.0, 4.0], "y": [1.0, 3.0, 4.0, 7.0, 9.0], "t": 1.5}`
3.4 | Ordered insertion index | `{"a": [0.0, 1.0, 2.0, 3.0, 4.0], "v": 2.4}`
3.5 | Polynomial coefficients, descending | `{"x": [0.0, 1.0, 2.0, 3.0, 4.0], "y": [1.0, 3.0, 4.0, 7.0, 9.0]}`
3.6 | Bilinear interpolation | `{"z": [[4.0, 1.0], [1.0, 3.0]], "t": [0.3, 0.7]}`
3.1t | Barycentric polynomial from table | `{"table": "0 1; 1 3; 2 4; 3 7; 4 9", "t": 1.5}`
3.2t | Floater-Hormann rational from table | `{"table": "0 1; 1 3; 2 4; 3 7; 4 9", "t": 1.5}`
3.3t | Cubic spline from table | `{"table": "0 1; 1 3; 2 4; 3 7; 4 9", "t": 1.5}`

## 4. Quadrature

ID | Calculation | Example inputs
---|---|---
4.1 | Simpson integral of exp(x) on [0,1] | `{"n": 16}`
4.2 | trapezoid integral of exp(x) on [0,1] | `{"n": 16}`
4.3 | Romberg integral of exp(x) on [0,1] | `{"n": 16}`
4.4 | Improper exponential tail | `{"rate": 2}`
4.5 | Gauss-Legendre exponential | `{"n": 5}`
4.6 | Unit square integral of (x+y)^p | `{"p": 2}`
4.1f | Integrate a formula | `{"formula": "exp(x)", "a": 0.0, "b": 1.0, "n": 16, "rule": "simpson"}`
4.2t | Trapezoids from ordered points | `{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}`

## 5. Evaluation

ID | Calculation | Example inputs
---|---|---
5.1 | Exponential series | `{"x": 0.5, "n": 12}`
5.2 | Finite continued fraction | `{"a": [1, 2, 2, 2]}`
5.3 | Rational polynomial | `{"a": [1.0, 2.0], "b": [2, 1], "x": 2.0}`
5.4 | Complex square root | `{"re": -1, "im": 2}`
5.5 | Clenshaw evaluation | `{"c": [1.0, 3.0, 4.0, 7.0, 9.0], "t": 0.3}`
5.6 | Polynomial roots | `{"p": [1, -3, 2]}`
5.7 | Central derivative of exp | `{"x": 1.0, "h": 1e-05}`
5.8 | Chebyshev coefficients for exp | `{"n": 8}`
5.9 | Derivative and primitive for exp | `{"n": 8}`
5.10 | Power coefficients for exp | `{"n": 8}`
5.11 | Economized polynomial for exp | `{"n": 8}`
5.12 | Pade approximation of exp | `{"m": 3, "t": 0.5}`
5.13 | Rational Chebyshev collocation of exp | `{"n": 3, "t": 0.5}`
5.14 | Complex exponential by path integration | `{"z": [0, 1]}`
5.7f | Differentiate a formula | `{"formula": "sin(x)", "x": 0.5, "h": 1e-05}`

## 6. Special functions

ID | Calculation | Example inputs
---|---|---
6.1 | Gamma, beta, factorial and binomial | `{"t": 3}`
6.2 | Incomplete gamma, erf, chi-square and Poisson CDF | `{"t": 3}`
6.3 | Exponential integral | `{"t": 3}`
6.4 | Incomplete beta and t, F, binomial CDF | `{"t": 3}`
6.5 | Bessel J and Y | `{"t": 3}`
6.6 | Modified Bessel I and K | `{"t": 3}`
6.7 | Fractional J, Airy and spherical Bessel | `{"t": 3}`
6.8 | Spherical harmonic Y21 | `{"t": 3}`
6.9 | Fresnel, Si and Ci | `{"t": 3}`
6.10 | Dawson integral | `{"t": 3}`
6.11 | Elliptic and Jacobi functions | `{"t": 3}`
6.12 | Hypergeometric function | `{"t": 3}`

## 7. Sampling

ID | Calculation | Example inputs
---|---|---
7.1 | Uniform | `{"n": 8, "seed": 42}`
7.2 | Exponential and Gaussian | `{"n": 8, "seed": 42}`
7.3 | Gamma, Poisson and binomial | `{"n": 8, "seed": 42}`
7.4 | Random bits | `{"n": 8, "seed": 42}`
7.5 | Hash counter uniforms | `{"n": 8, "seed": 42}`
7.6 | Monte Carlo integral of exp | `{"n": 256, "seed": 42}`
7.7 | Scrambled Sobol points | `{"n": 8, "seed": 42}`
7.8 | Recursive stratified integral of exp | `{"n": 256, "seed": 42}`

## 8. Sorting

ID | Calculation | Example inputs
---|---|---
8.1 | Insertion and Shell | `{"a": [4, 1, 2, 7, 3, 6]}`
8.2 | Quicksort | `{"a": [4, 1, 2, 7, 3, 6]}`
8.3 | Heapsort | `{"a": [4, 1, 2, 7, 3, 6]}`
8.4 | Index and rank | `{"a": [4, 1, 2, 7, 3, 6]}`
8.5 | Mth largest | `{"a": [1.0, 3.0, 4.0, 7.0, 9.0], "m": 2}`
8.6 | Equivalence classes | `{"edges": [[1, 2], [3, 4], [2, 5]]}`

## 9. Roots

ID | Calculation | Example inputs
---|---|---
9.1 | bisect for cos(x) - x | `{"a": 0.0, "b": 1.0}`
9.2 | secant for cos(x) - x | `{"a": 0.0, "b": 1.0}`
9.2f | false position for cos(x) - x | `{"a": 0.0, "b": 1.0}`
9.2r | ridder for cos(x) - x | `{"a": 0.0, "b": 1.0}`
9.3 | brentq for cos(x) - x | `{"a": 0.0, "b": 1.0}`
9.4 | newton for cos(x) - x | `{"a": 0.0, "b": 1.0}`
9.5 | Polynomial zeros | `{"p": [1, 0, 0, -1]}`
9.6 | Newton on circle and diagonal | `{"v": [0.3, 0.9]}`
9.7 | Damped Newton on circle and diagonal | `{"v": [0.3, 0.9]}`
9.3f | Bracketed root of a formula | `{"formula": "cos(x)-x", "a": 0.0, "b": 1.0}`

## 10. Optimization

ID | Calculation | Example inputs
---|---|---
10.1 | golden quadratic | `{"v": 2}`
10.2 | brent quadratic | `{"v": 2}`
10.3 | BFGS quadratic | `{"v": 2}`
10.4 | Nelder-Mead Rosenbrock | `{"v": [-1.2, 1.0]}`
10.5 | Powell Rosenbrock | `{"v": [-1.2, 1.0]}`
10.6 | CG Rosenbrock | `{"v": [-1.2, 1.0]}`
10.7 | BFGS Rosenbrock | `{"v": [-1.2, 1.0]}`
10.8 | Dual simplex linear program | `{"c": [-1, -2], "A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0]}`
10.9 | Dual annealing Rosenbrock | `{"seed": 42}`
10.2f | Bounded minimum of a formula | `{"formula": "(x-2)^2", "a": -1.0, "b": 4.0}`

## 11. Eigenproblems

ID | Calculation | Example inputs
---|---|---
11.1 | Jacobi rotations | `{"A": [[4.0, 1.0], [1.0, 3.0]]}`
11.2 | Symmetric Householder reduction | `{"a": [[3, 1, 2], [1, 2, 1], [2, 1, 4]]}`
11.3 | Tridiagonal eigenpairs | `{"d": [2, 2, 2], "e": [-1, -1]}`
11.4 | Hermitian eigenpairs | `{"a": [[4.0, 1.0], [1.0, 3.0]]}`
11.5 | Hessenberg reduction | `{"a": [[4.0, 1.0], [1.0, 3.0]]}`
11.6 | Real Schur decomposition | `{"a": [[4.0, 1.0], [1.0, 3.0]]}`
11.7 | Inverse iteration | `{"A": [[4.0, 1.0], [1.0, 3.0]], "shift": 2, "n": 16}`

## 12. Transforms

ID | Calculation | Example inputs
---|---|---
12.1 | Direct DFT | `{"a": [1.0, 3.0, 4.0, 7.0, 9.0]}`
12.2 | FFT | `{"a": [1.0, 3.0, 4.0, 7.0, 9.0]}`
12.3 | Real, sine and cosine transforms | `{"a": [1.0, 3.0, 4.0, 7.0, 9.0]}`
12.4 | Multidimensional FFT | `{"a": [[4.0, 1.0], [1.0, 3.0]]}`
12.5 | Real multidimensional FFT | `{"a": [[4.0, 1.0], [1.0, 3.0]]}`
12.6 | Row-wise then column-wise FFT | `{"a": [[4.0, 1.0], [1.0, 3.0]]}`

## 13. Signals

ID | Calculation | Example inputs
---|---|---
13.1 | FFT convolution and regularized recovery | `{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "h": [0.7, 0.3], "r": 0.01}`
13.2 | FFT correlation | `{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "b": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1]}`
13.3 | Spectral Wiener shrinkage | `{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "noise": 0.1}`
13.4 | Periodogram | `{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "fs": 8}`
13.5 | FIR filter | `{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "h": [0.5, 0.5]}`
13.6 | Linear prediction coefficients and variance | `{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "p": 3}`
13.7 | All-pole spectrum | `{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "p": 3}`
13.8 | Lomb-Scargle power | `{"t": [0, 0.6, 2, 3, 4], "y": [1.0, 3.0, 4.0, 7.0, 9.0], "w": [0.1, 1, 2]}`
13.9 | Fourier integral by rectangular sampling | `{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "dt": 0.1}`
13.10 | Haar wavelet transform | `{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1]}`
13.11 | Bandlimited resampling | `{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "n": 32}`

## 14. Statistics

ID | Calculation | Example inputs
---|---|---
14.1 | Mean, sample variance, skewness and excess kurtosis | `{"a": [1.0, 3.0, 4.0, 7.0, 9.0]}`
14.2 | Welch and Levene tests | `{"a": [1.0, 3.0, 4.0, 7.0, 9.0], "b": [1, 4, 2, 6, 5]}`
14.3 | Two-sample KS test | `{"a": [1.0, 3.0, 4.0, 7.0, 9.0], "b": [1, 4, 2, 6, 5]}`
14.4 | Contingency chi-square | `{"a": [1.0, 3.0, 4.0, 7.0, 9.0], "b": [1, 4, 2, 6, 5]}`
14.5 | Pearson correlation | `{"a": [1.0, 3.0, 4.0, 7.0, 9.0], "b": [1, 4, 2, 6, 5]}`
14.6 | Spearman and Kendall correlations | `{"a": [1.0, 3.0, 4.0, 7.0, 9.0], "b": [1, 4, 2, 6, 5]}`
14.7 | Maximum empirical quadrant difference | `{"a": [[4.0, 1.0], [1.0, 3.0]], "b": [[1, 2], [2, 3]]}`
14.8 | Savitzky-Golay smoothing | `{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "w": 5, "p": 2}`

## 15. Regression

ID | Calculation | Example inputs
---|---|---
15.1 | Gaussian MLE slope and intercept | `{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}`
15.2 | Slope, intercept, r, p and slope SE | `{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}`
15.3 | Orthogonal line fit | `{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}`
15.4 | Quadratic least squares | `{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}`
15.6 | Slope interval at 95 percent | `{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}`
15.7 | Theil-Sen regression | `{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}`
15.5 | Custom model fit | `{"table": "0 1; 1 3; 2 4; 3 7; 4 9", "model": "a*exp(b*x)", "start": [1, 0.5]}`

## 16. Initial values

ID | Calculation | Example inputs
---|---|---
16.1 | RK4 endpoint | `{"formula": "-y", "y0": 1.0, "T": 1.0, "n": 10}`
16.2 | RK45 endpoint | `{"formula": "-y", "y0": 1.0, "T": 1.0, "n": 10}`
16.3 | midpoint endpoint | `{"formula": "-y", "y0": 1.0, "T": 1.0, "n": 10}`
16.4 | Richardson midpoint endpoint | `{"formula": "-y", "y0": 1.0, "T": 1.0, "n": 10}`
16.6 | Radau endpoint | `{"formula": "-y", "y0": 1.0, "T": 1.0, "n": 10}`
16.7 | BDF endpoint | `{"formula": "-y", "y0": 1.0, "T": 1.0, "n": 10}`
16.5 | Verlet oscillator | `{"q": 1, "v": 0, "h": 0.1, "n": 10}`

## 17. Boundary values

ID | Calculation | Example inputs
---|---|---
17.1 | Initial slope for u double prime = u | `{"target": 1.0}`
17.2 | Matching slopes at half interval | `{"target": 1.0}`
17.3 | Relaxation for sine forcing | `{"n": 16, "sweeps": 500}`
17.4 | Prolate spheroidal harmonic and derivative | `{"m": 0, "n": 2, "c": 1, "t": 0.3}`
17.5 | Adaptive boundary mesh | `{"k": 10}`
17.6 | Internal Dirichlet node, piecewise linear solution | `{"n": 10, "t": 0.4, "u": 1}`

## 18. Integral and inverse problems

ID | Calculation | Example inputs
---|---|---
18.1 | Fredholm midpoint | `{"n": 10}`
18.2 | Volterra midpoint | `{"n": 10}`
18.3 | Weak singularity product integration | `{"n": 10}`
18.4 | Gaussian prior posterior mean | `{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0], "prior": [1, 1]}`
18.5 | Tikhonov solution | `{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0], "r": 0.1}`
18.6 | Backus-Gilbert weights | `{"A": [[4.0, 1.0], [1.0, 3.0]], "t": 0.3, "r": 0.01}`
18.7 | Entropy regularization for flattened pixels | `{"A": [[4.0, 1.0], [1.0, 3.0]], "b": [1.0, 2.0], "r": 0.1}`

## 19. PDEs

ID | Calculation | Example inputs
---|---|---
19.1 | Periodic upwind | `{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "r": 0.2, "n": 5}`
19.2 | Heat equation | `{"a": [0, 1, 2, 1, 0, -1, -2, -1, 0, 1, 2, 1, 0, -1, -2, -1], "r": 0.2, "n": 5}`
19.3 | Heat equation 2D | `{"a": [[4.0, 1.0], [1.0, 3.0]], "r": 0.2, "n": 5}`
19.4 | Discrete sine Poisson solver | `{"n": 16}`
19.5 | Red-black Poisson solver | `{"n": 16, "sweeps": 500}`
19.6 | Poisson V cycles | `{"n": 16, "cycles": 12}`

## 20. Coding and precision

ID | Calculation | Example inputs
---|---|---
20.1 | Floating point epsilon | `{"dtype": "float64"}`
20.2 | Gray encoding | `{"n": 12}`
20.3 | CRC32 and Adler32 | `{"text": "sample"}`
20.4 | Huffman encoding | `{"text": "banana"}`
20.5 | Arithmetic encoding | `{"text": "banana"}`
20.6 | Decimal square root | `{"t": "2", "digits": 50}`

## 21. Graphs

ID | Calculation | Example inputs
---|---|---
21.1 | Curve | `{"formula": "sin(x)", "a": -3.0, "b": 3.0, "n": 81}`
21.2 | Surface | `{"formula": "sin(x)*cos(y)", "a": -3.0, "b": 3.0, "n": 81}`
21.3 | Scatter | `{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}`
21.4 | Spline | `{"table": "0 1; 1 3; 2 4; 3 7; 4 9"}`
21.5 | Cloud | `{"table": "0 0 1;1 2 3;2 1 2;3 2 5"}`
