"""Per-seed counts of the sources that end at the target blend under the learned guided label averages.

Table tab:learned-perseed prints the counts; Table 2 below is Table tab:learned-main.

Reads the stored per-seed summaries and final states of the learned guided label averages and writes,
for every learned cell of Table 2, the number of the 2048 shared sources (the first 2048 of the
16384 Gaussian draws with seed 20261021) that end within delta = 0.05 of the target at eps = 1e-5.
It also recomputes the mean and population standard deviation printed in Table 2, so the table can
be checked against these counts, and counts the same 2048 sources under the exact field: for the
two atoms, the sources inside the exact finite-eps interval (eps = 1e-5, delta = 0.05) of
learned_composition_20261021/exact; for the triangle, the first 2048 of the 4096 exact endpoint
classes of learned_composition_2d_20261021/exact. The one-dimensional sources are regenerated with
torch and checked against the stored end states: every learned 1-D flow map is monotone, so the end
states of every stored run must be ordered in the regenerated sources. The last part of the output
gives, over the full grid of Table tab:learned-composition, the largest difference between a seed
and the exact count, which Section 7 and the caption of tab:learned-perseed quote.

Sources:
  two atoms (B = 1): results/learned_composition_20261021/{cfm_v,cfm_x_s}_seed*/summary.json and
                     results/composition_ablation_20261105/{cfm_v_s,cfm_x}_seed*/summary.json
  triangle (B = 2):  results/learned_composition_2d_20261021/{cfm_v,cfm_x_s}_seed*/ and
                     results/composition_ablation_2d_20261105/{cfm_v_s,cfm_x}_seed*/summary.json
  edge midpoints:    counted from final_states.npz of results/learned_composition_2d_20261021.

Output: results/paperA_rev_20261209/table2_per_seed.{json,md}
Usage:  uv run --no-project --with numpy --with torch python scripts/theory/table2_per_seed.py
"""
import json
from pathlib import Path

import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "results"
OUT = RES / "paperA_rev_20261209"
EPS = 1e-5
DELTA = 0.05
N_SRC = 2048
N_DRAWS, SOURCE_SEED = 16384, 20261021
R_GRID = (0.0, 0.5, 0.8, 0.9, 1.0, 1.1, 1.2, 1.5, 2.0, 5.0, 10.0)   # two atoms; the triangle has no 0.8, 1.0, 1.2, 1.5

# Table 2 columns -> (folder, variant) for the two-atom and the triangle rows.
COLS_1D = {
    "velocity": ("learned_composition_20261021", "cfm_v"),
    "velocity, oracle": ("composition_ablation_20261105", "cfm_v_s"),
    "data": ("composition_ablation_20261105", "cfm_x"),
    "data, oracle": ("learned_composition_20261021", "cfm_x_s"),
}
COLS_2D = {
    "velocity": ("learned_composition_2d_20261021", "cfm_v"),
    "velocity, oracle": ("composition_ablation_2d_20261105", "cfm_v_s"),
    "data": ("composition_ablation_2d_20261105", "cfm_x"),
    "data, oracle": ("learned_composition_2d_20261021", "cfm_x_s"),
}


def seed_dirs(folder, variant):
    return sorted((RES / folder).glob(f"{variant}_seed[0-9]"))


def occ_from_summary(d, arm, B, r, key):
    s = json.loads((d / "summary.json").read_text())
    if s.get("n_sources") != N_SRC or s.get("source_seed") != 20261021:
        raise ValueError(f"{d}: unexpected sources {s.get('n_sources')}, {s.get('source_seed')}")
    for a in s["arms"]:
        if a["arm"] == arm and float(a["B"]) == B and float(a["r"]) == r:
            for e in a["by_eps"]:
                if abs(e["eps"] - EPS) < 1e-12:
                    return e[key]
    raise KeyError(f"{d}: arm {arm}, B={B}, r={r} at eps {EPS} not found")


def count(frac):
    c = frac * N_SRC
    if abs(c - round(c)) > 1e-6:
        raise ValueError(f"fraction {frac} is not a count out of {N_SRC}")
    return int(round(c))


def edge_counts(d, arm_name):
    s = json.loads((d / "summary.json").read_text())
    atoms = np.asarray(s["atoms"], dtype=float)
    eps_out = [float(e) for e in s["eps_out"]]
    k = min(range(len(eps_out)), key=lambda i: abs(eps_out[i] - EPS))
    x = np.load(d / "final_states.npz")[arm_name][k].astype(float)  # (2048, 2)
    mids = [(atoms[i] + atoms[j]) / 2 for i in range(len(atoms)) for j in range(i + 1, len(atoms))]
    dist = np.min(np.stack([np.linalg.norm(x - m, axis=1) for m in mids]), axis=0)
    return int(np.sum(dist < DELTA))


