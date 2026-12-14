"""Editable coordinates and matrix cells for the desktop."""

import json, tkinter as tk
from tkinter import ttk, messagebox
from inputs import columns


def edit_grid(root, boxes, defaults, key):
    fields = [
        k
        for k, v in defaults.items()
        if k == "table"
        or isinstance(v, list)
        and v
        and (
            isinstance(v[0], (float, int))
            or isinstance(v[0], list)
            and v[0]
            and isinstance(v[0][0], (float, int))
        )
    ]
    if not fields:
        return messagebox.showinfo(
            "Table editor", "Choose a point table, a numeric vector or a matrix."
        )
    w = tk.Toplevel(root)
    w.title("Table editor")
    w.geometry("620x490")
    w.transient(root)
    w.grab_set()
    controls = ttk.Frame(w)
    controls.pack(fill="x", padx=12, pady=8)
    field = ttk.Combobox(controls, state="readonly", values=fields, width=12)
    field.current(0)
    field.pack(side="left")
    frame = ttk.Frame(w)
    frame.pack(expand=True, fill="both")
    canvas = tk.Canvas(frame, highlightthickness=0)
    vs = ttk.Scrollbar(frame, orient="vertical", command=canvas.yview)
    vs.pack(side="right", fill="y")
    hs = ttk.Scrollbar(frame, orient="horizontal", command=canvas.xview)
    hs.pack(side="bottom", fill="x")
    canvas.config(xscrollcommand=hs.set, yscrollcommand=vs.set)
    canvas.pack(expand=True, fill="both")
    grid = ttk.Frame(canvas)
    canvas.create_window((0, 0), window=grid, anchor="nw")
    grid.bind(
        "<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    cells = []

    def vector():
        v = defaults[field.get()]
        return isinstance(v, list) and not isinstance(v[0], list)

    def draw(data):
        for widget in grid.winfo_children():
            widget.destroy()
        cells.clear()
        n = len(data[0])
        for j in range(n):
            ttk.Label(
                grid, text="xyz"[j] if field.get() == "table" and j < 3 else str(j + 1)
            ).grid(row=0, column=j + 1)
        for i, row in enumerate(data):
            line = []
            ttk.Label(grid, text=str(i + 1)).grid(row=i + 1, column=0, padx=7)
            for j, v in enumerate(row):
                box = ttk.Entry(grid, width=15, font=("Consolas", 11))
                box.grid(row=i + 1, column=j + 1, padx=2, pady=2)
                box.insert(0, str(v))
                line.append(box)
            cells.append(line)

    def load(event=None):
        k = field.get()
        s = boxes[k].get("1.0", "end").strip()
        try:
            data = (
                columns(s, 3 if key == "21.5" else 2).T.tolist()
                if k == "table"
                else json.loads(s)
            )
            draw([[v] for v in data] if vector() else data)
        except Exception:
            draw([[""] * (3 if key == "21.5" else 2 if k == "table" else 1)])

    def resize(r, c):
        data = [[box.get() for box in row] for row in cells]
        if r == 1:
            data.append([""] * len(data[0]))
        if r == -1 and len(data) > 1:
            data.pop()
        if not vector() and field.get() != "table":
            for row in data:
                if c == 1:
                    row.append("")
                if c == -1 and len(row) > 1:
                    row.pop()
        draw(data)

    def apply():
        data = []
        for i, row in enumerate(cells):
            line = []
            for j, box in enumerate(row):
                try:
                    text = box.get().strip().replace(",", ".")
                    value = float(text)
                    if not (-float("inf") < value < float("inf")):
                        raise ValueError()
                    line.append(int(text) if text.lstrip("+-").isdigit() else value)
                except ValueError:
                    box.focus_set()
                    return messagebox.showerror(
                        "Invalid number", f"Check row {i+1}, column {j+1}", parent=w
                    )
            data.append(line)
        k = field.get()
        text = (
            "\n".join("\t".join(map(str, row)) for row in data)
            if k == "table"
            else json.dumps([row[0] for row in data] if vector() else data)
        )
        boxes[k].delete("1.0", "end")
        boxes[k].insert("1.0", text)
        w.destroy()

    for label, r, c in [
        ("+ Row", 1, 0),
        ("- Row", -1, 0),
        ("+ Col", 0, 1),
        ("- Col", 0, -1),
    ]:
        ttk.Button(controls, text=label, command=lambda r=r, c=c: resize(r, c)).pack(
            side="left", padx=2
        )
    ttk.Button(w, text="Apply to field", command=apply).pack(pady=8)
    field.bind("<<ComboboxSelected>>", load)
    load()
