const catalog = {
 "chapters": [
  "Arithmetic",
  "Linear systems",
  "Interpolation",
  "Quadrature",
  "Evaluation",
  "Special functions",
  "Sampling",
  "Sorting",
  "Roots",
  "Optimization",
  "Eigenproblems",
  "Transforms",
  "Signals",
  "Statistics",
  "Regression",
  "Initial values",
  "Boundary values",
  "Integral and inverse problems",
  "PDEs",
  "Coding and precision",
  "Graphs"
 ],
 "methods": {
  "1.1": {
   "name": "Cumulative sums",
   "defaults": {
    "a": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ]
   },
   "help": "",
   "options": {}
  },
  "1.1c": {
   "name": "Scientific calculator",
   "defaults": {
    "formula": "sqrt(3^2+4^2)",
    "x": 0.0,
    "y": 0.0,
    "z": 0.0
   },
   "help": "Type or tap a formula. Use * to multiply. Angles in radians.",
   "options": {}
  },
  "1.2": {
   "name": "Ordinary and compensated sums",
   "defaults": {
    "a": [
     1e+16,
     1,
     -1e+16
    ]
   },
   "help": "",
   "options": {}
  },
  "1.2a": {
   "name": "Perturbation and conditioning",
   "defaults": {
    "matrix": [
     [
      4.0,
      1.0,
      0.0
     ],
     [
      1.0,
      4.0,
      1.0
     ],
     [
      0.0,
      1.0,
      4.0
     ]
    ],
    "rhs": [
     1.0,
     2.0,
     3.0
    ],
    "delta": [
     0,
     0,
     1e-06
    ]
   },
   "help": "Relative perturbation, relative solution change and 2-norm condition number.",
   "options": {}
  },
  "2.1": {
   "name": "Gauss-Jordan",
   "defaults": {
    "A": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "b": [
     1.0,
     2.0
    ]
   },
   "help": "",
   "options": {}
  },
  "2.1a": {
   "name": "Pivoted Gauss-Jordan inverse and solution",
   "defaults": {
    "matrix": [
     [
      4.0,
      1.0,
      0.0
     ],
     [
      1.0,
      4.0,
      1.0
     ],
     [
      0.0,
      1.0,
      4.0
     ]
    ],
    "rhs": [
     1.0,
     2.0,
     3.0
    ]
   },
   "help": "",
   "options": {}
  },
  "2.2": {
   "name": "Gaussian elimination",
   "defaults": {
    "A": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "b": [
     1.0,
     2.0
    ]
   },
   "help": "",
   "options": {}
  },
  "2.3": {
   "name": "LU solve",
   "defaults": {
    "A": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "b": [
     1.0,
     2.0
    ]
   },
   "help": "Enter a square matrix A and a right-hand vector b of matching length.",
   "options": {}
  },
  "2.3a": {
   "name": "Pivoted Crout LU, multiple solves, determinant and inverse",
   "defaults": {
    "matrix": [
     [
      4.0,
      1.0,
      0.0
     ],
     [
      1.0,
      4.0,
      1.0
     ],
     [
      0.0,
      1.0,
      4.0
     ]
    ],
    "rhs": [
     [
      1,
      2
     ],
     [
      2,
      4
     ],
     [
      3,
      6
     ]
    ]
   },
   "help": "P A = L U. U has unit diagonal.",
   "options": {}
  },
  "2.4": {
   "name": "Banded solve",
   "defaults": {
    "A": [
     [
      0,
      1
     ],
     [
      4,
      3
     ],
     [
      1,
      0
     ]
    ],
    "b": [
     1.0,
     2.0
    ]
   },
   "help": "Three rows store the padded upper, main and lower diagonals.",
   "options": {}
  },
  "2.4a": {
   "name": "Thomas tridiagonal elimination",
   "defaults": {
    "lower": [
     1,
     1
    ],
    "diagonal": [
     4,
     4,
     4
    ],
    "upper": [
     1,
     1
    ],
    "rhs": [
     1.0,
     2.0,
     3.0
    ]
   },
   "help": "",
   "options": {}
  },
  "2.4b": {
   "name": "General banded system",
   "defaults": {
    "ab": [
     [
      0,
      1,
      1
     ],
     [
      4,
      4,
      4
     ],
     [
      1,
      1,
      0
     ]
    ],
    "l": 1,
    "u": 1,
    "rhs": [
     1.0,
     2.0,
     3.0
    ]
   },
   "help": "Store A[i,j] in ab[u+i-j,j].",
   "options": {}
  },
  "2.5": {
   "name": "Mixed precision refinement",
   "defaults": {
    "A": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "b": [
     1.0,
     2.0
    ]
   },
   "help": "",
   "options": {}
  },
  "2.5a": {
   "name": "Iterative mixed precision correction",
   "defaults": {
    "matrix": [
     [
      4.0,
      1.0,
      0.0
     ],
     [
      1.0,
      4.0,
      1.0
     ],
     [
      0.0,
      1.0,
      4.0
     ]
    ],
    "rhs": [
     1.0,
     2.0,
     3.0
    ],
    "steps": 4
   },
   "help": "",
   "options": {}
  },
  "2.6": {
   "name": "SVD least squares",
   "defaults": {
    "A": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "b": [
     1.0,
     2.0
    ]
   },
   "help": "",
   "options": {}
  },
  "2.6a": {
   "name": "Golub-Reinsch SVD and pseudoinverse",
   "defaults": {
    "matrix": [
     [
      4.0,
      1.0,
      0.0
     ],
     [
      1.0,
      4.0,
      1.0
     ],
     [
      0.0,
      1.0,
      4.0
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "2.7": {
   "name": "Sparse solve",
   "defaults": {
    "A": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "b": [
     1.0,
     2.0
    ]
   },
   "help": "",
   "options": {}
  },
  "2.7a": {
   "name": "Sparse PCG, GMRES, BiCGSTAB and SOR",
   "defaults": {
    "matrix": [
     [
      4.0,
      1.0,
      0.0
     ],
     [
      1.0,
      4.0,
      1.0
     ],
     [
      0.0,
      1.0,
      4.0
     ]
    ],
    "rhs": [
     1.0,
     2.0,
     3.0
    ],
    "method": "pcg",
    "omega": 1.1,
    "tol": 1e-10
   },
   "help": "Select pcg, gmres, bicgstab or sor. PCG assumes positive definiteness.",
   "options": {
    "method": [
     "pcg",
     "gmres",
     "bicgstab",
     "sor"
    ]
   }
  },
  "2.8": {
   "name": "Toeplitz solve",
   "defaults": {
    "A": [
     4,
     1
    ],
    "b": [
     1.0,
     2.0
    ]
   },
   "help": "",
   "options": {}
  },
  "2.8a": {
   "name": "Quadratic-cost Vandermonde via divided differences",
   "defaults": {
    "table": "0 1;1 2;2 5;3 10"
   },
   "help": "Returns Newton and ascending power coefficients.",
   "options": {}
  },
  "2.8d": {
   "name": "Levinson-Durbin recursion",
   "defaults": {
    "c": [
     1,
     0.6,
     0.3,
     0.1
    ]
   },
   "help": "",
   "options": {}
  },
  "2.8v": {
   "name": "Vandermonde solve",
   "defaults": {
    "x": [
     0.0,
     1.0,
     2.0,
     3.0,
     4.0
    ],
    "b": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ]
   },
   "help": "",
   "options": {}
  },
  "2.9": {
   "name": "Cholesky solve",
   "defaults": {
    "A": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "b": [
     1.0,
     2.0
    ]
   },
   "help": "",
   "options": {}
  },
  "2.9a": {
   "name": "Cholesky factors",
   "defaults": {
    "matrix": [
     [
      4.0,
      1.0,
      0.0
     ],
     [
      1.0,
      4.0,
      1.0
     ],
     [
      0.0,
      1.0,
      4.0
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "2.10": {
   "name": "QR solve",
   "defaults": {
    "A": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "b": [
     1.0,
     2.0
    ]
   },
   "help": "",
   "options": {}
  },
  "2.10a": {
   "name": "Householder, Givens and modified Gram-Schmidt QR",
   "defaults": {
    "matrix": [
     [
      4.0,
      1.0,
      0.0
     ],
     [
      1.0,
      4.0,
      1.0
     ],
     [
      0.0,
      1.0,
      4.0
     ]
    ],
    "method": "givens",
    "rhs": [
     1.0,
     2.0,
     3.0
    ]
   },
   "help": "Use householder, givens or mgs for full column rank matrices.",
   "options": {
    "method": [
     "givens",
     "householder",
     "mgs"
    ]
   }
  },
  "2.11": {
   "name": "Strassen product",
   "defaults": {
    "a": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "b": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "2.11a": {
   "name": "Recursive block inversion by Schur complements",
   "defaults": {
    "matrix": [
     [
      4.0,
      1.0,
      0.0
     ],
     [
      1.0,
      4.0,
      1.0
     ],
     [
      0.0,
      1.0,
      4.0
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "3.1": {
   "name": "Barycentric polynomial",
   "defaults": {
    "x": [
     0.0,
     1.0,
     2.0,
     3.0,
     4.0
    ],
    "y": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ],
    "t": 1.5
   },
   "help": "",
   "options": {}
  },
  "3.1n": {
   "name": "Neville, Newton and Lagrange interpolation",
   "defaults": {
    "table": "0 1;1 2;2 5;3 10",
    "t": 1.5
   },
   "help": "",
   "options": {}
  },
  "3.1t": {
   "name": "Barycentric polynomial from table",
   "defaults": {
    "table": "0 1; 1 3; 2 4; 3 7; 4 9",
    "t": 1.5
   },
   "help": "",
   "options": {}
  },
  "3.2": {
   "name": "Floater-Hormann rational",
   "defaults": {
    "x": [
     0.0,
     1.0,
     2.0,
     3.0,
     4.0
    ],
    "y": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ],
    "t": 1.5
   },
   "help": "",
   "options": {}
  },
  "3.2b": {
   "name": "Bulirsch-Stoer rational interpolation",
   "defaults": {
    "table": "0 1;1 0.5;2 0.34;3 0.26",
    "t": 1.5
   },
   "help": "",
   "options": {}
  },
  "3.2t": {
   "name": "Floater-Hormann rational from table",
   "defaults": {
    "table": "0 1; 1 3; 2 4; 3 7; 4 9",
    "t": 1.5
   },
   "help": "",
   "options": {}
  },
  "3.3": {
   "name": "Cubic spline",
   "defaults": {
    "x": [
     0.0,
     1.0,
     2.0,
     3.0,
     4.0
    ],
    "y": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ],
    "t": 1.5
   },
   "help": "",
   "options": {}
  },
  "3.3c": {
   "name": "Natural and clamped cubic splines",
   "defaults": {
    "table": "0 1;1 2;2 5;3 10",
    "t": 1.5,
    "slopes": [
     0,
     6
    ]
   },
   "help": "",
   "options": {}
  },
  "3.3t": {
   "name": "Cubic spline from table",
   "defaults": {
    "table": "0 1; 1 3; 2 4; 3 7; 4 9",
    "t": 1.5
   },
   "help": "Enter distinct x values and the target t. The spline uses not-a-knot endpoints.",
   "options": {}
  },
  "3.4": {
   "name": "Ordered insertion index",
   "defaults": {
    "a": [
     0.0,
     1.0,
     2.0,
     3.0,
     4.0
    ],
    "v": 2.4
   },
   "help": "",
   "options": {}
  },
  "3.4h": {
   "name": "Locate and exponential hunt",
   "defaults": {
    "x": [
     1,
     2,
     4,
     8,
     16
    ],
    "t": 6,
    "start": 1
   },
   "help": "Return lower interval index, including -1 below the table.",
   "options": {}
  },
  "3.5": {
   "name": "Polynomial coefficients, descending",
   "defaults": {
    "x": [
     0.0,
     1.0,
     2.0,
     3.0,
     4.0
    ],
    "y": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ]
   },
   "help": "",
   "options": {}
  },
  "3.6": {
   "name": "Bilinear interpolation",
   "defaults": {
    "z": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "t": [
     0.3,
     0.7
    ]
   },
   "help": "",
   "options": {}
  },
  "3.6c": {
   "name": "Tensor grid linear and cubic interpolation",
   "defaults": {
    "axes": [
     [
      0,
      1,
      2,
      3
     ],
     [
      0,
      1,
      2,
      3
     ]
    ],
    "z": [
     [
      0,
      1,
      2,
      3
     ],
     [
      1,
      2,
      3,
      4
     ],
     [
      4,
      5,
      6,
      7
     ],
     [
      9,
      10,
      11,
      12
     ]
    ],
    "target": [
     1.5,
     1.5
    ],
    "method": "cubic"
   },
   "help": "Choose linear or cubic. Cubic needs four samples per dimension.",
   "options": {
    "method": [
     "linear",
     "cubic"
    ]
   }
  },
  "3.6s": {
   "name": "Scattered multidimensional interpolation",
   "defaults": {
    "coords": [
     [
      0,
      0
     ],
     [
      0,
      1
     ],
     [
      1,
      0
     ],
     [
      1,
      1
     ]
    ],
    "values": [
     1,
     2,
     3,
     5
    ],
    "target": [
     0.4,
     0.4
    ]
   },
   "help": "",
   "options": {}
  },
  "4.1": {
   "name": "Simpson integral of exp(x) on [0,1]",
   "defaults": {
    "n": 16
   },
   "help": "",
   "options": {}
  },
  "4.1f": {
   "name": "Integrate a formula",
   "defaults": {
    "formula": "exp(x)",
    "a": 0.0,
    "b": 1.0,
    "n": 16,
    "rule": "simpson"
   },
   "help": "Enter f(x), the limits and the interval count. Simpson requires an even n. Romberg requires a power of two.",
   "options": {
    "rule": [
     "simpson",
     "trapezoid",
     "romberg"
    ]
   }
  },
  "4.1n": {
   "name": "Open and closed composite Newton-Cotes",
   "defaults": {
    "formula": "exp(x)",
    "a": 0.0,
    "b": 1.0,
    "nodes": 3,
    "panels": 4,
    "opened": false
   },
   "help": "Use 1 to 10 interior nodes or 2 to 10 closed nodes.",
   "options": {}
  },
  "4.2": {
   "name": "trapezoid integral of exp(x) on [0,1]",
   "defaults": {
    "n": 16
   },
   "help": "",
   "options": {}
  },
  "4.2a": {
   "name": "Refined trapezoid, Simpson and Romberg",
   "defaults": {
    "formula": "exp(x)",
    "a": 0.0,
    "b": 1.0,
    "rule": "simpson",
    "tol": 1e-08
   },
   "help": "Use trapezoid, simpson or romberg. Stop on successive change.",
   "options": {
    "rule": [
     "simpson",
     "trapezoid",
     "romberg"
    ]
   }
  },
  "4.2t": {
   "name": "Trapezoids from ordered points",
   "defaults": {
    "table": "0 1; 1 3; 2 4; 3 7; 4 9"
   },
   "help": "",
   "options": {}
  },
  "4.3": {
   "name": "Romberg integral of exp(x) on [0,1]",
   "defaults": {
    "n": 16
   },
   "help": "",
   "options": {}
  },
  "4.4": {
   "name": "Improper exponential tail",
   "defaults": {
    "rate": 2
   },
   "help": "",
   "options": {}
  },
  "4.4m": {
   "name": "Open midpoint with infinite or singular substitution",
   "defaults": {
    "formula": "exp(-x)",
    "a": 0.0,
    "b": 1.0,
    "mode": "infinite",
    "n": 1024
   },
   "help": "infinite maps to [a,infinity). left and right handle endpoint singularities on [a,b].",
   "options": {
    "mode": [
     "infinite",
     "left",
     "right"
    ]
   }
  },
  "4.5": {
   "name": "Gauss-Legendre exponential",
   "defaults": {
    "n": 5
   },
   "help": "",
   "options": {}
  },
  "4.5g": {
   "name": "Gaussian rules and orthogonal nodes",
   "defaults": {
    "formula": "x^2",
    "family": "legendre",
    "n": 5
   },
   "help": "legendre, laguerre, hermite and chebyshev use their classical weight and domain.",
   "options": {
    "family": [
     "legendre",
     "laguerre",
     "hermite",
     "chebyshev"
    ]
   }
  },
  "4.6": {
   "name": "Unit square integral of (x+y)^p",
   "defaults": {
    "p": 2
   },
   "help": "",
   "options": {}
  },
  "4.6t": {
   "name": "Iterated integration with variable bounds",
   "defaults": {
    "formula": "x+y+z",
    "limits": [
     0,
     1
    ],
    "y_bounds": [
     "0",
     "x"
    ],
    "z_bounds": [
     "0",
     "x+y"
    ]
   },
   "help": "Use x in y limits and x,y in z limits.",
   "options": {}
  },
  "5.1": {
   "name": "Exponential series",
   "defaults": {
    "x": 0.5,
    "n": 12
   },
   "help": "",
   "options": {}
  },
  "5.1e": {
   "name": "Euler acceleration and least-term truncation",
   "defaults": {
    "terms": [
     1,
     0.5,
     0.3333333333333333,
     0.25,
     0.2,
     0.16666666666666666
    ],
    "tol": 1e-12
   },
   "help": "Enter unsigned alternating magnitudes. Stop the raw asymptotic sum at its least term.",
   "options": {}
  },
  "5.2": {
   "name": "Finite continued fraction",
   "defaults": {
    "a": [
     1,
     2,
     2,
     2
    ]
   },
   "help": "",
   "options": {}
  },
  "5.2l": {
   "name": "Modified Lentz continued fraction",
   "defaults": {
    "a": [
     1,
     1,
     1,
     1,
     1,
     1,
     1,
     1,
     1,
     1,
     1,
     1
    ],
    "b": [
     1,
     2,
     2,
     2,
     2,
     2,
     2,
     2,
     2,
     2,
     2,
     2,
     2
    ],
    "tol": 1e-12
   },
   "help": "b[0] + a[0]/(b[1]+...).",
   "options": {}
  },
  "5.3": {
   "name": "Rational polynomial",
   "defaults": {
    "a": [
     1.0,
     2.0
    ],
    "b": [
     2,
     1
    ],
    "x": 2.0
   },
   "help": "",
   "options": {}
  },
  "5.3h": {
   "name": "Horner rational evaluation",
   "defaults": {
    "numerator": [
     1,
     0,
     1
    ],
    "denominator": [
     1,
     2
    ],
    "x": 2.0
   },
   "help": "Coefficients descend in degree.",
   "options": {}
  },
  "5.4": {
   "name": "Complex square root",
   "defaults": {
    "re": -1,
    "im": 2
   },
   "help": "",
   "options": {}
  },
  "5.4d": {
   "name": "Scaled complex quotient and modulus",
   "defaults": {
    "a": [
     2,
     1
    ],
    "b": [
     3,
     4
    ]
   },
   "help": "",
   "options": {}
  },
  "5.5": {
   "name": "Clenshaw evaluation",
   "defaults": {
    "c": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ],
    "t": 0.3
   },
   "help": "",
   "options": {}
  },
  "5.5r": {
   "name": "Legendre recurrence and reverse Clenshaw sum",
   "defaults": {
    "c": [
     1,
     2,
     3,
     4
    ],
    "x": 0.4
   },
   "help": "",
   "options": {}
  },
  "5.6": {
   "name": "Polynomial roots",
   "defaults": {
    "p": [
     1,
     -3,
     2
    ]
   },
   "help": "",
   "options": {}
  },
  "5.6s": {
   "name": "Cancellation-resistant quadratic and scaled cubic",
   "defaults": {
    "c": [
     1.0,
     -100000000.0,
     1.0
    ]
   },
   "help": "Descending coefficients. The cubic uses a balanced companion matrix and root polishing.",
   "options": {}
  },
  "5.7": {
   "name": "Central derivative of exp",
   "defaults": {
    "x": 1.0,
    "h": 1e-05
   },
   "help": "",
   "options": {}
  },
  "5.7d": {
   "name": "Forward, backward, centred and extrapolated differences",
   "defaults": {
    "formula": "exp(x)",
    "x": 1.0,
    "h": 0.0
   },
   "help": "",
   "options": {}
  },
  "5.7f": {
   "name": "Differentiate a formula",
   "defaults": {
    "formula": "sin(x)",
    "x": 0.5,
    "h": 1e-05
   },
   "help": "",
   "options": {}
  },
  "5.8": {
   "name": "Chebyshev coefficients for exp",
   "defaults": {
    "n": 8
   },
   "help": "",
   "options": {}
  },
  "5.8c": {
   "name": "Chebyshev approximation and calculus on an interval",
   "defaults": {
    "formula": "exp(x)",
    "a": -1.0,
    "b": 1.0,
    "degree": 7
   },
   "help": "",
   "options": {}
  },
  "5.9": {
   "name": "Derivative and primitive for exp",
   "defaults": {
    "n": 8
   },
   "help": "",
   "options": {}
  },
  "5.9c": {
   "name": "Differentiate, integrate and convert a Chebyshev series",
   "defaults": {
    "c": [
     1.0,
     2.0,
     3.0
    ],
    "limits": [
     -1,
     1
    ]
   },
   "help": "",
   "options": {}
  },
  "5.10": {
   "name": "Power coefficients for exp",
   "defaults": {
    "n": 8
   },
   "help": "",
   "options": {}
  },
  "5.11": {
   "name": "Economized polynomial for exp",
   "defaults": {
    "n": 8
   },
   "help": "",
   "options": {}
  },
  "5.11e": {
   "name": "Economization with uniform error bound",
   "defaults": {
    "c": [
     1,
     1,
     0.5,
     0.16,
     0.04,
     0.008
    ],
    "degree": 3
   },
   "help": "Ascending powers on [-1,1].",
   "options": {}
  },
  "5.12": {
   "name": "Pade approximation of exp",
   "defaults": {
    "m": 3,
    "t": 0.5
   },
   "help": "",
   "options": {}
  },
  "5.12p": {
   "name": "Pade from Taylor coefficients",
   "defaults": {
    "c": [
     1,
     1,
     0.5,
     0.16666666666666666,
     0.041666666666666664
    ],
    "m": 2
   },
   "help": "",
   "options": {}
  },
  "5.13": {
   "name": "Rational Chebyshev collocation of exp",
   "defaults": {
    "n": 3,
    "t": 0.5
   },
   "help": "",
   "options": {}
  },
  "5.13r": {
   "name": "Rational Remez exchange",
   "defaults": {
    "formula": "exp(x)",
    "a": -1.0,
    "b": 1.0,
    "m": 2,
    "n": 1,
    "tol": 1e-09
   },
   "help": "Numerical minimax exchange on a dense grid. Q has constant term one.",
   "options": {}
  },
  "5.14": {
   "name": "Complex exponential by path integration",
   "defaults": {
    "z": [
     0,
     1
    ]
   },
   "help": "",
   "options": {}
  },
  "5.14p": {
   "name": "Complex ODE along a polygonal path",
   "defaults": {
    "vertices": [
     [
      0,
      0
     ],
     [
      0.3,
      0.5
     ],
     [
      0,
      1
     ]
    ],
    "initial": [
     1,
     0
    ],
    "real": "u",
    "imag": "v"
   },
   "help": "For z=x+iy and solution u+iv supply real and imaginary parts of the derivative.",
   "options": {}
  },
  "6.1": {
   "name": "Gamma, beta, factorial and binomial",
   "defaults": {
    "t": 3
   },
   "help": "",
   "options": {}
  },
  "6.1l": {
   "name": "Lanczos log gamma",
   "defaults": {
    "x": 4.5
   },
   "help": "",
   "options": {}
  },
  "6.2": {
   "name": "Incomplete gamma, erf, chi-square and Poisson CDF",
   "defaults": {
    "t": 3
   },
   "help": "",
   "options": {}
  },
  "6.2p": {
   "name": "Gamma tails, error functions and probabilities",
   "defaults": {
    "a": 2.0,
    "x": 1.0,
    "n": 5
   },
   "help": "",
   "options": {}
  },
  "6.3": {
   "name": "Exponential integral",
   "defaults": {
    "t": 3
   },
   "help": "",
   "options": {}
  },
  "6.3n": {
   "name": "Exponential integrals of variable order",
   "defaults": {
    "n": 3,
    "x": 1.0
   },
   "help": "",
   "options": {}
  },
  "6.4": {
   "name": "Incomplete beta and t, F, binomial CDF",
   "defaults": {
    "t": 3
   },
   "help": "",
   "options": {}
  },
  "6.4p": {
   "name": "Beta and distribution parameters",
   "defaults": {
    "a": 3,
    "b": 5,
    "x": 0.4,
    "k": 1
   },
   "help": "",
   "options": {}
  },
  "6.5": {
   "name": "Bessel J and Y",
   "defaults": {
    "t": 3
   },
   "help": "",
   "options": {}
  },
  "6.5m": {
   "name": "Miller backward Bessel recurrence",
   "defaults": {
    "n": 4,
    "x": 2.0
   },
   "help": "",
   "options": {}
  },
  "6.6": {
   "name": "Modified Bessel I and K",
   "defaults": {
    "t": 3
   },
   "help": "",
   "options": {}
  },
  "6.6v": {
   "name": "Cylindrical, modified and spherical Bessel functions",
   "defaults": {
    "order": 2.5,
    "n": 2,
    "x": 1.0
   },
   "help": "",
   "options": {}
  },
  "6.7": {
   "name": "Fractional J, Airy and spherical Bessel",
   "defaults": {
    "t": 3
   },
   "help": "",
   "options": {}
  },
  "6.7a": {
   "name": "Airy functions via fractional Bessel functions",
   "defaults": {
    "x": 1.0
   },
   "help": "",
   "options": {}
  },
  "6.8": {
   "name": "Spherical harmonic Y21",
   "defaults": {
    "t": 3
   },
   "help": "",
   "options": {}
  },
  "6.8l": {
   "name": "Associated Legendre and spherical harmonics",
   "defaults": {
    "l": 3,
    "m": 1,
    "theta": 0.7,
    "phi": 0.2
   },
   "help": "",
   "options": {}
  },
  "6.9": {
   "name": "Fresnel, Si and Ci",
   "defaults": {
    "t": 3
   },
   "help": "",
   "options": {}
  },
  "6.10": {
   "name": "Dawson integral",
   "defaults": {
    "t": 3
   },
   "help": "",
   "options": {}
  },
  "6.11": {
   "name": "Elliptic and Jacobi functions",
   "defaults": {
    "t": 3
   },
   "help": "",
   "options": {}
  },
  "6.11c": {
   "name": "Carlson symmetric and Legendre elliptic forms",
   "defaults": {
    "x": 1.0,
    "y": 2.0,
    "z": 3.0,
    "p": 4.0,
    "phi": 0.5,
    "m": 0.3
   },
   "help": "",
   "options": {}
  },
  "6.12": {
   "name": "Hypergeometric function",
   "defaults": {
    "t": 3
   },
   "help": "",
   "options": {}
  },
  "6.12h": {
   "name": "Gauss hypergeometric function",
   "defaults": {
    "a": 1.0,
    "b": 2.0,
    "c": 3.0,
    "z": 0.6
   },
   "help": "",
   "options": {}
  },
  "7.1": {
   "name": "Uniform",
   "defaults": {
    "n": 8,
    "seed": 42
   },
   "help": "",
   "options": {}
  },
  "7.1g": {
   "name": "LCG, subtractive and combined L Ecuyer generators",
   "defaults": {
    "seed": 37,
    "second": 59,
    "n": 10
   },
   "help": "",
   "options": {}
  },
  "7.2": {
   "name": "Exponential and Gaussian",
   "defaults": {
    "n": 8,
    "seed": 42
   },
   "help": "",
   "options": {}
  },
  "7.2b": {
   "name": "Inverse exponential and Box-Muller pairs",
   "defaults": {
    "seed": 42,
    "n": 5
   },
   "help": "",
   "options": {}
  },
  "7.3": {
   "name": "Gamma, Poisson and binomial",
   "defaults": {
    "n": 8,
    "seed": 42
   },
   "help": "",
   "options": {}
  },
  "7.3r": {
   "name": "Rejection samplers for gamma, Poisson and binomial",
   "defaults": {
    "alpha": 2.0,
    "rate": 4.0,
    "trials": 12,
    "prob": 0.4,
    "n": 6,
    "seed": 37
   },
   "help": "Gamma shape at least one. Poisson uses a geometric envelope, binomial a discrete uniform envelope.",
   "options": {}
  },
  "7.4": {
   "name": "Random bits",
   "defaults": {
    "n": 8,
    "seed": 42
   },
   "help": "",
   "options": {}
  },
  "7.4l": {
   "name": "LFSR and von Neumann bit extraction",
   "defaults": {
    "state": 19,
    "mask": 184,
    "n": 64
   },
   "help": "",
   "options": {}
  },
  "7.5": {
   "name": "Hash counter uniforms",
   "defaults": {
    "n": 8,
    "seed": 42
   },
   "help": "",
   "options": {}
  },
  "7.5c": {
   "name": "Block cipher counter sequence",
   "defaults": {
    "seed": 42,
    "counter": 0,
    "n": 8,
    "cipher": "AES"
   },
   "help": "AES or legacy DES for reproducible numerical simulations only.",
   "options": {
    "cipher": [
     "AES",
     "DES"
    ]
   }
  },
  "7.6": {
   "name": "Monte Carlo integral of exp",
   "defaults": {
    "n": 256,
    "seed": 42
   },
   "help": "",
   "options": {}
  },
  "7.7": {
   "name": "Scrambled Sobol points",
   "defaults": {
    "n": 8,
    "seed": 42
   },
   "help": "",
   "options": {}
  },
  "7.7h": {
   "name": "Sobol and Halton sequences",
   "defaults": {
    "dim": 2,
    "power": 3,
    "seed": 3
   },
   "help": "",
   "options": {}
  },
  "7.8": {
   "name": "Recursive stratified integral of exp",
   "defaults": {
    "n": 256,
    "seed": 42
   },
   "help": "",
   "options": {}
  },
  "7.8v": {
   "name": "VEGAS, MISER and plain Monte Carlo",
   "defaults": {
    "formula": "exp(x+y)",
    "bounds": [
     [
      0,
      1
     ],
     [
      0,
      1
     ]
    ],
    "method": "vegas",
    "samples": 2048,
    "rounds": 4,
    "seed": 42
   },
   "help": "Choose vegas, miser or plain. Use x, y, z in up to three dimensions. VEGAS uses samples per round.",
   "options": {
    "method": [
     "vegas",
     "miser",
     "plain"
    ]
   }
  },
  "8.1": {
   "name": "Insertion and Shell",
   "defaults": {
    "a": [
     4,
     1,
     2,
     7,
     3,
     6
    ]
   },
   "help": "",
   "options": {}
  },
  "8.2": {
   "name": "Quicksort",
   "defaults": {
    "a": [
     4,
     1,
     2,
     7,
     3,
     6
    ]
   },
   "help": "",
   "options": {}
  },
  "8.3": {
   "name": "Heapsort",
   "defaults": {
    "a": [
     4,
     1,
     2,
     7,
     3,
     6
    ]
   },
   "help": "",
   "options": {}
  },
  "8.4": {
   "name": "Index and rank",
   "defaults": {
    "a": [
     4,
     1,
     2,
     7,
     3,
     6
    ]
   },
   "help": "",
   "options": {}
  },
  "8.5": {
   "name": "Mth largest",
   "defaults": {
    "a": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ],
    "m": 2
   },
   "help": "",
   "options": {}
  },
  "8.5q": {
   "name": "Quickselect by ascending or descending rank",
   "defaults": {
    "values": [
     4,
     1,
     8,
     3,
     5,
     2
    ],
    "k": 2,
    "largest": true
   },
   "help": "",
   "options": {}
  },
  "8.6": {
   "name": "Equivalence classes",
   "defaults": {
    "edges": [
     [
      1,
      2
     ],
     [
      3,
      4
     ],
     [
      2,
      5
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "8.6u": {
   "name": "Union-find with path compression",
   "defaults": {
    "n": 6,
    "edges": [
     [
      0,
      1
     ],
     [
      2,
      3
     ],
     [
      1,
      2
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "9.1": {
   "name": "bisect for cos(x) - x",
   "defaults": {
    "a": 0.0,
    "b": 1.0
   },
   "help": "",
   "options": {}
  },
  "9.1s": {
   "name": "Bracket scan and scalar root methods",
   "defaults": {
    "formula": "cos(x)-x",
    "a": 0.0,
    "b": 1.0,
    "method": "safe",
    "derivative": "-sin(x)-1",
    "tol": 1e-11
   },
   "help": "scan, safe, newton, bisect, secant, ridder, false, brentq. Only Newton methods need the derivative.",
   "options": {
    "method": [
     "safe",
     "scan",
     "newton",
     "bisect",
     "secant",
     "ridder",
     "false",
     "brentq"
    ]
   }
  },
  "9.2": {
   "name": "secant for cos(x) - x",
   "defaults": {
    "a": 0.0,
    "b": 1.0
   },
   "help": "",
   "options": {}
  },
  "9.2f": {
   "name": "false position for cos(x) - x",
   "defaults": {
    "a": 0.0,
    "b": 1.0
   },
   "help": "",
   "options": {}
  },
  "9.2r": {
   "name": "ridder for cos(x) - x",
   "defaults": {
    "a": 0.0,
    "b": 1.0
   },
   "help": "",
   "options": {}
  },
  "9.3": {
   "name": "brentq for cos(x) - x",
   "defaults": {
    "a": 0.0,
    "b": 1.0
   },
   "help": "",
   "options": {}
  },
  "9.3f": {
   "name": "Bracketed root of a formula",
   "defaults": {
    "formula": "cos(x)-x",
    "a": 0.0,
    "b": 1.0
   },
   "help": "Choose a continuous function with opposite signs at a and b.",
   "options": {}
  },
  "9.4": {
   "name": "newton for cos(x) - x",
   "defaults": {
    "a": 0.0,
    "b": 1.0
   },
   "help": "",
   "options": {}
  },
  "9.5": {
   "name": "Polynomial zeros",
   "defaults": {
    "p": [
     1,
     0,
     0,
     -1
    ]
   },
   "help": "",
   "options": {}
  },
  "9.5l": {
   "name": "Laguerre and Bairstow deflation",
   "defaults": {
    "c": [
     1.0,
     0.0,
     0.0,
     -1.0
    ],
    "method": "laguerre",
    "start": [
     0.1,
     0.2
    ]
   },
   "help": "Descending coefficients. Choose laguerre or bairstow.",
   "options": {
    "method": [
     "laguerre",
     "bairstow"
    ]
   }
  },
  "9.6": {
   "name": "Newton on circle and diagonal",
   "defaults": {
    "v": [
     0.3,
     0.9
    ]
   },
   "help": "",
   "options": {}
  },
  "9.7": {
   "name": "Damped Newton on circle and diagonal",
   "defaults": {
    "v": [
     0.3,
     0.9
    ]
   },
   "help": "",
   "options": {}
  },
  "9.7g": {
   "name": "Newton, backtracking, Broyden and trust region",
   "defaults": {
    "formulas": [
     "x*x+y*y-1",
     "x-y"
    ],
    "start": [
     0.4,
     0.8
    ],
    "method": "line",
    "tol": 1e-09
   },
   "help": "Use x,y,z for up to three equations. Methods newton, line, broyden or trust.",
   "options": {
    "method": [
     "line",
     "newton",
     "broyden",
     "trust"
    ]
   }
  },
  "10.1": {
   "name": "golden quadratic",
   "defaults": {
    "v": 2
   },
   "help": "",
   "options": {}
  },
  "10.2": {
   "name": "brent quadratic",
   "defaults": {
    "v": 2
   },
   "help": "",
   "options": {}
  },
  "10.2f": {
   "name": "Bounded minimum of a formula",
   "defaults": {
    "formula": "(x-2)^2",
    "a": -1.0,
    "b": 4.0
   },
   "help": "",
   "options": {}
  },
  "10.3": {
   "name": "BFGS quadratic",
   "defaults": {
    "v": 2
   },
   "help": "",
   "options": {}
  },
  "10.3d": {
   "name": "Golden, parabolic, Brent and derivative Brent search",
   "defaults": {
    "formula": "(x-2)^2+1",
    "derivative": "2*(x-2)",
    "bounds": [
     0.0,
     1.0,
     4.0
    ],
    "method": "dbrent",
    "maximize": false
   },
   "help": "Supply a bracketing triple. Select dbrent, parabolic, golden or brent.",
   "options": {
    "method": [
     "dbrent",
     "golden",
     "parabolic",
     "brent"
    ]
   }
  },
  "10.4": {
   "name": "Nelder-Mead Rosenbrock",
   "defaults": {
    "v": [
     -1.2,
     1.0
    ]
   },
   "help": "",
   "options": {}
  },
  "10.5": {
   "name": "Powell Rosenbrock",
   "defaults": {
    "v": [
     -1.2,
     1.0
    ]
   },
   "help": "",
   "options": {}
  },
  "10.6": {
   "name": "CG Rosenbrock",
   "defaults": {
    "v": [
     -1.2,
     1.0
    ]
   },
   "help": "",
   "options": {}
  },
  "10.6g": {
   "name": "Fletcher-Reeves, Polak-Ribiere, DFP and BFGS",
   "defaults": {
    "formula": "(x-1)^2+2*(y+2)^2",
    "start": [
     3.0,
     1.0
    ],
    "method": "DFP",
    "maximize": false
   },
   "help": "FR, PR, DFP, BFGS, Nelder-Mead and Powell. Variables x,y,z.",
   "options": {
    "method": [
     "DFP",
     "BFGS",
     "FR",
     "PR",
     "Nelder-Mead",
     "Powell"
    ]
   }
  },
  "10.7": {
   "name": "BFGS Rosenbrock",
   "defaults": {
    "v": [
     -1.2,
     1.0
    ]
   },
   "help": "",
   "options": {}
  },
  "10.8": {
   "name": "Dual simplex linear program",
   "defaults": {
    "c": [
     -1,
     -2
    ],
    "A": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "b": [
     1.0,
     2.0
    ]
   },
   "help": "",
   "options": {}
  },
  "10.8s": {
   "name": "Primal simplex tableau with slack basis",
   "defaults": {
    "c": [
     3.0,
     2.0
    ],
    "matrix": [
     [
      1,
      1
     ],
     [
      1,
      0
     ],
     [
      0,
      1
     ]
    ],
    "rhs": [
     4,
     2,
     3
    ]
   },
   "help": "Maximise c dot x under A x <= rhs, x >= 0, rhs >= 0.",
   "options": {}
  },
  "10.9": {
   "name": "Dual annealing Rosenbrock",
   "defaults": {
    "seed": 42
   },
   "help": "",
   "options": {}
  },
  "10.9a": {
   "name": "Geometric annealing on vectors or tours",
   "defaults": {
    "points": [
     [
      0,
      0
     ],
     [
      1,
      1
     ],
     [
      0,
      1
     ],
     [
      1,
      0
     ]
    ],
    "seed": 42,
    "temperature": 1.0,
    "cooling": 0.92,
    "tour": true
   },
   "help": "Tour minimises closed path length. Continuous mode minimises the squared norm of the first point.",
   "options": {}
  },
  "11.1": {
   "name": "Jacobi rotations",
   "defaults": {
    "A": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "11.1v": {
   "name": "Jacobi eigenpairs by plane rotations",
   "defaults": {
    "matrix": [
     [
      4.0,
      1.0,
      0.0
     ],
     [
      1.0,
      4.0,
      1.0
     ],
     [
      0.0,
      1.0,
      4.0
     ]
    ],
    "tol": 1e-12
   },
   "help": "",
   "options": {}
  },
  "11.2": {
   "name": "Symmetric Householder reduction",
   "defaults": {
    "a": [
     [
      3,
      1,
      2
     ],
     [
      1,
      2,
      1
     ],
     [
      2,
      1,
      4
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "11.2g": {
   "name": "Symmetric Givens tridiagonalization",
   "defaults": {
    "matrix": [
     [
      3,
      1,
      2
     ],
     [
      1,
      2,
      1
     ],
     [
      2,
      1,
      4
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "11.3": {
   "name": "Tridiagonal eigenpairs",
   "defaults": {
    "d": [
     2,
     2,
     2
    ],
    "e": [
     -1,
     -1
    ]
   },
   "help": "",
   "options": {}
  },
  "11.3q": {
   "name": "Implicit shifted QL or QR",
   "defaults": {
    "d": [
     2.0,
     2.0,
     2.0
    ],
    "e": [
     -1.0,
     -1.0
    ],
    "direction": "QL"
   },
   "help": "Implicit symmetric tridiagonal iteration. Reverse the axes for QR.",
   "options": {
    "direction": [
     "QL",
     "QR"
    ]
   }
  },
  "11.4": {
   "name": "Hermitian eigenpairs",
   "defaults": {
    "a": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "11.4r": {
   "name": "Hermitian real symmetric embedding",
   "defaults": {
    "real": [
     [
      2,
      1
     ],
     [
      1,
      3
     ]
    ],
    "imag": [
     [
      0,
      1
     ],
     [
      -1,
      0
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "11.5": {
   "name": "Hessenberg reduction",
   "defaults": {
    "a": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "11.6": {
   "name": "Real Schur decomposition",
   "defaults": {
    "a": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "11.6f": {
   "name": "Francis real double-shift iteration",
   "defaults": {
    "matrix": [
     [
      3,
      1,
      2
     ],
     [
      1,
      2,
      1
     ],
     [
      0,
      1,
      4
     ]
    ]
   },
   "help": "Implicit bulge chase with one- and two-row deflation.",
   "options": {}
  },
  "11.7": {
   "name": "Inverse iteration",
   "defaults": {
    "A": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "shift": 2,
    "n": 16
   },
   "help": "",
   "options": {}
  },
  "11.7t": {
   "name": "Shifted inverse iteration with residual tolerance",
   "defaults": {
    "matrix": [
     [
      4.0,
      1.0,
      0.0
     ],
     [
      1.0,
      4.0,
      1.0
     ],
     [
      0.0,
      1.0,
      4.0
     ]
    ],
    "shift": 2.5,
    "tol": 1e-10
   },
   "help": "",
   "options": {}
  },
  "12.1": {
   "name": "Direct DFT",
   "defaults": {
    "a": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ]
   },
   "help": "",
   "options": {}
  },
  "12.2": {
   "name": "FFT",
   "defaults": {
    "a": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ]
   },
   "help": "",
   "options": {}
  },
  "12.2r": {
   "name": "Radix-2 Cooley-Tukey, direct DFT and inverse",
   "defaults": {
    "real": [
     1,
     2,
     3,
     4,
     5,
     6,
     7,
     8
    ],
    "imag": [],
    "inverse": false,
    "method": "fft"
   },
   "help": "",
   "options": {
    "method": [
     "fft",
     "dft"
    ]
   }
  },
  "12.3": {
   "name": "Real, sine and cosine transforms",
   "defaults": {
    "a": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ]
   },
   "help": "",
   "options": {}
  },
  "12.4": {
   "name": "Multidimensional FFT",
   "defaults": {
    "a": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "12.5": {
   "name": "Real multidimensional FFT",
   "defaults": {
    "a": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "12.5t": {
   "name": "Real or complex tensor transform and inverse",
   "defaults": {
    "data": [
     [
      [
       1,
       2
      ],
      [
       3,
       4
      ]
     ],
     [
      [
       4,
       3
      ],
      [
       2,
       1
      ]
     ]
    ],
    "real": true
   },
   "help": "Real input array of any dimension. Returns spectrum and round-trip reconstruction.",
   "options": {}
  },
  "12.6": {
   "name": "Row-wise then column-wise FFT",
   "defaults": {
    "a": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "12.6d": {
   "name": "Four-step FFT with temporary file storage",
   "defaults": {
    "data": [
     0,
     1,
     2,
     3,
     4,
     5,
     6,
     7,
     8,
     9,
     10,
     11,
     12,
     13,
     14,
     15
    ],
    "rows": 4
   },
   "help": "Disk-backed intermediate on desktop, virtual filesystem in the browser. Supply a row count dividing length.",
   "options": {}
  },
  "13.1": {
   "name": "FFT convolution and regularized recovery",
   "defaults": {
    "a": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "h": [
     0.7,
     0.3
    ],
    "r": 0.01
   },
   "help": "",
   "options": {}
  },
  "13.1d": {
   "name": "Linear convolution and FFT deconvolution of observations",
   "defaults": {
    "data": [
     1,
     2,
     1,
     0
    ],
    "kernel": [
     0.75,
     0.25
    ],
    "regularization": 1e-08
   },
   "help": "Returns linear convolution and separately estimates the source of circularly blurred input data.",
   "options": {}
  },
  "13.2": {
   "name": "FFT correlation",
   "defaults": {
    "a": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "b": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ]
   },
   "help": "",
   "options": {}
  },
  "13.3": {
   "name": "Spectral Wiener shrinkage",
   "defaults": {
    "a": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "noise": 0.1
   },
   "help": "",
   "options": {}
  },
  "13.3w": {
   "name": "FFT Wiener deconvolution and autocorrelation",
   "defaults": {
    "data": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "response": [
     0.8,
     0.2
    ],
    "noise": 0.2,
    "power": 1.0
   },
   "help": "",
   "options": {}
  },
  "13.4": {
   "name": "Periodogram",
   "defaults": {
    "a": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "fs": 8
   },
   "help": "",
   "options": {}
  },
  "13.4w": {
   "name": "Welch and Bartlett spectra",
   "defaults": {
    "data": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "fs": 8.0,
    "segment": 16,
    "window": "hann"
   },
   "help": "",
   "options": {
    "window": [
     "hann",
     "hamming",
     "boxcar",
     "blackman"
    ]
   }
  },
  "13.5": {
   "name": "FIR filter",
   "defaults": {
    "a": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "h": [
     0.5,
     0.5
    ]
   },
   "help": "",
   "options": {}
  },
  "13.5i": {
   "name": "Recursive IIR and FIR filtering",
   "defaults": {
    "data": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "b": [
     0.2
    ],
    "a": [
     1,
     -0.8
    ]
   },
   "help": "",
   "options": {}
  },
  "13.6": {
   "name": "Linear prediction coefficients and variance",
   "defaults": {
    "a": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "p": 3
   },
   "help": "",
   "options": {}
  },
  "13.6b": {
   "name": "Burg LPC, prediction and maximum entropy spectrum",
   "defaults": {
    "data": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "order": 3
   },
   "help": "",
   "options": {}
  },
  "13.7": {
   "name": "All-pole spectrum",
   "defaults": {
    "a": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "p": 3
   },
   "help": "",
   "options": {}
  },
  "13.8": {
   "name": "Lomb-Scargle power",
   "defaults": {
    "t": [
     0,
     0.6,
     2,
     3,
     4
    ],
    "y": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ],
    "w": [
     0.1,
     1,
     2
    ]
   },
   "help": "",
   "options": {}
  },
  "13.9": {
   "name": "Fourier integral by rectangular sampling",
   "defaults": {
    "a": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "dt": 0.1
   },
   "help": "",
   "options": {}
  },
  "13.9f": {
   "name": "Filon Fourier integral and FFT endpoint correction",
   "defaults": {
    "formula": "exp(-x)",
    "a": 0.0,
    "b": 1.0,
    "omega": 3.0,
    "panels": 16
   },
   "help": "Integrates a quadratic on each pair of subintervals against exp(-i omega x).",
   "options": {}
  },
  "13.10": {
   "name": "Haar wavelet transform",
   "defaults": {
    "a": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ]
   },
   "help": "",
   "options": {}
  },
  "13.10m": {
   "name": "Mallat wavelet pyramid and reconstruction",
   "defaults": {
    "data": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "wavelet": "db2",
    "level": 2
   },
   "help": "",
   "options": {
    "wavelet": [
     "db2",
     "haar",
     "db3",
     "sym2"
    ]
   }
  },
  "13.11": {
   "name": "Bandlimited resampling",
   "defaults": {
    "a": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "n": 32
   },
   "help": "",
   "options": {}
  },
  "13.11s": {
   "name": "Finite Shannon sinc reconstruction",
   "defaults": {
    "data": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "dt": 1.0,
    "t": [
     0.5,
     1.0,
     1.5
    ]
   },
   "help": "",
   "options": {}
  },
  "14.1": {
   "name": "Mean, sample variance, skewness and excess kurtosis",
   "defaults": {
    "a": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ]
   },
   "help": "",
   "options": {}
  },
  "14.1m": {
   "name": "Two-pass central moments",
   "defaults": {
    "data": [
     1,
     2,
     3,
     4,
     6
    ]
   },
   "help": "",
   "options": {}
  },
  "14.2": {
   "name": "Welch and Levene tests",
   "defaults": {
    "a": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ],
    "b": [
     1,
     4,
     2,
     6,
     5
    ]
   },
   "help": "",
   "options": {}
  },
  "14.2f": {
   "name": "Student, paired t and variance ratio F tests",
   "defaults": {
    "a": [
     1,
     2,
     3,
     5
    ],
    "b": [
     2,
     4,
     5,
     6
    ]
   },
   "help": "",
   "options": {}
  },
  "14.3": {
   "name": "Two-sample KS test",
   "defaults": {
    "a": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ],
    "b": [
     1,
     4,
     2,
     6,
     5
    ]
   },
   "help": "",
   "options": {}
  },
  "14.4": {
   "name": "Contingency chi-square",
   "defaults": {
    "a": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ],
    "b": [
     1,
     4,
     2,
     6,
     5
    ]
   },
   "help": "",
   "options": {}
  },
  "14.4g": {
   "name": "Likelihood ratio G, chi-square and mutual information",
   "defaults": {
    "counts": [
     [
      12,
      4
     ],
     [
      5,
      9
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "14.5": {
   "name": "Pearson correlation",
   "defaults": {
    "a": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ],
    "b": [
     1,
     4,
     2,
     6,
     5
    ]
   },
   "help": "",
   "options": {}
  },
  "14.6": {
   "name": "Spearman and Kendall correlations",
   "defaults": {
    "a": [
     1.0,
     3.0,
     4.0,
     7.0,
     9.0
    ],
    "b": [
     1,
     4,
     2,
     6,
     5
    ]
   },
   "help": "",
   "options": {}
  },
  "14.7": {
   "name": "Maximum empirical quadrant difference",
   "defaults": {
    "a": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "b": [
     [
      1,
      2
     ],
     [
      2,
      3
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "14.7p": {
   "name": "Peacock and Fasano-Franceschini permutation test",
   "defaults": {
    "a": [
     [
      0,
      0
     ],
     [
      1,
      2
     ],
     [
      2,
      1
     ],
     [
      3,
      2
     ]
    ],
    "b": [
     [
      0,
      1
     ],
     [
      1,
      3
     ],
     [
      2,
      2
     ],
     [
      3,
      4
     ]
    ],
    "method": "ff",
    "permutations": 99,
    "seed": 37
   },
   "help": "ff averages maxima across sample origins. peacock uses the full coordinate grid. Ties enter the lower half-plane.",
   "options": {
    "method": [
     "ff",
     "peacock"
    ]
   }
  },
  "14.8": {
   "name": "Savitzky-Golay smoothing",
   "defaults": {
    "a": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "w": 5,
    "p": 2
   },
   "help": "",
   "options": {}
  },
  "14.8d": {
   "name": "Savitzky-Golay differentiation",
   "defaults": {
    "data": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "window": 5,
    "degree": 2,
    "order": 1,
    "dt": 1.0
   },
   "help": "",
   "options": {}
  },
  "15.1": {
   "name": "Gaussian MLE slope and intercept",
   "defaults": {
    "table": "0 1; 1 3; 2 4; 3 7; 4 9"
   },
   "help": "",
   "options": {}
  },
  "15.2": {
   "name": "Slope, intercept, r, p and slope SE",
   "defaults": {
    "table": "0 1; 1 3; 2 4; 3 7; 4 9"
   },
   "help": "",
   "options": {}
  },
  "15.2w": {
   "name": "Weighted line fit, chi-square and covariance",
   "defaults": {
    "table": "0 1;1 2.7;2 5.1;3 6.9;4 9.2;5 10.8",
    "sigma": [
     0.2,
     0.2,
     0.2,
     0.2,
     0.2,
     0.2
    ]
   },
   "help": "",
   "options": {}
  },
  "15.3": {
   "name": "Orthogonal line fit",
   "defaults": {
    "table": "0 1; 1 3; 2 4; 3 7; 4 9"
   },
   "help": "",
   "options": {}
  },
  "15.3e": {
   "name": "Errors in both coordinates",
   "defaults": {
    "table": "0 1;1 2.7;2 5.1;3 6.9;4 9.2;5 10.8",
    "sx": [
     0.1,
     0.1,
     0.1,
     0.1,
     0.1,
     0.1
    ],
    "sy": [
     0.2,
     0.2,
     0.2,
     0.2,
     0.2,
     0.2
    ]
   },
   "help": "",
   "options": {}
  },
  "15.4": {
   "name": "Quadratic least squares",
   "defaults": {
    "table": "0 1; 1 3; 2 4; 3 7; 4 9"
   },
   "help": "",
   "options": {}
  },
  "15.4g": {
   "name": "General linear fit by SVD or normal equations",
   "defaults": {
    "design": [
     [
      1,
      0
     ],
     [
      1,
      1
     ],
     [
      1,
      2
     ],
     [
      1,
      3
     ]
    ],
    "observations": [
     1,
     3,
     4,
     7
    ],
    "method": "svd"
   },
   "help": "",
   "options": {
    "method": [
     "svd",
     "normal"
    ]
   }
  },
  "15.5": {
   "name": "Custom model fit",
   "defaults": {
    "table": "0 1; 1 3; 2 4; 3 7; 4 9",
    "model": "a*exp(b*x)",
    "start": [
     1,
     0.5
    ]
   },
   "help": "Use x and parameters a through f in order. Provide one initial value per parameter.",
   "options": {}
  },
  "15.5l": {
   "name": "Levenberg-Marquardt nonlinear fit",
   "defaults": {
    "table": "0 1;1 2.7;2 5.1;3 6.9;4 9.2;5 10.8",
    "model": "a*exp(b*x)",
    "start": [
     1.0,
     0.5
    ]
   },
   "help": "",
   "options": {}
  },
  "15.6": {
   "name": "Slope interval at 95 percent",
   "defaults": {
    "table": "0 1; 1 3; 2 4; 3 7; 4 9"
   },
   "help": "",
   "options": {}
  },
  "15.6b": {
   "name": "Bootstrap, Monte Carlo and delta chi-square region",
   "defaults": {
    "table": "0 1;1 2.7;2 5.1;3 6.9;4 9.2;5 10.8",
    "sigma": 0.2,
    "n": 500,
    "seed": 42
   },
   "help": "Known equal standard deviation. Outputs 95% slope limits and joint intercept-slope contour.",
   "options": {}
  },
  "15.7": {
   "name": "Theil-Sen regression",
   "defaults": {
    "table": "0 1; 1 3; 2 4; 3 7; 4 9"
   },
   "help": "",
   "options": {}
  },
  "15.7r": {
   "name": "Least absolute deviations and Huber M-estimation",
   "defaults": {
    "table": "0 1;1 2.7;2 5.1;3 6.9;4 9.2;5 10.8",
    "loss": "L1",
    "scale": 1.0
   },
   "help": "",
   "options": {
    "loss": [
     "L1",
     "huber"
    ]
   }
  },
  "16.1": {
   "name": "RK4 endpoint",
   "defaults": {
    "formula": "-y",
    "y0": 1.0,
    "T": 1.0,
    "n": 10
   },
   "help": "Enter the right side of dy/dt using t and y.",
   "options": {}
  },
  "16.2": {
   "name": "RK45 endpoint",
   "defaults": {
    "formula": "-y",
    "y0": 1.0,
    "T": 1.0,
    "n": 10
   },
   "help": "",
   "options": {}
  },
  "16.2c": {
   "name": "Adaptive Cash-Karp 5(4)",
   "defaults": {
    "formulas": [
     "-y"
    ],
    "initial": [
     1.0
    ],
    "T": 1.0,
    "tol": 1e-08
   },
   "help": "Use t and states y,u,v. Local absolute and relative tolerances share one scale.",
   "options": {}
  },
  "16.3": {
   "name": "midpoint endpoint",
   "defaults": {
    "formula": "-y",
    "y0": 1.0,
    "T": 1.0,
    "n": 10
   },
   "help": "",
   "options": {}
  },
  "16.4": {
   "name": "Richardson midpoint endpoint",
   "defaults": {
    "formula": "-y",
    "y0": 1.0,
    "T": 1.0,
    "n": 10
   },
   "help": "",
   "options": {}
  },
  "16.4b": {
   "name": "Bulirsch-Stoer midpoint extrapolation",
   "defaults": {
    "formula": "-y",
    "y0": 1.0,
    "T": 1.0,
    "steps": 4,
    "levels": 4,
    "mode": "polynomial"
   },
   "help": "Use polynomial or rational extrapolation at squared substep zero.",
   "options": {
    "mode": [
     "polynomial",
     "rational"
    ]
   }
  },
  "16.5": {
   "name": "Verlet oscillator",
   "defaults": {
    "q": 1,
    "v": 0,
    "h": 0.1,
    "n": 10
   },
   "help": "",
   "options": {}
  },
  "16.5v": {
   "name": "Stormer-Verlet with user acceleration",
   "defaults": {
    "formula": "-x",
    "x": 1.0,
    "v": 0.0,
    "h": 0.01,
    "steps": 100
   },
   "help": "",
   "options": {}
  },
  "16.6": {
   "name": "Radau endpoint",
   "defaults": {
    "formula": "-y",
    "y0": 1.0,
    "T": 1.0,
    "n": 10
   },
   "help": "",
   "options": {}
  },
  "16.6r": {
   "name": "Rosenbrock-Euler for stiff systems",
   "defaults": {
    "formulas": [
     "-100*y+u",
     "-u"
    ],
    "initial": [
     1.0,
     1.0
    ],
    "T": 1.0,
    "steps": 100
   },
   "help": "Linearly implicit first-order Rosenbrock. Variables t,y,u,v.",
   "options": {}
  },
  "16.7": {
   "name": "BDF endpoint",
   "defaults": {
    "formula": "-y",
    "y0": 1.0,
    "T": 1.0,
    "n": 10
   },
   "help": "",
   "options": {}
  },
  "16.7a": {
   "name": "Adams-Bashforth-Moulton PECE and RK4",
   "defaults": {
    "formulas": [
     "-y"
    ],
    "initial": [
     1.0
    ],
    "T": 1.0,
    "steps": 32,
    "method": "abm"
   },
   "help": "Use abm or rk4 with t,y,u,v. RK4 seeds three steps.",
   "options": {
    "method": [
     "abm",
     "rk4"
    ]
   }
  },
  "17.1": {
   "name": "Initial slope for u double prime = u",
   "defaults": {
    "target": 1.0
   },
   "help": "",
   "options": {}
  },
  "17.2": {
   "name": "Matching slopes at half interval",
   "defaults": {
    "target": 1.0
   },
   "help": "",
   "options": {}
  },
  "17.3": {
   "name": "Relaxation for sine forcing",
   "defaults": {
    "n": 16,
    "sweeps": 500
   },
   "help": "",
   "options": {}
  },
  "17.3r": {
   "name": "Block Newton relaxation and shooting",
   "defaults": {
    "formula": "y",
    "endpoints": [
     0.0,
     1.0
    ],
    "n": 24,
    "method": "relax",
    "match": 0.5
   },
   "help": "Solve y double prime = f(t,y,v) on [0,1]. Choose relax, shoot or match.",
   "options": {
    "method": [
     "relax",
     "shoot",
     "match"
    ]
   }
  },
  "17.4": {
   "name": "Prolate spheroidal harmonic and derivative",
   "defaults": {
    "m": 0,
    "n": 2,
    "c": 1,
    "t": 0.3
   },
   "help": "",
   "options": {}
  },
  "17.4e": {
   "name": "Spheroidal eigenvalue and unknown BVP parameter",
   "defaults": {
    "m": 0,
    "n": 2,
    "c": 1.0,
    "mode": "prolate"
   },
   "help": "prolate or oblate returns the characteristic value. string solves a unit vibrating string with unknown frequency.",
   "options": {
    "mode": [
     "prolate",
     "oblate",
     "string"
    ]
   }
  },
  "17.5": {
   "name": "Adaptive boundary mesh",
   "defaults": {
    "k": 10
   },
   "help": "",
   "options": {}
  },
  "17.5m": {
   "name": "Gradient equidistribution of mesh points",
   "defaults": {
    "table": "0 1;1 2.7;2 5.1;3 6.9;4 9.2;5 10.8",
    "n": 16
   },
   "help": "",
   "options": {}
  },
  "17.6": {
   "name": "Internal Dirichlet node, piecewise linear solution",
   "defaults": {
    "n": 10,
    "t": 0.4,
    "u": 1
   },
   "help": "",
   "options": {}
  },
  "17.6i": {
   "name": "Internal boundary on a forced interval",
   "defaults": {
    "formula": "sin(pi*x)",
    "ends": [
     0.0,
     0.0
    ],
    "node": 0.5,
    "value": 1.0,
    "n": 16
   },
   "help": "Solve minus u double prime = f on each side of a prescribed interior value.",
   "options": {}
  },
  "17.6s": {
   "name": "Regular singular radial equation by series start",
   "defaults": {
    "epsilon": 1e-05,
    "end": 1.0,
    "k": 1.0
   },
   "help": "Unit central value, y double prime + 2 y prime / x + k squared y = 0.",
   "options": {}
  },
  "18.1": {
   "name": "Fredholm midpoint",
   "defaults": {
    "n": 10
   },
   "help": "",
   "options": {}
  },
  "18.1n": {
   "name": "Nystrom, Volterra and singularity subtraction",
   "defaults": {
    "kernel": "x*y",
    "formula": "1+x",
    "factor": 0.2,
    "n": 12,
    "method": "fredholm",
    "bounds": [
     0.0,
     1.0
    ]
   },
   "help": "u = f + factor integral K u. fredholm uses Gaussian nodes, volterra uses trapezoids, singular divides by sqrt(abs(x-y)).",
   "options": {
    "method": [
     "fredholm",
     "volterra",
     "singular"
    ]
   }
  },
  "18.2": {
   "name": "Volterra midpoint",
   "defaults": {
    "n": 10
   },
   "help": "",
   "options": {}
  },
  "18.3": {
   "name": "Weak singularity product integration",
   "defaults": {
    "n": 10
   },
   "help": "",
   "options": {}
  },
  "18.4": {
   "name": "Gaussian prior posterior mean",
   "defaults": {
    "A": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "b": [
     1.0,
     2.0
    ],
    "prior": [
     1,
     1
    ]
   },
   "help": "",
   "options": {}
  },
  "18.4c": {
   "name": "Gaussian MAP with covariance matrices",
   "defaults": {
    "matrix": [
     [
      4.0,
      1.0,
      0.0
     ],
     [
      1.0,
      4.0,
      1.0
     ],
     [
      0.0,
      1.0,
      4.0
     ]
    ],
    "data": [
     1.0,
     2.0,
     3.0
    ],
    "prior": [
     0,
     0,
     0
    ],
    "noise": [
     [
      1.0,
      0.0,
      0.0
     ],
     [
      0.0,
      1.0,
      0.0
     ],
     [
      0.0,
      0.0,
      1.0
     ]
    ],
    "covariance": [
     [
      1.0,
      0.0,
      0.0
     ],
     [
      0.0,
      1.0,
      0.0
     ],
     [
      0.0,
      0.0,
      1.0
     ]
    ]
   },
   "help": "",
   "options": {}
  },
  "18.5": {
   "name": "Tikhonov solution",
   "defaults": {
    "A": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "b": [
     1.0,
     2.0
    ],
    "r": 0.1
   },
   "help": "",
   "options": {}
  },
  "18.5t": {
   "name": "General Tikhonov and truncated SVD",
   "defaults": {
    "matrix": [
     [
      4.0,
      1.0,
      0.0
     ],
     [
      1.0,
      4.0,
      1.0
     ],
     [
      0.0,
      1.0,
      4.0
     ]
    ],
    "data": [
     1.0,
     2.0,
     3.0
    ],
    "penalty": [
     [
      1,
      -1,
      0
     ],
     [
      0,
      1,
      -1
     ]
    ],
    "weight": 0.1,
    "rank": 2
   },
   "help": "",
   "options": {}
  },
  "18.6": {
   "name": "Backus-Gilbert weights",
   "defaults": {
    "A": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "t": 0.3,
    "r": 0.01
   },
   "help": "",
   "options": {}
  },
  "18.6c": {
   "name": "Backus-Gilbert with correlated noise",
   "defaults": {
    "matrix": [
     [
      4.0,
      1.0,
      0.0
     ],
     [
      1.0,
      4.0,
      1.0
     ],
     [
      0.0,
      1.0,
      4.0
     ]
    ],
    "noise": [
     [
      1.0,
      0.0,
      0.0
     ],
     [
      0.0,
      1.0,
      0.0
     ],
     [
      0.0,
      0.0,
      1.0
     ]
    ],
    "target": 0.5,
    "weight": 0.1
   },
   "help": "",
   "options": {}
  },
  "18.7": {
   "name": "Entropy regularization for flattened pixels",
   "defaults": {
    "A": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "b": [
     1.0,
     2.0
    ],
    "r": 0.1
   },
   "help": "",
   "options": {}
  },
  "18.7m": {
   "name": "Maximum entropy image deconvolution",
   "defaults": {
    "data": [
     [
      0.1,
      0.2,
      0.1
     ],
     [
      0.2,
      0.6,
      0.2
     ],
     [
      0.1,
      0.2,
      0.1
     ]
    ],
    "psf": [
     [
      0,
      0.1,
      0
     ],
     [
      0.1,
      0.6,
      0.1
     ],
     [
      0,
      0.1,
      0
     ]
    ],
    "prior": 0.1,
    "sigma": 0.05,
    "alpha": 0.3
   },
   "help": "Positive intensities and odd PSF dimensions. The prior may be a scalar or an image.",
   "options": {}
  },
  "19.1": {
   "name": "Periodic upwind",
   "defaults": {
    "a": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "r": 0.2,
    "n": 5
   },
   "help": "",
   "options": {}
  },
  "19.1f": {
   "name": "Periodic Lax-Wendroff, upwind and TVD flux correction",
   "defaults": {
    "u": [
     0.0,
     0.0,
     1.0,
     1.0,
     0.0,
     0.0
    ],
    "courant": 0.5,
    "steps": 3,
    "method": "tvd"
   },
   "help": "Use tvd (minmod limiter), upwind or lax. Absolute Courant number at most one.",
   "options": {
    "method": [
     "tvd",
     "upwind",
     "lax"
    ]
   }
  },
  "19.2": {
   "name": "Heat equation",
   "defaults": {
    "a": [
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1,
     0,
     1,
     2,
     1,
     0,
     -1,
     -2,
     -1
    ],
    "r": 0.2,
    "n": 5
   },
   "help": "",
   "options": {}
  },
  "19.2c": {
   "name": "Explicit, implicit and Crank-Nicolson diffusion",
   "defaults": {
    "u": [
     0.0,
     1.0,
     2.0,
     1.0,
     0.0
    ],
    "ratio": 0.3,
    "steps": 3,
    "method": "cn"
   },
   "help": "Fixed endpoints. ratio = diffusivity times dt divided by dx squared. Use explicit, implicit or cn.",
   "options": {
    "method": [
     "cn",
     "implicit",
     "explicit"
    ]
   }
  },
  "19.3": {
   "name": "Heat equation 2D",
   "defaults": {
    "a": [
     [
      4.0,
      1.0
     ],
     [
      1.0,
      3.0
     ]
    ],
    "r": 0.2,
    "n": 5
   },
   "help": "",
   "options": {}
  },
  "19.3a": {
   "name": "Alternating directions and operator splitting",
   "defaults": {
    "interior": [
     [
      1.0,
      2.0,
      1.0
     ],
     [
      2.0,
      4.0,
      2.0
     ],
     [
      1.0,
      2.0,
      1.0
     ]
    ],
    "rx": 0.1,
    "ry": 0.1,
    "steps": 4,
    "method": "adi"
   },
   "help": "Zero boundaries. Enter interior only. Select adi or split.",
   "options": {
    "method": [
     "adi",
     "split"
    ]
   }
  },
  "19.4": {
   "name": "Discrete sine Poisson solver",
   "defaults": {
    "n": 16
   },
   "help": "",
   "options": {}
  },
  "19.4f": {
   "name": "Fourier analysis and cyclic reduction",
   "defaults": {
    "rhs": [
     [
      1.0,
      2.0,
      1.0
     ],
     [
      2.0,
      4.0,
      2.0
     ],
     [
      1.0,
      2.0,
      1.0
     ]
    ],
    "dx": 0.25,
    "dy": 0.25
   },
   "help": "Solve minus Laplacian on a rectangular interior with homogeneous Dirichlet data.",
   "options": {}
  },
  "19.5": {
   "name": "Red-black Poisson solver",
   "defaults": {
    "n": 16,
    "sweeps": 500
   },
   "help": "",
   "options": {}
  },
  "19.5s": {
   "name": "Jacobi, Gauss-Seidel and red-black SOR",
   "defaults": {
    "rhs": [
     [
      1.0,
      2.0,
      1.0
     ],
     [
      2.0,
      4.0,
      2.0
     ],
     [
      1.0,
      2.0,
      1.0
     ]
    ],
    "h": 0.25,
    "omega": 1.25,
    "method": "sor",
    "tol": 1e-10
   },
   "help": "Interior data, zero boundary, minus Laplacian. Methods jacobi, gs, sor.",
   "options": {
    "method": [
     "sor",
     "gs",
     "jacobi"
    ]
   }
  },
  "19.6": {
   "name": "Poisson V cycles",
   "defaults": {
    "n": 16,
    "cycles": 12
   },
   "help": "",
   "options": {}
  },
  "19.6f": {
   "name": "Full multigrid and two-dimensional V cycles",
   "defaults": {
    "n": 16,
    "cycles": 4,
    "formula": "2*pi^2*sin(pi*x)*sin(pi*y)",
    "mode": "fmg"
   },
   "help": "Unit square, zero boundary, power-of-two mesh. fmg or v.",
   "options": {
    "mode": [
     "fmg",
     "v"
    ]
   }
  },
  "20.1": {
   "name": "Floating point epsilon",
   "defaults": {
    "dtype": "float64"
   },
   "help": "",
   "options": {
    "dtype": [
     "float64",
     "float32",
     "float16"
    ]
   }
  },
  "20.1m": {
   "name": "Machine arithmetic diagnostics",
   "defaults": {},
   "help": "",
   "options": {}
  },
  "20.2": {
   "name": "Gray encoding",
   "defaults": {
    "n": 12
   },
   "help": "",
   "options": {}
  },
  "20.2d": {
   "name": "Gray decoding and sequence",
   "defaults": {
    "code": 10,
    "bits": 4
   },
   "help": "",
   "options": {}
  },
  "20.3": {
   "name": "CRC32 and Adler32",
   "defaults": {
    "text": "sample"
   },
   "help": "",
   "options": {}
  },
  "20.3c": {
   "name": "CRC-16 CCITT-FALSE, CRC-32 and checksum",
   "defaults": {
    "text": "123456789"
   },
   "help": "",
   "options": {}
  },
  "20.4": {
   "name": "Huffman encoding",
   "defaults": {
    "text": "banana"
   },
   "help": "",
   "options": {}
  },
  "20.4d": {
   "name": "Huffman prefix decoding",
   "defaults": {
    "bits": "10011",
    "codes": {
     "a": "0",
     "b": "10",
     "c": "11"
    }
   },
   "help": "",
   "options": {}
  },
  "20.5": {
   "name": "Arithmetic encoding",
   "defaults": {
    "text": "banana"
   },
   "help": "",
   "options": {}
  },
  "20.5d": {
   "name": "Exact arithmetic decoding",
   "defaults": {
    "value": "1/2",
    "frequencies": {
     "a": 3,
     "b": 1,
     "n": 2
    }
   },
   "help": "",
   "options": {}
  },
  "20.6": {
   "name": "Decimal square root",
   "defaults": {
    "t": "2",
    "digits": 50
   },
   "help": "",
   "options": {}
  },
  "20.6f": {
   "name": "Arbitrary precision arithmetic and FFT digit product",
   "defaults": {
    "left": "12345678901234567890",
    "right": "9876543210",
    "digits": 60
   },
   "help": "Signed decimal integer strings. Save large outputs as text to preserve all digits.",
   "options": {}
  },
  "21.1": {
   "name": "Curve",
   "defaults": {
    "formula": "sin(x)",
    "a": -3.0,
    "b": 3.0,
    "n": 81
   },
   "help": "Enter f(x). Set the interval and number of samples.",
   "options": {}
  },
  "21.2": {
   "name": "Surface",
   "defaults": {
    "formula": "sin(x)*cos(y)",
    "a": -3.0,
    "b": 3.0,
    "n": 81
   },
   "help": "Enter f(x,y). Both axes use the same interval. Start with 41 to 81 samples per axis.",
   "options": {}
  },
  "21.3": {
   "name": "Scatter",
   "defaults": {
    "table": "0 1; 1 3; 2 4; 3 7; 4 9"
   },
   "help": "",
   "options": {}
  },
  "21.4": {
   "name": "Spline",
   "defaults": {
    "table": "0 1; 1 3; 2 4; 3 7; 4 9"
   },
   "help": "Use at least two points with distinct x coordinates.",
   "options": {}
  },
  "21.5": {
   "name": "Cloud",
   "defaults": {
    "table": "0 0 1;1 2 3;2 1 2;3 2 5"
   },
   "help": "Supply three numeric columns for the point cloud.",
   "options": {}
  }
 }
};
