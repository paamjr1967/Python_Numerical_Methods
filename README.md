# Python_Numerical_Methods

**Version 1.1.0 · MIT · Advanced scientific calculator**

[Open the calculator](https://paamjr1967.github.io/Python_Numerical_Methods/) · [Android and iPhone guide](Mobile.md) · [Methods and examples](Methods.md)

This Python calculator offers 287 entries across 20 numerical groups and a graph menu. Version 1.1.0 adds 119 entries to 1.0.0. The same calculation registry runs in the desktop app, the terminal and a WebAssembly browser worker. Each of the 152 numbered computational topics has a menu entry. Some entries expose several variants, and some specialise in a particular model. The count measures menu entries, not distinct algorithms.

### What changed

The new entries include pivoted Crout LU, rational interpolation, adaptive quadrature, Remez exchange, VEGAS and MISER, derivative-based optimisation, implicit QL and QR, a file-backed FFT, Burg prediction, bootstrap intervals, Cash–Karp, block relaxation, singular integral equations, full multigrid and multiprecision multiplication. The browser adds touch input, editable tables and a mathematical keypad.

### Number display

Use **Number format** and **Decimal places** in the desktop or mobile app. Select standard, fixed, scientific or engineering. Fixed and exponential modes accept 0 to 15 decimal places. Engineering uses exponents divisible by three. Formatting only changes displayed values. Saving a numerical record preserves the original result. Exact text, including multiprecision strings, is left unchanged.

~~~text
python pnm.py 9.3f --format engineering --places 5
~~~

The displayed value is 739.08513e-03. The standard terminal mode prints JSON. Use --out for the full record regardless of display format.

## 1. Install and start

Extract the ZIP first. Open a terminal in the folder containing pnm.py. Use Python 3.12 with Tk. On Windows, run the following in PowerShell or double-click Start_Windows.cmd. The initial installation requires internet access.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe pnm.py --gui
```

On Linux or macOS, use python3.12 -m venv .venv and replace the Windows interpreter path above with .venv/bin/python. Install Tk separately if python -m tkinter does not work. The tested environment is Windows, Python 3.12.14, Tk 8.6.12. Version 1.1.0 adds PyCryptodome for the block-cipher sequence demonstration. Install the current requirements after an upgrade. Commands below use python for the environment interpreter.

## 2. Run a calculation

Select a group and a method. Change any default, then choose **Run**. **Run and save** repeats the calculation and writes JSON for results or PNG for plots. **Reset example** restores the selected defaults. Switching methods resets the fields. Use **Copy result** before switching. Vectors and matrices use JSON, e.g. [1,2] or [[4,1],[1,3]]. The banded solver uses upper, main and lower diagonals in three padded rows.

* **9.3f** finds a zero of cos(x)-x between 0 and 1. Expect 0.7390851332. Supply a continuous function and a sign-changing interval.
* **4.1f** integrates exp(x) from 0 to 1. Choose simpson with even n, trapezoid with positive n or romberg with a power of two. The exact value is e minus one.
* **16.1** integrates dy/dt = -y from 0 to T. Enter the right side alone. With y0=1, T=1 and n=40, expect about 0.36787944.
* **15.5** fits a model such as a*exp(b*x). Supply an initial parameter vector [1,0.5]. Coefficients follow alphabetical order from a through f. Check the residuals and starting values before interpreting a fit.

## 3. Paste a table

On the desktop, click **Table editor** for point tables, vectors or matrices. Select one field, edit the cells and click **Apply to field**. Apply before changing fields. Reopen the editor for the next field. Alternatively, paste directly in the main window. Copy numeric cells without headers using Ctrl+C. In the **table** box press Ctrl+A, then Ctrl+V. Use one row per line. Tab-separated columns accept decimal commas. With spaces or commas as delimiters, use decimal points. Example for **3.3t** and **21.4**:

```text
0	0
1	1
2	4
3	9
```

Set t to 1.5 in 3.3t. The interpolated value is 2.25. Duplicate abscissae are rejected. Method 4.2t follows the original row order. Use three columns x, y, z for **21.5**.

## 4. Edit a formula and plot

Select **21.1**, then **Equation editor**. Select an existing term and press a template button to enclose it in a fraction, root, power or function. Edit the denominator or exponent directly. Check the typeset preview and choose **Apply to method**, then **Run**. **Save PNG** exports the equation. Without a formula or model field, the editor copies the expression to the clipboard. This is a scalar expression editor. It does not import Word equations or perform symbolic algebra.

* For a 2D plot try sin(x)/(1+x^2). For a 3D surface select **21.2** and enter sin(x)*cos(y). Drag the plot to rotate it. The interval [a,b] applies to both axes. Use 2 to 501 samples per axis. **21.3** shows points, **21.4** adds a cubic spline and **21.5** displays a 3D point cloud.
* Use explicit multiplication, parentheses, +, -, *, /, %, ^ or **. Constants are pi and e. Allowed functions are sin, cos, tan, asin, acos, atan, sinh, cosh, tanh, exp, log, ln, log10, log2, sqrt, abs and erf. Angles are in radians. Enter only the right side. Use x for scalar formulas, x and y for surfaces, t and y for initial values. Domain errors require a different expression or interval.

## 5. Terminal and verification

```text
python pnm.py
python pnm.py --list
python pnm.py 9.3f --out root.json
python pnm.py 21.2 --out surface.png
python pnm.py 4.1f --input case.json --out integral.json
python pnm.py --check
python -m unittest -v
```

For case.json use {"formula":"exp(x)","n":64,"rule":"simpson","a":0,"b":1}. Only the input object is required. To replay a saved result, extract its inputs object. In the terminal menu enter the group, then the full ID. Press Enter for each default. Finish pasted tables with a blank line.

The smoke check executes every default once. Unit tests cover selected reference values, input handling and plots. Some routines assume positive definite matrices, uniform spacing or well-conditioned data. A numerical answer alone does not guarantee convergence. Check domain, resolution, residual and sensitivity. Examples in groups 17 to 19 use specific kernels, boundary conditions and grids. For cipher-based simulation use 7.5c. The older 7.5 remains a hash example. For a four-step transform with a temporary file use 12.6d. The original 12.6 uses row and column transforms. Browser files use virtual storage.

## 6. Updating GitHub

Clone the current repository once. For subsequent updates, start in a clean checkout and pull before editing.

~~~text
git clone https://github.com/paamjr1967/Python_Numerical_Methods.git
cd Python_Numerical_Methods
git pull --ff-only
~~~

After editing the registry, regenerate the catalog and run the checks. Use the Python environment described above.

~~~text
python catalog.py
python pnm.py --check
python -m unittest -v
git status
git add -u
git diff --cached --stat
git commit -m "Update calculator, methods and documentation"
git push origin main
~~~

Stage new source files individually. Keep private data, virtual environments and caches out of the commit. The root index.html is the GitHub Pages entry point. After a successful deployment, reload the page and verify a calculation. For a local browser test run python -m http.server 8000 --bind 127.0.0.1 from the repository folder and open http://127.0.0.1:8000/. Opening the HTML directly from a file manager does not provide an HTTP origin for the worker.

## 7. Scope of verification

The desktop reference environment uses the versions pinned in requirements.txt. The web worker uses Pyodide 314.0.8, including the NumPy, SciPy, Matplotlib, PyWavelets and PyCryptodome builds supplied for that runtime. The same tests can be run in a WebAssembly harness. Browser startup, memory limits and plot handling depend on the device. Scientific results should be checked independently before use.

The chapter sequence follows Press, Teukolsky, Vetterling and Flannery, Numerical Recipes, second edition. This package contains independently written examples and calls to NumPy, SciPy, Matplotlib and PyWavelets. No legacy source is distributed.