def summarise(counts):
    f = np.asarray(counts, dtype=float) / N_SRC
    return {"counts": counts, "mean": float(f.mean()), "pop_sd": float(f.std(ddof=0)),
            "max": int(max(counts))}


def sources_1d():
    """The 2048 shared one-dimensional sources, as drawn in learned_composition.py."""
    gen = torch.Generator().manual_seed(SOURCE_SEED)
    return torch.randn(N_DRAWS, generator=gen).double()[:N_SRC].numpy()


def check_sources_1d(x0):
    """The stored 1-D end states are monotone in the regenerated sources (the flow maps are monotone).

    Only the runs of learned_composition_20261021 store end states. With the right sources the 610
    stored arrays hold one pair out of order (cfm_v seed 0, B = 2, r = 1.1, a source at the
    separatrix); with other sources every array holds hundreds. An array with more than two
    violations stops the script."""
    order = np.argsort(x0)
    arrays, total = 0, 0
    for folder, var in sorted(set(COLS_1D.values())):
        for d in seed_dirs(folder, var):
            if not (d / "final_states.npz").exists():
                continue
            s = json.loads((d / "summary.json").read_text())
            k = min(range(len(s["eps_out"])), key=lambda i: abs(float(s["eps_out"][i]) - EPS))
            z = np.load(d / "final_states.npz")
            for key in z.files:
                bad = int(np.sum(np.diff(z[key][k].astype(float)[order]) < -1e-3))
                if bad > 2:
                    raise ValueError(f"{d}/{key}: {bad} order violations; the regenerated sources differ")
                arrays, total = arrays + 1, total + bad
    return {"arrays_checked": arrays, "order_violations": total}


def exact_count_1d(x0, B, r):
    rows = json.loads((RES / "learned_composition_20261021/exact/summary.json").read_text())["rows"]
    row = next(x for x in rows if x["arm"] == "E4" and float(x["B"]) == B and float(x["r"]) == r)
    f = next(f for f in row["finite"] if abs(f["eps"] - EPS) < 1e-12 and abs(f["delta"] - DELTA) < 1e-12)
    lo, hi = f["interval"]
    return int(np.sum((x0 > lo) & (x0 < hi))) if hi > lo else 0


def exact_count_2d(r):
    z = np.load(RES / "learned_composition_2d_20261021/exact/exact_classes.npz")
    return int(np.sum(z[f"classes_r{r:g}"][:N_SRC] == 3))


def seed_counts(folder, var, B, r):
    """Per-seed counts of the L3 arm (label averaging) at B (None: the triangle) and r = w / w_c."""
    out = []
    for d in seed_dirs(folder, var):
        s = json.loads((d / "summary.json").read_text())
        for a in s["arms"]:
            if a["arm"] == "L3" and (B is None or float(a["B"]) == B) and float(a["r"]) == r:
                e = next(e for e in a["by_eps"] if abs(e["eps"] - EPS) < 1e-12)
                out.append(count(e[f"occ_{DELTA}"]))
    return out


def grid_differences(x0):
    """Seed minus exact count over the full grid, for the tie-centred data and velocity networks."""
    grid = []
    for label, folders in (("data, oracle", (COLS_1D["data, oracle"], COLS_2D["data, oracle"])),
                           ("velocity, oracle", (COLS_1D["velocity, oracle"], COLS_2D["velocity, oracle"]))):
        (f1, v1), (f2, v2) = folders
        for B in (1.0, 2.0, 3.0):
            for r in R_GRID:
                c = seed_counts(f1, v1, B, r)
                if c:
                    e = exact_count_1d(x0, B, r)
                    grid.append({"column": label, "target": f"two atoms, B={B:g}", "r": r, "exact": e,
                                 "counts": c, "diff": [x - e for x in c]})
        for r in R_GRID:
            c = seed_counts(f2, v2, None, r)
            if c:
                e = exact_count_2d(r)
                grid.append({"column": label, "target": "triangle, B=2: centre", "r": r, "exact": e,
                             "counts": c, "diff": [x - e for x in c]})
    return grid


def max_abs(grid, column, targets, skip=()):
    """Largest |seed - exact| over the rows of `column` whose target is in `targets`; `skip` lists
    (target, r, seed index) cells to leave out."""
    m = 0
    for g in grid:
        if g["column"] == column and g["target"] in targets:
            for i, d in enumerate(g["diff"]):
                if (g["target"], g["r"], i) not in skip:
                    m = max(m, abs(d))
    return m


