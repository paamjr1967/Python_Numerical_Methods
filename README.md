# Python_Numerical_Methods

**Version 1.0.0 • MIT • English user guide**

A desktop and terminal laboratory for numerical methods. The 20 numerical groups and the graph menu contain 168 runnable entries. Some entries combine several operations or demonstrate one model. They are not a line-by-line port or a full reproduction of every algorithm in Numerical Recipes.

[Method reference and example inputs](Methods.md)

## 1. Install and start

Extract the ZIP first. Open a terminal in the folder containing pnm.py. Use Python 3.12 with Tk. On Windows, run the following in PowerShell or double-click Start_Windows.cmd. The initial installation requires internet access.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe pnm.py --gui
```

On Linux or macOS, use python3.12 -m venv .venv and replace the Windows interpreter path above with .venv/bin/python. Install Tk separately if python -m tkinter does not work. The tested environment is Windows, Python 3.12.14, Tk 8.6.12. Commands below use python for the environment interpreter.

## 2. Run a calculation

Select a group and a method. Change any default, then choose **Run**. **Run and save** repeats the calculation and writes JSON for results or PNG for plots. **Reset example** restores the selected defaults. Switching methods resets the fields. Use **Copy result** before switching. Vectors and matrices use JSON, e.g. [1,2] or [[4,1],[1,3]]. The banded solver uses upper, main and lower diagonals in three padded rows.

* **9.3f** finds a zero of cos(x)-x between 0 and 1. Expect 0.7390851332. Supply a continuous function and a sign-changing interval.
* **4.1f** integrates exp(x) from 0 to 1. Choose simpson with even n, trapezoid with positive n or romberg with a power of two. The exact value is e minus one.
* **16.1** integrates dy/dt = -y from 0 to T. Enter the right side alone. With y0=1, T=1 and n=40, expect about 0.36787944.
* **15.5** fits a model such as a*exp(b*x). Supply an initial parameter vector [1,0.5]. Coefficients follow alphabetical order from a through f. Check the residuals and starting values before interpreting a fit.

## 3. Paste a table

Copy numeric cells without headers using Ctrl+C. In the **table** box press Ctrl+A, then Ctrl+V. Use one row per line. Tab-separated columns accept decimal commas. With spaces or commas as delimiters, use decimal points. Example for **3.3t** and **21.4**:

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

The smoke check executes every default once. Unit tests cover selected reference values, input handling and plots. Some routines assume positive definite matrices, uniform spacing or well-conditioned data. A numerical answer alone does not guarantee convergence. Check domain, resolution, residual and sensitivity. Examples in groups 17 to 19 use specific kernels, boundary conditions and grids. The hash-based sequence in 7.5 is an illustrative substitute for a cipher-based generator. The row-column transform in 12.6 operates in memory.

## 6. Updating GitHub

For an empty repository, open https://github.com/paamjr1967/Python_Numerical_Methods and choose **uploading an existing file**. Select the source files, README.md, Licence.txt, requirements.txt and launcher together, then commit to main. Do not upload the virtual environment, caches or manuscript. For later updates clone the repository, change the files, run the checks and use:

```text
git pull --ff-only
git status
git add -u
git commit -m "Update numerical methods and tests"
git push origin main
```

Add any new files explicitly with git add followed by their names. Tag the verified initial version once with git tag v1.0.0 and git push origin v1.0.0. Use a new version number for subsequent releases.

The chapter sequence follows Press, Teukolsky, Vetterling and Flannery, Numerical Recipes, second edition. This package contains independently written examples and calls to NumPy, SciPy, Matplotlib and PyWavelets. No legacy source is distributed.

