"""Formula templates with a typeset preview of the parsed expression."""

import ast
from inputs import expression


def typeset(source):
    expression(source, tuple("xyztabcdefuv"))

    def tex(node):
        if isinstance(node, ast.Constant):
            return str(node.value)
        if isinstance(node, ast.Name):
            return r"\pi" if node.id == "pi" else node.id
        if isinstance(node, ast.UnaryOp):
            return ("-" if isinstance(node.op, ast.USub) else "+") + group(node.operand)
        if isinstance(node, ast.Call):
            name = node.func.id
            arg = tex(node.args[0])
            if name == "sqrt":
                return r"\sqrt{" + arg + "}"
            if name == "abs":
                return r"\left|" + arg + r"\right|"
            return r"\mathrm{" + name + r"}\left(" + arg + r"\right)"
        a, b = node.left, node.right
        if isinstance(node.op, ast.Div):
            return r"\frac{" + tex(a) + "}{" + tex(b) + "}"
        if isinstance(node.op, ast.Pow):
            return "{" + group(a) + "}^{" + tex(b) + "}"
        op = {ast.Add: "+", ast.Sub: "-", ast.Mult: r"\cdot ", ast.Mod: r"\% "}[
            type(node.op)
        ]
        return group(a) + op + group(b)

    def group(node):
        t = tex(node)
        if isinstance(node, (ast.BinOp, ast.UnaryOp)) and not isinstance(
            getattr(node, "op", None), ast.Div
        ):
            return r"\left(" + t + r"\right)"
        return t

    return (
        "$" + tex(ast.parse(source.strip().replace("^", "**"), mode="eval").body) + "$"
    )


def editor(root, target):
    import tkinter as tk
    from tkinter import ttk, filedialog
    from matplotlib.figure import Figure
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

    w = tk.Toplevel(root)
    w.title("Equation editor")
    w.geometry("790x500")
    ttk.Label(
        w,
        text="Select a term to wrap it in a template. Edit the expression below.",
        font=("Segoe UI", 11),
    ).pack(pady=8)
    field = tk.Entry(w, font=("Consolas", 15), exportselection=False)
    field.pack(fill="x", padx=16, pady=6)
    field.insert(0, target.get("1.0", "end").strip() if target else "sqrt(1+x^2)/(1+x)")
    field.focus_set()
    pad = ttk.Frame(w)
    pad.pack()
    fig = Figure(figsize=(7, 1.6), dpi=100)
    canvas = FigureCanvasTkAgg(fig, master=w)
    canvas.get_tk_widget().pack(fill="both", expand=True)
    status = ttk.Label(w)
    status.pack()

    def update(*args):
        fig.clear()
        try:
            title = fig.text(
                0.5,
                0.5,
                typeset(field.get()),
                ha="center",
                va="center",
                fontsize=24,
                color="#07566a",
            )
            canvas.draw()
            size = title.get_window_extent()
            title.set_fontsize(
                max(
                    7,
                    24
                    * min(
                        0.94 * fig.bbox.width / size.width,
                        0.88 * fig.bbox.height / size.height,
                        1,
                    ),
                )
            )
            canvas.draw()
            status.config(
                text="Valid syntax. The selected method determines the allowed variables."
            )
            return True
        except Exception as ex:
            fig.clear()
            canvas.draw()
            status.config(text=str(ex).splitlines()[0][:95])
            return False

    def insert(pattern):
        selected = field.selection_present()
        start = field.index("sel.first") if selected else field.index("insert")
        val = field.get()[start : field.index("sel.last")] if selected else "x"
        if selected:
            field.delete("sel.first", "sel.last")
        piece = pattern.replace("@", val)
        field.insert(start, piece)
        field.icursor(start + len(piece))
        if "@" in pattern and not selected:
            i = start + pattern.index("@")
            field.selection_range(i, i + 1)
        field.focus_set()
        update()

    for i, (label, v) in enumerate(
        [
            ("a / b", "(@)/(2)"),
            ("aⁿ", "(@)^(2)"),
            ("√", "sqrt(@)"),
            ("ⁿ√", "(@)^(1/3)"),
            ("|a|", "abs(@)"),
            ("eˣ", "exp(@)"),
            ("ln", "ln(@)"),
            ("log₁₀", "log10(@)"),
            ("sin", "sin(@)"),
            ("cos", "cos(@)"),
            ("tan", "tan(@)"),
            ("π", "pi"),
            ("x", "x"),
            ("y", "y"),
            ("t", "t"),
            ("×", "*"),
            ("+", "+"),
            ("−", "-"),
        ]
    ):
        ttk.Button(pad, text=label, width=11, command=lambda v=v: insert(v)).grid(
            row=i // 6, column=i % 6, padx=2, pady=2
        )

    def send():
        if not update():
            return
        if target:
            target.delete("1.0", "end")
            target.insert("1.0", field.get())
        else:
            root.clipboard_clear()
            root.clipboard_append(field.get())
        w.destroy()

    def save():
        if update():
            name = filedialog.asksaveasfilename(defaultextension=".png")
            if name:
                fig.savefig(name, dpi=250, bbox_inches="tight")

    bar = ttk.Frame(w)
    bar.pack(pady=10)
    for label, f in [
        ("Clear", lambda: (field.delete(0, "end"), update())),
        ("Save PNG", save),
        ("Apply to method" if target else "Copy formula", send),
    ]:
        ttk.Button(bar, text=label, command=f).pack(side="left", padx=5)
    field.bind("<KeyRelease>", update)
    w.after(150, update)
