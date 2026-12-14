import unittest, math, json
import matplotlib

matplotlib.use("Agg")
import pnm as p
import numpy as np
from equations import typeset
from inputs import expression, points


class Tests(unittest.TestCase):
    def value(self, key, **params):
        return json.loads(p.run(key, params))["result"]

    def test_table(self):
        np.testing.assert_allclose(
            points("0,5\t2,0\r\n1,5\t3,0\r\n"), [[0.5, 1.5], [2, 3]]
        )

    def test_spline(self):
        self.assertAlmostEqual(self.value("3.3t", table="0 0;1 1;2 4;3 9"), 2.25)
        with self.assertRaises(ValueError):
            self.value("3.3t", table="0 0;0 1")

    def test_reject(self):
        for s in ["x[1]", "x.value", "other(x)", "lambda x: x", "x+", "(x,y)"]:
            with self.assertRaises(ValueError):
                expression(s)

    def test_preview(self):
        fig = p.plt.figure()
        fig.text(0.5, 0.5, typeset("sqrt(1+x^2)/(1+x)"))
        fig.canvas.draw()
        p.plt.close(fig)

    def test_formula(self):
        self.assertAlmostEqual(expression("sin(pi/2)+2^3")(0), 9)

    def test_linear(self):
        for k in (1, 2, 3, 4, 5, 6, 7, 9, 10):
            np.testing.assert_allclose(
                self.value("2." + str(k)), [1 / 11, 7 / 11], atol=1e-12
            )

    def test_integral(self):
        self.assertLess(abs(self.value("4.1f", n=64) - math.expm1(1)), 1e-9)

    def test_root(self):
        u = self.value("9.3f")
        self.assertLess(abs(math.cos(u) - u), 1e-12)

    def test_ode(self):
        self.assertLess(abs(self.value("16.1", n=40) - math.exp(-1)), 2e-9)

    def test_poisson(self):
        np.testing.assert_allclose(self.value("19.6"), self.value("19.4"), atol=1e-9)

    def test_fft(self):
        np.testing.assert_allclose(p.dft(p.y), np.fft.fft(p.y), atol=1e-12)

    def test_graphs(self):
        for k in range(1, 6):
            fig = p.run("21." + str(k), {})
            self.assertEqual(fig.axes[0].name, "3d" if k in (2, 5) else "rectilinear")
            fig.canvas.draw()
            p.plt.close(fig)


if __name__ == "__main__":
    unittest.main()
