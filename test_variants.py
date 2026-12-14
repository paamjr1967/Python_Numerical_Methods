"""Accuracy, consistency and interface tests for the additional entries."""

import unittest, math, json
import numpy as np
from numpy.testing import assert_allclose as close
from scipy import special as sp
import variants as v
import pnm
from display import number, present


class Additional(unittest.TestCase):
    def value(self, k, **d):
        return json.loads(pnm.run(k, d))["result"]

    def test_section_coverage(self):
        for i, n in enumerate(
            [2, 11, 6, 6, 14, 12, 8, 6, 7, 9, 7, 6, 11, 8, 7, 7, 6, 7, 6, 6], 1
        ):
            for j in range(1, n + 1):
                self.assertIn(f"{i}.{j}", pnm.registry)

    def test_formats(self):
        self.assertEqual(number(12345.6789, "fixed", 2), "12345.68")
        self.assertEqual(number(12345.6789, "engineering", 3), "12.346e+03")
        self.assertEqual(number(-0.00012345, "scientific", 3), "-1.234e-04")
        self.assertEqual(number(999.9999, "engineering", 2), "1.00e+03")
        self.assertEqual(number(0, "engineering", 2), "0.00e+00")
        self.assertEqual(number(12345.6789), "12345.6789")
        r = pnm.run("2.3", {})
        s = present(r, "engineering", 4)
        self.assertIn("e-03", s)
        self.assertEqual(r, pnm.run("2.3", {}))

    def test_pivots(self):
        M = np.array([[0.0, 2.0, 1.0], [3.0, 4.0, 1.0], [1.0, 1.0, 2.0]])
        r = v.crout(M)
        close(r["P"] @ M, r["L"] @ r["U"])
        close(r["inverse"], np.linalg.inv(M))
        close(v.gj(M)["inverse"], np.linalg.inv(M))
        close(v.blockinv(M), np.linalg.inv(M))

    def test_solvers(self):
        x = np.linalg.solve(v.A, v.b)
        close(v.thomas(), x)
        for method in ["pcg", "sor", "gmres", "bicgstab"]:
            close(v.krylov(method=method), x)
        for method in ["givens", "householder", "mgs"]:
            q = v.qr(method=method)
            close(q["Q"] @ q["R"], v.A, atol=1e-12)
            close(q["x"], x)

    def test_interpolation(self):
        for x in v.neville().values():
            close(x, 3.25)
        close(v.bs([[0, 1], [1, 0.5], [2, 1 / 3]], 1.5), 0.4)
        close(v.spline()["clamped"], 3.25)
        close(v.tensor(), 3.75)
        for i in range(5):
            self.assertEqual(v.hunt(start=i), 2)

    def test_integration(self):
        for method in ["trapezoid", "simpson", "romberg"]:
            close(v.adaptive(rule=method)["value"], math.e - 1)
        for opened in (True, False):
            close(v.nc("x^2", opened=opened), 1 / 3)
        for k, val in zip(
            ["legendre", "laguerre", "hermite", "chebyshev"],
            [2 / 3, 2, math.sqrt(math.pi) / 2, math.pi / 2],
        ):
            close(v.gauss(family=k)["value"], val)
        close(v.improper("1/sqrt(x)", mode="left"), 2)

    def test_approximations(self):
        close(v.lentz(), math.sqrt(2))
        close(v.deriv()["richardson"], math.e)
        self.assertLess(v.remez()["peak"], 0.002)
        close(v.path(), np.exp(1j))
        close(v.roots(), [1e8, 1e-8])
        close(sorted(x.real for x in v.roots([1, -6, 11, -6])), [1, 2, 3])

    def test_functions(self):
        for x in [0.3, 1.0, 4.0, 12.0]:
            close(v.lanczos(x), sp.gammaln(x), atol=1e-12)
            close(v.miller(4, x), sp.jv(4, x))
            for t in (-x, x):
                close(v.airy(t), sp.airy(t)[::2])

    def test_sampling(self):
        for method in ["vegas", "miser", "plain"]:
            r = v.mc(method=method)
            self.assertLess(
                abs(r["estimate"] - (math.e - 1) ** 2), 6 * r["standard_error"]
            )
        for m in ["AES", "DES"]:
            self.assertEqual(v.ctr(cipher=m), v.ctr(cipher=m))
        self.assertEqual(v.quickselect(), 5)
        self.assertEqual(v.quickselect(largest=False), 2)

    def test_zeros(self):
        for method in [
            "safe",
            "newton",
            "secant",
            "ridder",
            "bisect",
            "brentq",
            "false",
        ]:
            close(v.scalar(method=method), 0.739085133215)
        for m in ["bairstow", "laguerre"]:
            close(np.array(v.deflate(method=m)) ** 3, 1)
        for m in ["newton", "line", "broyden", "trust"]:
            close(v.nonlinear(method=m), [2**-0.5] * 2)

    def test_optimisation(self):
        for method in ["FR", "PR", "DFP", "BFGS", "Nelder-Mead", "Powell"]:
            close(v.descent(method=method), [1, -2], atol=1e-4)
        for method in ["golden", "brent", "dbrent", "parabolic"]:
            close(v.dbrent(method=method), 2)
        self.assertEqual(v.simplex()["maximum"], 10)

    def test_eigen(self):
        for method in ["QL", "QR"]:
            r = v.implicit(direction=method)
            Q = r["vectors"]
            close(
                (4 * np.eye(3) - np.array(v.A) + 2 * np.eye(3)) @ Q,
                Q * r["values"],
                atol=1e-12,
            )
        M = [[3, 1, 2], [1, 2, 1], [0, 1, 4]]
        close(np.sort_complex(v.francis(M)), np.sort_complex(np.linalg.eigvals(M)))
        r = v.jacobi_vectors()
        close(v.A @ r["vectors"], r["vectors"] * r["values"], atol=1e-11)

    def test_spectral(self):
        close(v.external(), np.fft.fft(range(16)))
        close(v.radix(), np.fft.fft(range(1, 9)))
        close(v.mallat()["reconstructed"], v.wave, atol=1e-12)
        close(v.filon()["filon"], np.expm1(-1 - 3j) / (-1 - 3j), atol=1e-6)
        close(v.sinc(t=[0, 1, 2]), [0, 1, 2], atol=1e-12)

    def test_statistics(self):
        close(v.weighted()["slope"], np.polyfit(*v.points(v.sample), 1)[0])
        close(v.linear(), v.linear(method="normal"))
        close(v.robust("0 1;1 3;2 5;3 7;4 9"), [1, 2])
        for k in ["ff", "peacock"]:
            self.assertTrue(0 < v.ks2(method=k)["p"] <= 1)

    def test_ivp(self):
        close(v.cash()["endpoint"], [math.exp(-1)])
        for mode in ["polynomial", "rational"]:
            close(v.bulirsch(mode=mode), math.exp(-1))
        close(v.abm(), [math.exp(-1)], atol=1e-7)
        close(v.rosen()[1], (1.01) ** -100)

    def test_bvp(self):
        close(v.boundary(method="shoot"), 1 / math.sinh(1))
        close(v.boundary(method="match")[0], 1 / math.sinh(1))
        close(v.boundary()["state"][0, 1], 1 / math.sinh(1), rtol=0.001)
        close(v.eigenbvp(mode="string"), [math.pi])
        close(v.singular()[0], math.sin(1))

    def test_integral(self):
        for method in ["fredholm", "volterra", "singular"]:
            r = v.integral(factor=0, method=method)
            close(r["solution"], 1 + r["nodes"])
        close(
            v.integral(kernel="1", formula="1", factor=0.1, method="fredholm")[
                "solution"
            ],
            1 / 0.9,
        )
        self.assertTrue(np.min(v.image()) > 0)

    def test_grid(self):
        for method in ["gs", "jacobi", "sor"]:
            close(v.elliptic(method=method)["solution"], v.facr())
        for n in [3, 4, 7, 8]:
            M = np.arange(n * 5).reshape(n, 5)
            X = v.facr(M)
            close(-16 * (v.second(n) @ X + X @ v.second(5)), M, atol=1e-10)
        for method in ["lax", "tvd", "upwind"]:
            close(sum(v.advection(method=method)), 2)
        self.assertLess(v.fmg()["scaled_residual"], 1e-6)

    def test_codes(self):
        self.assertEqual(v.gray()["decoded"], 12)
        self.assertEqual(v.crc()["crc16"], "0x29b1")
        self.assertEqual(v.big()["product"], str(12345678901234567890 * 9876543210))
        codes, bits = pnm.huffman("banana")
        self.assertEqual(v.decode(bits, codes), "banana")
        tag, freq = pnm.arithmetic("banana")
        self.assertEqual(v.arithmetic_decode(tag, freq), "banana")


if __name__ == "__main__":
    unittest.main()
