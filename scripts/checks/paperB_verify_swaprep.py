"""Check the numbers of paper B, Appendix "Replicate swaps, an unseen reference set, and a parameterisation null"
(label app:swap-rep: Tables tab:swap-rep, tab:unseen, tab:null) against the saved runs.

Reads results/paperB_20261201 (n3_swap.py runs of revision_wip/paperB_gpu_bundle/run_e1e2.sh; reference sets of
prepare_e1.py) and results/paperB_e4_20261201 (paperB_null_control.py), recomputes every cell, parses the same
tables from paper_mechanism/main.tex and reports any cell that differs by more than half a unit of the last printed
digit. Off-atom: d1/d2 >= 1/3.

    PYTHONPATH=. python -m scripts.checks.paperB_verify_swaprep
"""
from __future__ import annotations

import math
import pathlib
import re
import sys

import numpy as np

R = pathlib.Path("results")
SW = R / "paperB_20261201"
NU = R / "paperB_e4_20261201"
TEX = pathlib.Path("paper_mechanism/main.tex")
RATIO = 1.0 / 3.0
MODELS = [("public", "public"), ("sub1000", "$1000$, $0.5$\\,Mimg"), ("sub2000", "$2000$"),
          ("sub500s0", "$500$, first"), ("sub500s1", "$500$, second")]


def wilson(p, n, z=1.959964):
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


def eqL(z, s):
    return float(np.mean(z[f"net2exact@{s}:nn"] == z["learned:nn"]))


def offE(z, s):
    return float(np.mean(z[f"exact2net@{s}:d1"] / z[f"exact2net@{s}:d2"] >= RATIO))


def table(label):
    if not TEX.exists():   # supplementary code ships without the LaTeX source: print the computed cells instead
        return None
    t = TEX.read_text(encoding="utf-8")
    i = t.index(f"\\label{{{label}}}")
    j = t.rindex("\\begin{tabular}", 0, i)
    body = t[j:t.index("\\end{tabular}", j)]
    body = body[body.index("\\midrule") + len("\\midrule"):]
    rows = [r.strip() for r in body.split("\\\\") if "&" in r]
    return [[float(x) for x in re.findall(r"-?\d+\.?\d*", r.split("&", 1)[1] if label != "tab:null" else r)]
            for r in rows]


def nums(row_text_cells):
    return [float(x) for x in re.findall(r"-?\d+\.\d+|-?\d+", row_text_cells)]


def compare(name, printed, computed, bad):
    if printed is None:
        print(f"{name}: " + "  ".join(f"{c:.3f}" for c in computed))
        return
    for k, (p, c) in enumerate(zip(printed, computed)):
        dec = len(f"{p}".split(".")[1]) if "." in f"{p}" else 0
        if abs(p - c) > 0.5 * 10 ** -dec + 1e-12:
            bad.append(f"{name} cell {k}: printed {p}, computed {c:.4f}")
    if len(printed) != len(computed):
        bad.append(f"{name}: {len(printed)} printed cells, {len(computed)} computed")


def main():
    bad = []
    # Table tab:swap-rep: per model and seed, learned off, =L at 5,2,1,0.5, exact->net off at 5,2,1,0.5,0.2
    rows = table("tab:swap-rep")
    k = 0
    for m, _ in MODELS:
        for seed in (0, 1):
            z = np.load(SW / f"e2_{m}_seed{seed}" / "swap_per_sample.npz")
            comp = ([seed, float(np.mean(z["learned:d1"] / z["learned:d2"] >= RATIO))]
                    + [eqL(z, s) for s in ("5", "2", "1", "0.5")] + [offE(z, s) for s in ("5", "2", "1", "0.5", "0.2")])
            pr = rows[k] if rows else None
            if pr and seed == 0 and m in ("sub1000", "sub2000", "sub500s0", "sub500s1"):
                pr = pr[len(pr) - len(comp):]          # drop the numbers in the model name
            compare(f"tab:swap-rep {m} seed {seed}", pr, comp, bad)
            k += 1
    # Table tab:unseen: seen, unseen [lo, hi], fall at s=1 and s=0.5
    rows = table("tab:unseen")
    seen = {"public": "e1_public_seen1000"}
    for (m, _), pr in zip(MODELS, rows or [None] * len(MODELS)):
        a = np.load(SW / f"{seen.get(m, f'e2_{m}_seed0')}" / "swap_per_sample.npz")
        b = np.load(SW / f"e1_{m}_unseen" / "swap_per_sample.npz")
        comp = []
        for s in ("1", "0.5"):
            pa, pb = eqL(a, s), eqL(b, s)
            lo, hi = wilson(pb, len(b["label"]))
            comp += [pa, pb, lo, hi, 100 * (pa - pb)]
        pr = pr[len(pr) - len(comp):] if pr else None
        compare(f"tab:unseen {m}", pr, comp, bad)
    # Table tab:null: per sigma, net / null medians for sub500 on/off, sub2000 on/off, public off
    rows = table("tab:null")
    Z = {m: np.load(NU / m / "null_per_sample.npz") for m in ("sub500", "sub500s1", "sub2000", "public")}
    sig = Z["sub500"]["sigma"]
    for pr in rows or [[float(f"{x:.3g}")] for x in (1.09, 0.585, 0.296, 0.14, 0.060, 0.023, 0.0075)]:
        s = pr[0]
        i = int(np.argmin(np.abs(np.log(sig / s))))
        comp = [s]
        for m, on in (("sub500", True), ("sub500", False), ("sub2000", True), ("sub2000", False), ("public", False)):
            z = Z[m]; off = z["d1"] / z["d2"] >= RATIO; g = ~off if on else off
            n = z["n1"][g, i]
            comp += [float(np.median(z["err"][g, i] / n)), float(np.median(z["errS"][g, i] / n))]
        compare(f"tab:null sigma {s}", pr if rows else None, comp, bad)
    # caption claims of tab:null and the paragraph
    a, b = Z["sub500"], Z["sub500s1"]
    worst = 0.0
    for i in range(10, 17):
        for on in (True, False):
            for key in ("err", "errS"):
                v = [np.median(z[key][((z["d1"] / z["d2"] >= RATIO) != on), i] / z["n1"][((z["d1"] / z["d2"] >= RATIO) != on), i])
                     for z in (a, b)]
                worst = max(worst, abs(v[0] - v[1]))
    if worst > 0.02:
        bad.append(f"tab:null caption: second 500-image model differs by {worst:.3f} > 0.02")
    for m, z in Z.items():
        med = np.median(z["err0"][:, 10:17] / z["n1"][:, 10:17], axis=0)
        if np.any(np.abs(med - 1) >= 5e-4):
            bad.append(f"D=x median relative error not 1.000 on {m}")
    if bad:
        print("\n".join(bad))
        sys.exit(1)
    print("paperB_verify_swaprep: " + ("every cell of tab:swap-rep, tab:unseen and tab:null matches the saved runs" if TEX.exists() else "main.tex not present; computed cells printed above, caption checks passed"))


if __name__ == "__main__":
    main()