def main():
    x0 = sources_1d()
    source_check = check_sources_1d(x0)
    rows = []
    # Every row of Table 2 (the B = 2, B = 3 and triangle 5, 10 w_c rows were added in the 2026-12-10
    # revision, the controls at w = 0 and 0.9 w_c, where the exact field never blends, on 2026-12-23).
    for B, r in ((1, 0), (1, 0.9), (1, 2), (1, 5), (2, 0), (2, 0.9), (2, 2), (3, 0), (3, 0.9), (3, 2), (3, 5)):
        for col, (folder, var) in COLS_1D.items():
            c = [count(occ_from_summary(d, "L3", float(B), float(r), f"occ_{DELTA}"))
                 for d in seed_dirs(folder, var)]
            rows.append({"target": f"two atoms, B={B}: midpoint", "w": f"{r}w_c", "column": col,
                         "source": f"{folder}/{var}", "exact": exact_count_1d(x0, float(B), float(r)),
                         **summarise(c)})
    for r in (0, 0.9, 2, 5, 10):
        for col, (folder, var) in COLS_2D.items():
            c = [count(occ_from_summary(d, "L3", 2.0, float(r), f"occ_{DELTA}")) for d in seed_dirs(folder, var)]
            rows.append({"target": "triangle, B=2: centre", "w": f"{r}w_c", "column": col,
                         "source": f"{folder}/{var}", "exact": exact_count_2d(float(r)), **summarise(c)})
    for r in (0, 0.9, 2, 5):
        for col in ("velocity", "data, oracle"):
            folder, var = COLS_2D[col]
            c = [edge_counts(d, f"L3_r{r}") for d in seed_dirs(folder, var)]
            rows.append({"target": "triangle: edge midpoints", "w": f"{r}w_c", "column": col,
                         "source": f"{folder}/{var} final_states", **summarise(c)})
    grid = grid_differences(x0)
    two12 = ("two atoms, B=1", "two atoms, B=2")
    tri = ("triangle, B=2: centre",)
    b3 = ("two atoms, B=3",)
    seed0_b3 = [g for g in grid if g["column"] == "data, oracle" and g["target"] == "two atoms, B=3"]
    tol = {
        # Table 19 caption: the rows of Table 2 at B in {1, 2} and the triangle centre at 2 w_c.
        "data_oracle_table2_max": max(abs(r["counts"][i] - r["exact"]) for r in rows
                                      if r["column"] == "data, oracle" and "exact" in r
                                      and (r["target"].startswith(("two atoms, B=1", "two atoms, B=2"))
                                           or (r["target"].startswith("triangle") and r["w"] == "2w_c"))
                                      for i in range(len(r["counts"]))),
        # B = 3, every seed but seed 0, every r.
        "data_oracle_B3_max_without_seed0": max_abs(grid, "data, oracle", b3,
                                                    skip={("two atoms, B=3", g["r"], 0) for g in seed0_b3}),
        "data_oracle_B3_seed0_zero_up_to_r": max(g["r"] for g in seed0_b3 if all(
            h["counts"][0] == 0 for h in seed0_b3 if h["r"] <= g["r"])),
        "data_oracle_B12_max": max_abs(grid, "data, oracle", two12),
        "data_oracle_triangle_max": max_abs(grid, "data, oracle", tri),
        "data_oracle_triangle_max_without_seed0_5wc": max_abs(grid, "data, oracle", tri,
                                                              skip={("triangle, B=2: centre", 5.0, 0)}),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    meta = {"eps": EPS, "delta": DELTA, "n_sources": N_SRC,
            "sources": "first 2048 of 16384 shared Gaussian draws, seed 20261021, the same in every seed",
            "exact": "exact field on the same sources: two atoms, inside the finite-eps interval at eps, delta;"
                     " triangle, endpoint class 3 of the first 2048 exact sources",
            "source_check": source_check}
    with open(OUT / "table2_per_seed.json", "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps({"meta": meta, "rows": rows, "grid": grid, "tolerances": tol}, indent=1) + "\n")
    lines = ["# Table 2 per seed: sources within 0.05 of the target at eps = 1e-5, out of 2048", "",
             "| target | w | column | exact | seed counts | mean ± pop. sd |", "|---|---|---|---|---|---|"]
    for row in rows:
        lines.append(f"| {row['target']} | {row['w']} | {row['column']} | {row.get('exact', '--')} | "
                     f"{', '.join(str(c) for c in row['counts'])} | "
                     f"{row['mean']:.3f} ± {row['pop_sd']:.3f} |")
    lines += ["", "## Seed minus exact count on the same sources, full grid", "",
              "| column | target | r = w/w_c | exact | seed counts | seed - exact |", "|---|---|---|---|---|---|"]
    for g in grid:
        lines.append(f"| {g['column']} | {g['target']} | {g['r']:g} | {g['exact']} | "
                     f"{', '.join(str(c) for c in g['counts'])} | {', '.join(f'{d:+d}' for d in g['diff'])} |")
    lines += ["", "## Largest differences quoted in the paper (sources out of 2048)", ""]
    lines += [f"- {k}: {v}" for k, v in tol.items()]
    with open(OUT / "table2_per_seed.md", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
