"""Negative scales at which the negative-prompt recipe with an unconditional base blends two training examples.

See Section sec:conjunction and Appendix apx:negprompt.

Recipe: v_unc + s (v_pos - v_unc) - s_neg (v_neg - v_unc). At the midpoint z of two atoms a, b with
nn(z) = {a, b}, only the restricted log-odds B(p) of (eq:tie-logodds) enter, and the profile
equation (eq:tie-profile) is F(zeta) = sum_k c_k tanh(zeta + B(p_k)) = 0 with

    c_unc = 1 - s + s_neg  at B(p_unc) = 0,   c_pos = s  at B(p_pos),   c_neg = -s_neg  at B(p_neg).

A zero of F with F' < 0 is a sink profile: the midpoint then has positive probability
(Theorem thm:composition(c) in one dimension; Theorem thm:spectral at hyperbolic profiles); when
every zero is simple with F' > 0 the probability is zero (Theorem thm:spectral(c)).

F is affine in s_neg: F = A(zeta) + s_neg D(zeta) with A = (1 - s) tanh(zeta) + s tanh(zeta + B_pos)
and D = tanh(zeta) - tanh(zeta + B_neg) < 0 for B_neg > 0. So zeta is a profile exactly when
s_neg = G(zeta) := -A(zeta)/D(zeta), and at such a zeta F' = -D G', which has the sign of G'.
A sink exists at s_neg exactly when s_neg = G(zeta) at some zeta where G decreases. The blending
set of s_neg is therefore the union of the ranges of G over its decreasing runs; the script
evaluates G on a fine grid and reports that union, then checks it pointwise with a root finder.
It also scans equal scales s = s_neg on a grid of step 0.01.

Output: results/paperA_rev_20261209/negative_prompt_region.{json,md}
Usage:  uv run --no-project --with numpy --with scipy python scripts/theory/negative_prompt_region.py
"""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "results" / "paperA_rev_20261209"
ZETA = np.linspace(-30.0, 30.0, 600001)


def blend_intervals(s, b_pos, b_neg):
    A = (1.0 - s) * np.tanh(ZETA) + s * np.tanh(ZETA + b_pos)
    D = np.tanh(ZETA) - np.tanh(ZETA + b_neg)
    # D -> 0 like e^{-2|zeta|}; below 1e-9 the quotient is rounding noise (it produced spurious
    # decreasing runs near s_neg ~ 1e12), and the true decreasing runs of G lie well inside.
    ok = D < -1e-9
    G = np.where(ok, -A / np.where(ok, D, -1.0), np.nan)
    dec = np.diff(G) < 0  # False wherever a NaN is involved
    edges = np.diff(np.concatenate(([0], dec.astype(np.int8), [0])))
    starts, ends = np.nonzero(edges == 1)[0], np.nonzero(edges == -1)[0]
    # a run covers dec[st:e], i.e. G[st..e]; G decreases on it, so its range is [G[e], G[st]]
    runs = [(max(float(G[e]), 0.0), float(G[st])) for st, e in zip(starts, ends) if G[st] > 0]
    runs.sort()
    merged = []
    for lo, hi in runs:
        if merged and lo <= merged[-1][1] + 1e-9:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))
    return merged


def has_sink(s, s_neg, b_pos, b_neg):
    c = np.array([1.0 - s + s_neg, s, -s_neg])
    b = np.array([0.0, b_pos, b_neg])
    z = np.linspace(-30.0, 30.0, 60001)
    F = np.tanh(z[:, None] + b) @ c
    for i in np.nonzero(np.sign(F[:-1]) * np.sign(F[1:]) < 0)[0]:
        r = brentq(lambda x: float(np.tanh(x + b) @ c), z[i], z[i + 1], xtol=1e-14)
        if float((1.0 / np.cosh(r + b) ** 2) @ c) < 0:
            return True
    return False


