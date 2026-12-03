"""Paper B, panel 2026-12-03 S7: landing of exact->net conditional on the state the exact field hands over.

For every exact->net swap at level s, results/paperB_20261203 records the hand-over state's distances d1 <= d2 to its
two nearest reference images (the state at the first schedule level <= s, where the network takes over). We report,
per model and reference set (seen, unseen), the hand-over ratio d1/d2 and scaled distance d1/sigma, the share of
samples that land (endpoint d1/d2 < 1/3), and landing within bins of the hand-over ratio shared by the two arms, so
that seen and unseen are compared at the same hand-over distance.

    PYTHONPATH=. python -m scripts.mechanism.paperB_handover
"""
from __future__ import annotations

import json
import pathlib

import numpy as np

from scripts.mechanism.paperB_swap import RATIO

E3 = pathlib.Path("results/paperB_20261203")
MODELS = ["sub500s0", "sub500s1", "sub2000", "sub1000", "public"]
ARMS = {"public": ("public_fold0", "public_unseen")}
LEVELS = [2, 1, 0.5, 0.2]
EDGES = [0.0, 0.5, 0.7, 0.8, 0.9, 1.0001]


def main():
    res = {}
    L = ["# Hand-over state and landing of exact->net (paper B, panel 2026-12-03, S7)", "",
         "Hand-over: state at the first schedule level <= s. Lands: endpoint d1/d2 < 1/3.", "",
         "| model | s | sigma_h | arm | median d1/d2 at hand-over | median d1/sigma_h | lands | lands by hand-over d1/d2 bin "
         + " ".join(f"[{a:g},{b:.3g})" for a, b in zip(EDGES[:-1], EDGES[1:])) + " |", "|---|---|---|---|---|---|---|---|"]
    for m in MODELS:
        seen, unseen = ARMS.get(m, (f"{m}_seen", f"{m}_unseen"))
        zs = {arm: np.load(E3 / run / "swap_per_sample.npz") for arm, run in (("seen", seen), ("unseen", unseen))}
        res[m] = {}
        for s in LEVELS:
            k = f"exact2net@{s:g}"
            row = {}
            for arm, z in zs.items():
                hr = z[f"{k}:handover_d1"] / z[f"{k}:handover_d2"]
                sh = float(z[f"{k}:handover_sigma"])
                land = z[f"{k}:d1"] / z[f"{k}:d2"] < RATIO
                b = np.digitize(hr, EDGES) - 1
                bins = [[int(np.sum(b == i)), float(np.mean(land[b == i])) if np.any(b == i) else None]
                        for i in range(len(EDGES) - 1)]
                row[arm] = {"sigma_h": sh, "ratio_median": float(np.median(hr)),
                            "scaled_d1_median": float(np.median(z[f"{k}:handover_d1"] / sh)),
                            "lands": float(np.mean(land)), "bins": bins}
                L.append(f"| {m} | {s:g} | {sh:.3g} | {arm} | {row[arm]['ratio_median']:.3f} | "
                         f"{row[arm]['scaled_d1_median']:.2f} | {row[arm]['lands']:.3f} | "
                         + " ".join("--" if v is None else f"{v:.2f} (n={n})" for n, v in bins) + " |")
            res[m][f"{s:g}"] = row
    (E3 / "HANDOVER.json").write_text(json.dumps({"edges": EDGES, "models": res}, indent=1), encoding="utf-8")
    (E3 / "HANDOVER.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
