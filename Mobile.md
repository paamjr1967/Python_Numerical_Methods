# Advanced calculator for Android and iPhone

[Open the calculator](https://paamjr1967.github.io/Python_Numerical_Methods/) · [Method reference](Methods.md) · [Desktop and terminal guide](README.md)

## Open the web app

Use a current WebAssembly-capable browser, such as Chrome on Android or Safari on iPhone. Start on Wi-Fi. The first launch downloads Python and scientific libraries from jsDelivr. Wait for **Ready**. The code runs locally in a browser worker. The page does not submit your formulas or point tables to a calculation server. Internet access is needed to load the application. This version does not include a native store app or guarantee offline access.

On iPhone, choose **Share → Add to Home Screen**. On Android, open the Chrome menu and choose **Add to Home screen**. If the browser offers several actions, a shortcut is sufficient.

## Try a calculation

1. Select **Calculator**. The starting expression is sqrt(3^2+4^2). Tap **Calculate**. The answer is 5.
2. Tap **AC** to clear the expression. Use the keypad or type sin(pi/2)+x^2. Set x to 3. The answer is 10. Use radians and explicit multiplication such as 2*x.
3. Use the shortcuts or enter an ID, method name or keyword. The drop-down below the search field lists matching entries. Switching methods resets parameter fields. Save the result first if you need it.
4. The equation preview follows the most recently edited expression. A syntax preview cannot check the domain of every numerical sample. For example, ln(x) requires x greater than zero.

## Edit individual values

- A numeric field accepts 3.25 or 3,25. Tap **±** while editing a number to toggle its sign. Tap **×10ⁿ** to insert e, then use **±** and enter an exponent. For example, 2.5e-3 means 0.0025. **Next** advances through the numeric cells.
- Use **Reset** to restore the supplied example. Red outlines identify invalid cells. A missing value is different from zero.
- For a system of equations, use a JSON list of strings such as ["-y+u","-u"]. Multi-dimensional tensors deeper than a matrix, character maps and empty lists use JSON. Use decimal points inside JSON and quotes around strings.

## Edit a point table

Choose **Table** (3.3t). Replace the example with the four pairs below. The first column is x and the second is y. Set t to 1.5. The cubic spline gives 2.25.

~~~text
0	0
1	1
2	4
3	9
~~~

Use **+ Row** or **− Row** to change the last row. **Paste** opens a box for spreadsheet data. Copy cells without the column names, touch and hold the box, choose Paste, then **Use pasted data**. Tab-separated columns accept decimal commas. With commas as column separators, use decimal points. Pasting a block into a cell replaces the whole table. The abscissae for interpolation must be distinct.

Choose **Matrix** (2.3) to edit A and b. With A = [[4,1],[1,3]] and b = [1,2], the result is [1/11,7/11]. Add a row and column together to enlarge a square matrix, then add a matching row to b. Swipe horizontally for wide matrices.

## Format and export

Choose **Number format** and a decimal count from 0 to 15. Changing the display of a finished calculation does not rerun the solver.

| Format | Example for 12345.6789 with three places |
| --- | --- |
| Standard | 12345.6789 |
| Fixed | 12345.679 |
| Scientific | 1.235e+04 |
| Engineering | 12.346e+03 |

Engineering exponents are multiples of three. Standard uses the original numeric representation. **Copy result** copies displayed text. **Save** downloads the original JSON record at the precision returned by the method. Numbers encoded as strings in the multiprecision tools remain exact text. Plot labels keep their own axis formatting.

## Graphs and troubleshooting

Choose **2D** for a curve or **3D** for a sampled surface. For a 3D example use sin(x)*cos(y) with 41 samples per axis. Menu 21 also offers point clouds and spline plots. The mobile result is a PNG. Use Save or touch and hold the image. The desktop version supports interactive rotation.

Use small meshes and short samples on a phone. Some solvers allocate dense matrices. Browser memory and tab lifetimes depend on the device. If processing stalls, tap **Restart Python**, wait for Ready and reduce the problem size. If the page was closed, reopen it and enter the inputs again. Desktop file storage in entry 12.6d corresponds to a temporary virtual filesystem on mobile.