def equal_scale_set(b_pos, b_neg, grid):
    """Grid values of s at which s_neg = s blends, merged into runs of consecutive grid points."""
    hits = [s for s in grid if any(lo <= s <= hi for lo, hi in blend_intervals(s, b_pos, b_neg))]
    runs = []
    step = grid[1] - grid[0]
    for s in hits:
        if runs and s - runs[-1][1] <= step * 1.5:
            runs[-1][1] = float(s)
        else:
            runs.append([float(s), float(s)])
    return runs


def main():
    pairs = [(2.0, 0.25), (2.0, 1.0), (3.0, 0.5)]
    s_grid = [0.5, 0.91, 1.0, 1.5, 2.0, 3.0, 5.0, 7.5, 10.0]
    rows, checks, equal = [], [], []
    for b_pos, b_neg in pairs:
        for s in s_grid:
            iv = blend_intervals(s, b_pos, b_neg)
            # pointwise check inside, just below and just above each interval
            ok = True
            for lo, hi in iv:
                mid = 0.5 * (lo + hi)
                ok &= has_sink(s, mid, b_pos, b_neg)
                if lo > 1e-6:
                    ok &= not has_sink(s, lo * 0.98, b_pos, b_neg)
                ok &= not has_sink(s, hi * 1.02, b_pos, b_neg)
            rows.append({"B_pos": b_pos, "B_neg": b_neg, "s": s,
                         "s_neg_intervals": [[lo, hi] for lo, hi in iv],
                         "ratio_intervals": [[lo / s, hi / s] for lo, hi in iv],
                         "pointwise_check": bool(ok)})
        grid = np.round(np.arange(0.05, 10.0 + 1e-9, 0.01), 2)
        runs = equal_scale_set(b_pos, b_neg, grid)
        equal.append({"B_pos": b_pos, "B_neg": b_neg, "grid": "0.05:0.01:10",
                      "s_runs_where_s_neg_equal_s_blends": runs})
        for s in (3.0, 5.0, 7.5):
            checks.append({"B_pos": b_pos, "B_neg": b_neg, "s": s, "s_neg": s,
                           "sink": has_sink(s, s, b_pos, b_neg)})
    checks.append({"B_pos": 2.0, "B_neg": 0.25, "s": 0.91, "s_neg": 4.0,
                   "sink": has_sink(0.91, 4.0, 2.0, 0.25)})
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "negative_prompt_region.json", "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps({"rows": rows, "equal_scales": equal, "checks": checks}, indent=1) + "\n")
    lines = ["# Values of s_neg with a sink profile (midpoint blends), unconditional-base negative recipe",
             "", "| B(p_pos) | B(p_neg) | s | s_neg interval(s) | s_neg / s | pointwise check |",
             "|---|---|---|---|---|---|"]
    for r in rows:
        iv = "; ".join(f"[{lo:.3f}, {hi:.3f}]" for lo, hi in r["s_neg_intervals"]) or "none"
        rq = "; ".join(f"[{lo:.3f}, {hi:.3f}]" for lo, hi in r["ratio_intervals"]) or ""
        lines.append(f"| {r['B_pos']} | {r['B_neg']} | {r['s']} | {iv} | {rq} | {r['pointwise_check']} |")
    lines += ["", "## Equal scales s_neg = s (grid 0.05:0.01:10)", "",
              "| B(p_pos) | B(p_neg) | s where s_neg = s blends |", "|---|---|---|"]
    for e in equal:
        rr = "; ".join(f"[{a:.2f}, {b:.2f}]" for a, b in e["s_runs_where_s_neg_equal_s_blends"]) or "none"
        lines.append(f"| {e['B_pos']} | {e['B_neg']} | {rr} |")
    lines += ["", "| B(p_pos) | B(p_neg) | s | s_neg | sink |", "|---|---|---|---|---|"]
    for c in checks:
        lines.append(f"| {c['B_pos']} | {c['B_neg']} | {c['s']} | {c['s_neg']} | {c['sink']} |")
    with open(OUT / "negative_prompt_region.md", "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
