"""Tk desktop menu for local interactive sessions."""

import json
from display import present
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
import matplotlib.pyplot as plt


def launch(registry, chapters, run):
    root = tk.Tk()
    root.title("Python_Numerical_Methods   /   1.1.0")
    root.geometry("940x780")
    root.columnconfigure(0, weight=1)
    root.rowconfigure(6, weight=1)
    ttk.Label(
        root,
        text="Numerical methods",
        font=("Segoe UI", 19, "bold"),
        foreground="#07566a",
    ).grid(sticky="w", padx=20, pady=10)
    group = ttk.Combobox(
        root, values=[f"{i}   {c}" for i, c in enumerate(chapters, 1)], state="readonly"
    )
    method = ttk.Combobox(root, state="readonly")
    for i, w in enumerate([group, method], 1):
        w.grid(row=i, column=0, sticky="ew", padx=20, pady=4)
    fields = ttk.Frame(root)
    fields.grid(row=3, column=0, sticky="ew", padx=20, pady=8)
    fields.columnconfigure(1, weight=1)
    ttk.Label(
        root,
        text="Paste rows with Ctrl+V. Use 2*sin(x).",
    ).grid(row=4, column=0, sticky="e", padx=20)
    bar = ttk.Frame(root)
    bar.grid(row=5, column=0, sticky="ew", padx=20, pady=8)
    output = tk.Text(root, height=9, wrap="word", font=("Consolas", 11), bg="#eff6f7")
    output.grid(row=6, column=0, sticky="nsew", padx=20, pady=(0, 15))
    widgets = {}
    history = [None]
    formats = ttk.Frame(root)
    formats.grid(row=4, column=0, sticky="w", padx=20)
    ttk.Label(formats, text="Number format").pack(side="left")
    style = ttk.Combobox(
        formats,
        state="readonly",
        values=["standard", "fixed", "scientific", "engineering"],
        width=15,
    )
    style.current(0)
    style.pack(side="left", padx=6)
    ttk.Label(formats, text="Decimal places").pack(side="left")
    places = ttk.Combobox(formats, state="readonly", values=list(range(16)), width=4)
    places.current(4)
    places.pack(side="left", padx=6)

    def refresh(event=None):
        if history[0] is None:
            return
        output.delete("1.0", "end")
        output.insert("end", present(history[0], style.get(), int(places.get())))

    for ctrl in [style, places]:
        ctrl.bind("<<ComboboxSelected>>", refresh)

    def select(event=None):
        for w in fields.winfo_children():
            w.destroy()
        history[0] = None
        widgets.clear()
        for j, (k, d) in enumerate(registry[method.get().split()[0]][2].items()):
            ttk.Label(fields, text=k).grid(row=j, column=0, sticky="nw", padx=(0, 20))
            box = tk.Text(
                fields,
                height=7 if k == "table" else 1,
                width=48,
                font=("Consolas", 11),
                undo=True,
            )
            box.grid(row=j, column=1, sticky="ew", pady=3)
            box.insert(
                "1.0", d.replace("; ", "\n") if isinstance(d, str) else json.dumps(d)
            )
            box.bind(
                "<Control-a>",
                lambda e: (e.widget.tag_add("sel", "1.0", "end-1c"), "break")[1],
            )
            widgets[k] = box
        output.delete("1.0", "end")

    def change(event=None):
        method["values"] = [
            k + "   " + v[0]
            for k, v in registry.items()
            if k.split(".")[0] == group.get().split()[0]
        ]
        method.current(
            next(
                (i for i, t in enumerate(method["values"]) if t.startswith("1.1c ")), 0
            )
        )
        select()

    def calculate(save=False):
        try:
            key = method.get().split()[0]
            data = {}
            for k, w in widgets.items():
                s = w.get("1.0", "end").strip()
                data[k] = s if isinstance(registry[key][2][k], str) else json.loads(s)
            v = run(key, data)
            graph = isinstance(v, plt.Figure)
            output.delete("1.0", "end")
            history[0] = None if graph else v
            if graph:
                output.insert("end", "Graph ready")
            else:
                refresh()
            if save:
                name = filedialog.asksaveasfilename(
                    defaultextension=".png" if graph else ".json"
                )
                if name:
                    if graph:
                        v.savefig(name, dpi=200)
                    else:
                        Path(name).write_text(v, encoding="utf8")
            if graph:
                plt.show(block=False)
        except Exception as e:
            messagebox.showerror("Check inputs", str(e))

    for name, fn in [
        ("Run", calculate),
        ("Run and save", lambda: calculate(True)),
        ("Reset example", select),
        (
            "Copy result",
            lambda: (
                root.clipboard_clear(),
                root.clipboard_append(output.get("1.0", "end-1c")),
            ),
        ),
    ]:
        ttk.Button(bar, text=name, command=fn).pack(side="left", padx=3)
    from equations import editor

    ttk.Button(
        bar,
        text="Equation editor",
        command=lambda: editor(root, widgets.get("formula", widgets.get("model"))),
    ).pack(side="left", padx=3)
    from grid_editor import edit_grid

    ttk.Button(
        bar,
        text="Table editor",
        command=lambda: edit_grid(
            root, widgets, registry[method.get().split()[0]][2], method.get().split()[0]
        ),
    ).pack(side="left", padx=3)
    group.bind("<<ComboboxSelected>>", change)
    method.bind("<<ComboboxSelected>>", select)
    group.current(0)
    change()
    root.mainloop()
