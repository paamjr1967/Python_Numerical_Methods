"""Regenerate the web menu and the English reference after a registry change."""

import json, re
from pathlib import Path
from pnm import chapters, registry, items

root = Path(__file__).parent
choices = {
    "2.7a": "pcg gmres bicgstab sor",
    "2.10a": "givens householder mgs",
    "3.6c": "linear cubic",
    "4.1f": "simpson trapezoid romberg",
    "4.2a": "simpson trapezoid romberg",
    "4.4m": "infinite left right",
    "4.5g": "legendre laguerre hermite chebyshev",
    "7.5c": "AES DES",
    "7.8v": "vegas miser plain",
    "9.1s": "safe scan newton bisect secant ridder false brentq",
    "9.5l": "laguerre bairstow",
    "9.7g": "line newton broyden trust",
    "10.3d": "dbrent golden parabolic brent",
    "10.6g": "DFP BFGS FR PR Nelder-Mead Powell",
    "11.3q": "QL QR",
    "12.2r": "fft dft",
    "13.4w": "hann hamming boxcar blackman",
    "13.10m": "db2 haar db3 sym2",
    "14.7p": "ff peacock",
    "15.4g": "svd normal",
    "15.7r": "L1 huber",
    "16.4b": "polynomial rational",
    "16.7a": "abm rk4",
    "17.3r": "relax shoot match",
    "17.4e": "prolate oblate string",
    "18.1n": "fredholm volterra singular",
    "19.1f": "tvd upwind lax",
    "19.2c": "cn implicit explicit",
    "19.3a": "adi split",
    "19.5s": "sor gs jacobi",
    "19.6f": "fmg v",
    "20.1": "float64 float32 float16",
}
hints = {
    "1.1c": "Type or tap a formula. Use * to multiply. Angles in radians.",
    "2.3": "Enter a square matrix A and a right-hand vector b of matching length.",
    "2.4": "Three rows store the padded upper, main and lower diagonals.",
    "3.3t": "Enter distinct x values and the target t. The spline uses not-a-knot endpoints.",
    "4.1f": "Enter f(x), the limits and the interval count. Simpson requires an even n. Romberg requires a power of two.",
    "9.3f": "Choose a continuous function with opposite signs at a and b.",
    "15.5": "Use x and parameters a through f in order. Provide one initial value per parameter.",
    "21.1": "Enter f(x). Set the interval and number of samples.",
    "21.2": "Enter f(x,y). Both axes use the same interval. Start with 41 to 81 samples per axis.",
    "21.4": "Use at least two points with distinct x coordinates.",
    "21.5": "Supply three numeric columns for the point cloud.",
    "16.1": "Enter the right side of dy/dt using t and y.",
    "20.6f": "Signed decimal integer strings. Save large outputs as text to preserve all digits.",
}


def sort_key(k):
    i, j, s = re.fullmatch(r"(\d+)\.(\d+)(.*)", k).groups()
    return int(i), int(j), s


def build():
    methods = {}
    for k in sorted(registry, key=sort_key):
        name, f, defaults = registry[k]
        opts = {}
        if k in choices:
            vals = choices[k].split()
            field = next(
                t for t, v in defaults.items() if isinstance(v, str) and v in vals
            )
            opts[field] = vals
        help = hints.get(k, (f.__doc__ or "") if k in items else "")
        methods[k] = dict(name=name, defaults=defaults, help=help, options=opts)
    (root / "catalog.js").write_text(
        "const catalog = "
        + json.dumps(
            dict(chapters=chapters, methods=methods), ensure_ascii=False, indent=1
        )
        + ";\n",
        encoding="utf8",
    )
    with (root / "Methods.md").open("w", encoding="utf8") as out:
        print(
            "# Numerical methods reference · 1.1.0\n\n[Open calculator](https://paamjr1967.github.io/Python_Numerical_Methods/) · [User guide](README.md) · [Phone guide](Mobile.md)\n\nThe first 20 groups cover 152 numbered non-introductory sections. A suffix identifies an additional workflow. A single entry can implement multiple variants. Every JSON example is an input file for the terminal. Select a listed option on a phone or type its exact spelling on the desktop. Numeric vectors use one column in the browser.\n",
            file=out,
        )
        print(
            "## Finding related variants\n\nThe same routine may cover more than one section. The following cross-references complement the numbered entries.\n",
            file=out,
        )
        for line in [
            "2.8a also returns the Newton coefficients for 3.5.",
            "4.2a includes iterative Romberg for 4.3.",
            "5.8c and 5.9c cover differentiation, integration and conversion for 5.9–5.10.",
            "6.6v includes the variable-order Bessel functions for 6.5–6.7.",
            "7.8v also handles plain integration for 7.6.",
            "9.1s handles scalar variants in 9.1–9.4. Use 9.7g for 9.6 and 9.7.",
            "10.3d covers 10.1–10.3 and 10.6g covers 10.4–10.7.",
            "12.2r and 12.5t provide inverse transforms. 13.6b includes the Burg all-pole estimate for 13.7.",
            "15.2w covers weighted maximum likelihood in 15.1.",
            "16.7a also integrates systems by RK4. 17.3r offers both shooting variants.",
            "18.1n covers the Volterra and singular variants in 18.2 and 18.3.",
        ]:
            print("- " + line, file=out)
        for i, c in enumerate(chapters, 1):
            print(f"\n## {i}. {c}\n", file=out)
            for k, d in methods.items():
                if int(k.split(".")[0]) != i:
                    continue
                print(f"### {k} · {d['name']}\n", file=out)
                if d["help"]:
                    print(d["help"] + "\n", file=out)
                for field, opts in d["options"].items():
                    print(
                        "Options for " + field + " include " + ", ".join(opts) + ".\n",
                        file=out,
                    )
                print(
                    "~~~json\n"
                    + json.dumps(d["defaults"], ensure_ascii=False)
                    + "\n~~~\n",
                    file=out,
                )
    return methods


if __name__ == "__main__":
    build()
