"""Positive control for the exact-field stress test.

See Section sec:intervention-tests.

    uv run --no-sync python -m scripts.theory.stress_positive_control
    python -m scripts.theory.stress_positive_control --translation 0.25 0

The stress test of ``scripts/theory/novelty_interventions.py`` integrates exact fields with a fixed-step
RK4 in the log time s = -log(1-t), 256 (coarse) and 512 (fine) steps per segment, segments ending at
the terminal gaps 1-T = 1e-2, 1e-4, 1e-6, and reports that no sample ends farther than 1% of the
minimum atom separation from an atom. None of its arms has an attracting non-atom candidate, so a
pipeline biased towards the atoms would pass it. This script feeds the same scheme a field that does
have one: guidance applied to the average of two conditional fields on the atoms (+-1, 0) in d=2
(Theorem thm:composition embedded in the plane; the second coordinate decays like e^{-s}), at
B = 1 and w/w_c in {0.9, 1.1, 2, 10}. The exact probabilities of the midpoint come from the stiff
integrator with proof-based stopping rules (results/theory_composition_20261019/summary.json).

The oracle and the RK4 below transcribe ``oracle`` and ``rk4`` of novelty_interventions.py into
NumPy (float64; that file needs torch, which does not load on this machine). Nothing here proves
anything: a fixed-step scheme that detects the blend is consistent with the theorem, and one that
misses it shows that the stress test cannot see attracting ties at that gap.

Per source, each row also compares the fixed-step class with the exact one. The second coordinate
decays like e^{-s} and the first follows the one-dimensional composite, so a source belongs to the
exact basin of the midpoint exactly when its first coordinate lies in the interval
(basin_low, basin_high) of the same summary file (empty when the threshold is not exceeded).
"disagree" counts the sources whose fixed-step endpoint lies within 0.05 of the midpoint but whose
first coordinate is outside the interval, or the converse; "flagged_vs_midpoint_disagree" counts
those flagged by the 1% criterion of the stress test that are not within 0.05 of the midpoint, or
the converse; max_abs_x1/x2_at_midpoint are the largest coordinates of the endpoints within 0.05 of
the midpoint.

Revision 2026-11-25: every configuration is run twice, with the logit coding of
novelty_interventions.py ("logits") and with the algebraically identical blow-up coding of
``oracle_s`` ("blowup"). With the logit coding the scheme reproduces the exact basins, but only
because the captured trajectories reach |x_1| ~ 1e-17 before the step becomes unstable, where the
logits no longer resolve x_1 and the computed field is exactly symmetric. With the blow-up coding
the same scheme ejects every captured trajectory. So the fixed-step stress test does not detect
an attracting tie as such; its agreement in the logit coding is a rounding effect.
Output: results/stress_positive_control_20261125/summary.json (the 20261121 run is kept).

The translation option repeats the 2x and 10x controls on the first 256
sources, with the atoms both centered and translated. A common shift c sends
the exact trajectory x(t) to x(t)+t*c for the same source, so both runs use
the same source-basin mask and measure endpoint distances to their own atoms
and limiting midpoint. It uses the logit coding only (``oracle_s`` assumes atoms
centred at the origin) and writes results/stress_positive_control_20261121/translated.json.
"""
from __future__ import annotations

import argparse
import json
import math
import time
from pathlib import Path

import numpy as np

OUT = Path("results/stress_positive_control_20261125")
OUT_TRANSLATED = Path("results/stress_positive_control_20261121")
GAPS = (1e-2, 1e-4, 1e-6)
EXACT = Path("results/theory_composition_20261019/summary.json")


