"""Numeric presentation without mutating the stored calculation."""

from decimal import Decimal, localcontext
import json


def number(value, style="standard", places=4):
    if style == "standard":
        return str(value)
    if style not in ("fixed", "scientific", "engineering") or not 0 <= places <= 15:
        raise ValueError("Choose a format and 0 to 15 decimal places")
    x = Decimal(str(value))
    if not x.is_finite():
        return str(x)
    if style == "fixed":
        return f"{x:.{places}f}"
    step = 3 if style == "engineering" else 1
    power = x.adjusted() // step * step if x else 0
    with localcontext() as ctx:
        ctx.prec = max(40, len(x.as_tuple().digits) + 5)
        mantissa = x.scaleb(-power)
        s = f"{mantissa:.{places}f}"
        if abs(Decimal(s)) >= 10**step:
            power += step
            s = f"{x.scaleb(-power):.{places}f}"
    return f"{s}e{power:+03d}"


def present(record, style="standard", places=4):
    data = json.loads(record)["result"]

    def show(x, level=0):
        if type(x) in (int, float):
            return number(x, style, places)
        if isinstance(x, dict):
            return "\n".join(
                "  " * level + str(k) + " = " + show(v, level + 1) for k, v in x.items()
            )
        if isinstance(x, list):
            sep = (
                ",\n" + "  " * level
                if any(isinstance(i, (list, dict)) for i in x)
                else ", "
            )
            return "[" + sep.join(show(v, level + 1) for v in x) + "]"
        return str(x)

    return show(data)
