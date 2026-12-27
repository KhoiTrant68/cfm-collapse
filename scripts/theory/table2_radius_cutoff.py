"""The counts of table2_per_seed.py at other radii and cutoffs.

Table tab:radius-cutoff prints them; Table 2 below is Table tab:learned-main.

Table 2 counts the sources that end within delta = 0.05 of the target at the cutoff eps = 1e-5. The
runs also store the occupancies at delta = 0.02 and 0.1 and at eps = 1e-3 and 1e-4. This script writes,
for every learned cell of Table 2 above w_c and the five settings

    (delta, eps) = (0.05, 1e-5), (0.02, 1e-5), (0.1, 1e-5), (0.05, 1e-4), (0.05, 1e-3),

the number of the 2048 shared sources within delta of the target at eps, seed by seed. The first setting
is that of Table 2 and must reproduce results/paperA_rev_20261209/table2_per_seed.json. Midpoints and the
triangle's centre are read from the stored summaries, the edge midpoints are counted from the stored final
states. The rows of Table 2 at w = 0 and 0.9 w_c, where the exact field has no blend, are stored the same way
under "controls" and are not printed. It also gives

  * the range of the exact two-atom probability over the settings (the exact triangle is classified in the
    limit only, so there the exact value does not depend on the setting);
  * the largest change of any count at each cutoff, and the same for the data predictor with the
    tie-centred input alone;
  * the counts at delta = 0.1 of the two networks without the tie-centred input at every stored
    guidance strength, seed by seed, which show that at B = 1 and on the triangle at most one seed of
    each has a blend at that radius, and where the sources of the one velocity network lie;
  * the counts of the velocity networks at B = 3 and w = 0, where the exact field has no blend, and the
    range of their mean fraction over the stored strengths, in the setting of Table 2;
  * the largest change of a count among the controls, over all networks and for the data predictor with the
    tie-centred input.

Output: results/paperA_rev_20261223/table2_radius_cutoff.{json,md}
Usage:  uv run --no-project --with numpy --with torch python scripts/theory/table2_radius_cutoff.py
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from scripts.theory.table2_per_seed import COLS_1D, COLS_2D, N_SRC, R_GRID, RES, count, seed_dirs  # noqa: E402

OUT = RES / "paperA_rev_20261223"
BASE = (0.05, 1e-5)                                             # the setting of Table 2
SETTINGS = (BASE, (0.02, 1e-5), (0.1, 1e-5), (0.05, 1e-4), (0.05, 1e-3))
# Rows of Table 2 above w_c: target, B, guidance strengths in units of w_c.
ROWS_1D = (("two atoms, B=1: midpoint", 1.0, (2.0, 5.0)), ("two atoms, B=2: midpoint", 2.0, (2.0,)),
           ("two atoms, B=3: midpoint", 3.0, (2.0, 5.0)))
R_CENTRE, R_EDGE = (2.0, 5.0, 10.0), (2.0, 5.0)
R_CONTROL = (0.0, 0.9)                                          # the controls of every target

_summaries = {}


def summary(d):
    if d not in _summaries:
        _summaries[d] = json.loads((d / "summary.json").read_text(encoding="utf-8"))
    return _summaries[d]


def occupancy(d, B, r, delta, eps):
    """Sources within delta of the midpoint (the triangle: the centre) at eps, guided label average."""
    for a in summary(d)["arms"]:
        if a["arm"] == "L3" and float(a["B"]) == B and float(a["r"]) == r:
            return count(next(e for e in a["by_eps"] if abs(e["eps"] / eps - 1) < 1e-9)[f"occ_{delta}"])
    raise KeyError(f"{d}: B={B}, r={r}")


def edge_count(d, r, delta, eps):
    """Sources within delta of one of the three edge midpoints of the triangle at eps."""
    s = summary(d)
    atoms = np.asarray(s["atoms"], dtype=float)
    k = next(i for i, e in enumerate(s["eps_out"]) if abs(e / eps - 1) < 1e-9)
    x = np.load(d / "final_states.npz")[f"L3_r{r:g}"][k].astype(float)
    mids = [(atoms[i] + atoms[j]) / 2 for i in range(3) for j in range(i + 1, 3)]
    return int((np.min([np.linalg.norm(x - m, axis=1) for m in mids], axis=0) < delta).sum())


def cell(target, r, col, folder, var, counter):
    dirs = seed_dirs(folder, var)
    counts = {f"{delta:g},{eps:g}": [counter(d, r, delta, eps) for d in dirs] for delta, eps in SETTINGS}
    return {"target": target, "w": f"{r:g}w_c", "column": col, "source": f"{folder}/{var}", "counts": counts}


def exact_range_1d():
    """Largest |P(within delta at eps) - P(limit)| of the exact two-atom rows over the settings."""
    rows = json.loads((RES / "learned_composition_20261021/exact/summary.json").read_text(encoding="utf-8"))["rows"]
    worst = 0.0
    for _t, B, rs in ROWS_1D:
        for r in rs:
            row = next(x for x in rows if x["arm"] == "E4" and float(x["B"]) == B and float(x["r"]) == r)
            for delta, eps in SETTINGS:
                f = next(f for f in row["finite"] if abs(f["eps"] / eps - 1) < 1e-9 and abs(f["delta"] - delta) < 1e-12)
                worst = max(worst, abs(f["probability"] - row["basin_probability"]))
    return worst


def learned_cells(rows_1d, r_centre, r_edge):
    cells = []
    for target, B, rs in rows_1d:
        for r in rs:
            for col, (folder, var) in COLS_1D.items():
                cells.append(cell(target, r, col, folder, var, lambda d, r, dl, e, B=B: occupancy(d, B, r, dl, e)))
    for r in r_centre:
        for col, (folder, var) in COLS_2D.items():
            cells.append(cell("triangle, B=2: centre", r, col, folder, var,
                              lambda d, r, dl, e: occupancy(d, 2.0, r, dl, e)))
    for r in r_edge:
        for col in ("velocity", "data, oracle"):
            cells.append(cell("triangle: edge midpoints", r, col, *COLS_2D[col], edge_count))
    return cells


def main():
    cells = learned_cells(ROWS_1D, R_CENTRE, R_EDGE)
    controls = learned_cells([(t, B, R_CONTROL) for t, B, _ in ROWS_1D], R_CONTROL, R_CONTROL)

    # The setting of Table 2 reproduces the counts of table2_per_seed.py.
    base = f"{BASE[0]:g},{BASE[1]:g}"
    old = {(r["target"], r["w"], r["column"]): r["counts"] for r in json.loads(
        (RES / "paperA_rev_20261209/table2_per_seed.json").read_text(encoding="utf-8"))["rows"]}
    new = {(c["target"], c["w"], c["column"]): c["counts"][base] for c in cells + controls}
    if old != new:
        raise SystemExit(f"counts differ from table2_per_seed.json: {[k for k in old if old[k] != new.get(k)]}")

    # A setting is a list of cells whose counts differ from Table 2's; the paper prints these.
    others = [f"{d:g},{e:g}" for d, e in SETTINGS[1:]]
    changed = [{"target": c["target"], "w": c["w"], "column": c["column"], "setting": s, "base": c["counts"][base],
                "counts": c["counts"][s]} for c in cells for s in others if c["counts"][s] != c["counts"][base]]

    def worst(settings, keep):
        return max((abs(a - b) for c in cells if keep(c) for s in settings
                    for a, b in zip(c["counts"][s], c["counts"][base])), default=0)

    def oracle_data(c):
        return c["column"] == "data, oracle"
    cut4, cut3 = f"{0.05:g},{1e-4:g}", f"{0.05:g},{1e-3:g}"
    small, large = f"{0.02:g},{1e-5:g}", f"{0.1:g},{1e-5:g}"
    quoted = {
        "exact_two_atom_max_change": exact_range_1d(),
        "max_change_eps_1e-4": worst([cut4], lambda c: True),
        "max_change_eps_1e-3": worst([cut3], lambda c: True),
        "max_change_data_oracle_radii": worst([small, large], oracle_data),
        "max_change_data_oracle_eps_1e-4": worst([cut4], oracle_data),
        "max_change_data_oracle_eps_1e-3": worst([cut3], oracle_data),
        "edge_max_delta_0.1": max(max(c["counts"][large]) for c in cells if c["target"] == "triangle: edge midpoints"),
    }
    # Networks without the tie-centred input at delta = 0.1: seeds with more than 1% of the sources within
    # the ball at some guidance strength at B = 1 and on the triangle (at B = 2, 3 the velocity networks
    # already put mass there at w = 0, where the exact field puts none).
    plain = []
    for col in ("velocity", "data"):
        for label, (folder, var), B in (("two atoms, B=1", COLS_1D[col], 1.0), ("two atoms, B=2", COLS_1D[col], 2.0),
                                        ("two atoms, B=3", COLS_1D[col], 3.0), ("triangle", COLS_2D[col], 2.0)):
            for i, d in enumerate(seed_dirs(folder, var)):
                occ = {}
                for r in R_GRID:
                    try:
                        occ[f"{r:g}"] = occupancy(d, B, r, 0.1, 1e-5)
                    except KeyError:
                        pass  # the triangle grid has fewer strengths
                plain.append({"column": col, "target": label, "seed": i, "counts_by_r": occ})
    quoted["seeds_without_input_above_1pct_B1_triangle"] = sorted(
        {(p["column"], p["target"], p["seed"]) for p in plain if p["target"] in ("two atoms, B=1", "triangle")
         and max(p["counts_by_r"].values()) > 0.01 * N_SRC})
    velocity = seed_dirs(*COLS_1D["velocity"])
    quoted["velocity_B3_w0_counts"] = [occupancy(d, 3.0, 0.0, *BASE) for d in velocity]
    means = [sum(occupancy(d, 3.0, r, *BASE) for d in velocity) / (N_SRC * len(velocity)) for r in R_GRID]
    quoted["velocity_B3_mean_range"] = {"w/w_c": [f"{r:g}" for r in R_GRID], "min": min(means), "max": max(means)}

    def largest_change(keep):
        return max(({"change": abs(a - b), "target": c["target"], "w": c["w"], "column": c["column"], "seed": i,
                     "setting": s, "base": b, "count": a} for c in controls if keep(c) for s in others
                    for i, (a, b) in enumerate(zip(c["counts"][s], c["counts"][base]))), key=lambda m: m["change"])
    quoted["controls_largest_change"] = largest_change(lambda c: True)
    quoted["controls_largest_change_data_oracle"] = largest_change(oracle_data)["change"]
    # The sources of velocity seed 0 within 0.1 of the midpoint at B = 1, 2 w_c, from its final states.
    k = next(i for i, e in enumerate(summary(velocity[0])["eps_out"]) if abs(e / BASE[1] - 1) < 1e-9)
    x = np.load(velocity[0] / "final_states.npz")["L3_B1_r2"][k].astype(float).ravel()
    x = x[np.abs(x) < 0.1]
    quoted["velocity_seed0_B1_2wc_within_0.1"] = {"count": int(len(x)), "min": float(x.min()), "max": float(x.max())}

    OUT.mkdir(parents=True, exist_ok=True)
    meta = {"n_sources": N_SRC, "settings": [{"delta": d, "eps": e} for d, e in SETTINGS],
            "sources": "first 2048 of 16384 shared Gaussian draws, seed 20261021, the same in every seed",
            "count": "sources within delta of the target at eps, seeds 0 to 4 in order"}
    with open(OUT / "table2_radius_cutoff.json", "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps({"meta": meta, "cells": cells, "controls": controls, "changed": changed, "quoted": quoted,
                            "without_input_delta_0.1": plain}, indent=1) + "\n")
    lines = ["# Table 2 at other radii and cutoffs: sources within delta of the target at eps, out of 2048", "",
             "Seeds 0 to 4 in order; the first setting is that of Table 2.", "",
             "| target | w | column | " + " | ".join(f"delta {d:g}, eps {e:g}" for d, e in SETTINGS) + " |",
             "|---|---|---|" + "---|" * len(SETTINGS)]
    lines += [f"| {c['target']} | {c['w']} | {c['column']} | "
              + " | ".join(", ".join(map(str, c["counts"][f"{d:g},{e:g}"])) for d, e in SETTINGS) + " |" for c in cells]
    lines += ["", "## Controls: the rows of Table 2 at w = 0 and 0.9 w_c, not printed in the paper", "", *lines[4:6]]
    lines += [f"| {c['target']} | {c['w']} | {c['column']} | "
              + " | ".join(", ".join(map(str, c["counts"][f"{d:g},{e:g}"])) for d, e in SETTINGS) + " |" for c in controls]
    lines += ["", "## Quoted in the paper", ""] + [f"- {k}: {v}" for k, v in quoted.items()]
    lines += ["", "## Networks without the tie-centred input at delta = 0.1, eps = 1e-5, every stored w/w_c", "",
              "| column | target | seed | counts by w/w_c |", "|---|---|---|---|"]
    lines += [f"| {p['column']} | {p['target']} | {p['seed']} | "
              + ", ".join(f"{r}: {n}" for r, n in p["counts_by_r"].items()) + " |" for p in plain]
    with open(OUT / "table2_radius_cutoff.md", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