def softmax(z):
    z = z - z.max(-1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(-1, keepdims=True)


def oracle(x, s, atoms, lp, w):
    """(1+w) * mean_k posterior mean under prior lp[k]  -  w * uniform posterior mean  -  x."""
    eps = math.exp(-s); t = -math.expm1(-s)
    spatial = -0.5 * ((x[:, None, :] - t * atoms[None]) ** 2).sum(-1) / eps ** 2       # (M, N)
    cond = (softmax(spatial[:, None, :] + lp[None]) @ atoms).mean(1)                      # (M, d)
    unc = softmax(spatial) @ atoms
    return (1 + w) * cond - w * unc - x


def oracle_s(x, s, B, w):
    """The same field written in the blow-up coordinate z = t x_1 / eps^2 (atoms (+-1, 0), log-odds
    +-2B). Algebraically identical to ``oracle``, but it keeps resolving x_1 where the logits of
    ``oracle`` lose x_1 to rounding (|x_1| below about 1e-16 eps^2/t)."""
    eps = math.exp(-s); t = -math.expm1(-s)
    z = t * x[:, 0] / eps ** 2
    out = -x.copy()
    out[:, 0] += (1 + w) / 2 * (np.tanh(z + B) + np.tanh(z - B)) - w * np.tanh(z)
    return out


def rk4(f, x, steps, ends):
    """Fixed-step RK4 recording at prescribed end times, as in novelty_interventions.rk4."""
    x = x.copy(); saved = []; start = 0.0
    for end in ends:
        ds = (end - start) / steps
        for i in range(steps):
            s = start + i * ds
            a = f(x, s); b = f(x + ds * a / 2, s + ds / 2)
            c = f(x + ds * b / 2, s + ds / 2); d = f(x + ds * c, s + ds)
            x = x + ds * (a + 2 * b + 2 * c + d) / 6
        saved.append(x.copy()); start = end
    return np.stack(saved)


def exact_row(B: float, ratio: float) -> dict:
    rows = json.loads(EXACT.read_text(encoding="utf-8"))["rows"]
    for r in rows:
        if r["name"] == f"symmetric_B{B:g}_w{ratio:g}wc":
            return r
    raise KeyError((B, ratio))


def exact_probability(B: float, ratio: float) -> float:
    return float(exact_row(B, ratio)["basin_probability"])


def exact_basin(B: float, ratio: float, x1: np.ndarray) -> np.ndarray:
    """Sources whose first coordinate lies in the exact basin interval of the midpoint."""
    r = exact_row(B, ratio)
    lo, hi = r.get("basin_low"), r.get("basin_high")
    if lo is None or hi is None:
        return np.zeros(len(x1), bool)
    return (x1 > lo) & (x1 < hi)


def control_rows(x0, center, ratios, codings=("logits", "blowup")):
    atoms = np.array([[-1.0, 0.0], [1.0, 0.0]]) + center
    sep = 2.0
    ends = np.log(1 / np.array(GAPS))
    rows = []
    B = 1.0
    wc = 1 / math.sinh(B) ** 2
    lp = np.array([[-B, B], [B, -B]])        # log priors on (atom -1, atom +1): log-odds +-2B
    for coding, ratio in [(c, r) for c in codings for r in ratios]:
        w = ratio * wc
        if coding == "logits":
            f = lambda x, s, w=w: oracle(x, s, atoms, lp, w)   # noqa: E731
        else:
            f = lambda x, s, w=w: oracle_s(x, s, B, w)          # noqa: E731
        basin = exact_basin(B, ratio, x0[:, 0])
        for steps in (256, 512):
            with np.errstate(over="ignore", invalid="ignore"):
                P = rk4(f, x0, steps, ends)
            for j, gap in enumerate(GAPS):
                end = P[j]
                finite = np.isfinite(end).all(1)
                near = np.linalg.norm(end[:, None, :] - atoms[None], axis=-1).min(1)
                offset = end - center
                mid = np.linalg.norm(offset, axis=1) < 0.05
                flagged = near > 0.01 * sep
                rows.append({
                    "coding": coding, "B": B, "w_over_wc": ratio, "steps_per_segment": steps, "gap": gap,
                    "dtau": float(ends[0] / steps),
                    "fraction_finite": float(finite.mean()),
                    "fraction_at_midpoint_0.05": float(mid[finite].mean()),
                    "fraction_outside_1pct_minseparation": float(flagged[finite].mean()),
                    "exact_midpoint_probability": exact_probability(B, ratio),
                    "midpoint_count": int(mid.sum()),
                    "exact_basin_count": int(basin.sum()),
                    "disagree": int((mid != basin).sum()),
                    "flagged_vs_midpoint_disagree": int((flagged != mid).sum()),
                    "max_abs_x1_at_midpoint": float(np.abs(offset[mid, 0]).max()) if mid.any() else None,
                    "max_abs_x2_at_midpoint": float(np.abs(offset[mid, 1]).max()) if mid.any() else None,
                })
                print(rows[-1], flush=True)
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--translation", type=float, nargs=2, metavar=("DX", "DY"),
                        help="compare centered and translated controls on 256 matched sources")
    translation = parser.parse_args().translation
    t0 = time.time()
    (OUT if translation is None else OUT_TRANSLATED).mkdir(parents=True, exist_ok=True)
    seed = 20261121
    rng = np.random.default_rng(seed)
    x0 = rng.normal(size=(4096 if translation is None else 256, 2))
    origin = np.zeros(2)
    if translation is None:
        rows = control_rows(x0, origin, (0.9, 1.1, 2.0, 10.0))
        output = OUT / "summary.json"
    else:
        rows = []
        for center in (origin, np.array(translation)):
            for row in control_rows(x0, center, (2.0, 10.0), codings=("logits",)):
                rows.append({"center": center.tolist(), **row})
        output = OUT_TRANSLATED / "translated.json"
    res = {"script": "scripts/theory/stress_positive_control.py", "M": len(x0), "gaps": GAPS,
           "seconds": time.time() - t0, "rows": rows,
           "note": "fixed-step log-time RK4 as in novelty_interventions.py; numerical check, not a proof"}
    if translation is not None:
        res.update(seed=seed, translation=translation)
    output.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(f"wrote {output}")


if __name__ == "__main__":
    main()
