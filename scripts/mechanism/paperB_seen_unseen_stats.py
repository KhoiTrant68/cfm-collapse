"""Paper B, panel 2026-12-03: paired seen-minus-unseen statistics from the stored swap runs.

R7   =L (net->exact lands on the learned endpoint's nearest reference image) per swap level s, seen and unseen,
     their difference, and a paired bootstrap 95% interval over the 500 latents (the two arms share the network,
     the latents and the learned trajectory; only the reference set of the exact field differs). The same for the
     half-landing level of exact->net (s where half of the samples end on-atom, log-s interpolation).
S2   the state readout: share of samples whose state x_i at the swap level already has the learned endpoint's
     nearest reference image as its own nearest reference image (the exact posterior's argmax at the state).
S3   half-landing level, seen and unseen, under the four on-atom criteria (d1/d2 < 0.2, 1/3, 0.5; d1 < d_abs) and
     the two time axes (nominal s; geometric mean of the bracketing schedule levels).
R10  per-run values: the two 500-image training runs, and latent seeds 0 and 1 of every model (seen reference).
R9   if results/paperB_20261203 holds the five seen folds of the public model, their spread (=L and half-landing).

Writes results/paperB_20261203/SEEN_UNSEEN_STATS.md and .json.

    PYTHONPATH=. python -m scripts.mechanism.paperB_seen_unseen_stats
"""
from __future__ import annotations

import json
import math
import pathlib

import numpy as np

from scripts.mechanism.paperB_swap import RATIO, crossing, effective_levels

SW = pathlib.Path("results/paperB_20261201")
E3 = pathlib.Path("results/paperB_20261203")
B = 4000
SEED = 20261203
ORDER = ["sub500s0", "sub500s1", "sub2000", "sub1000", "public"]
NAME = {"sub500s0": "500, first", "sub500s1": "500, second", "sub2000": "2000", "sub1000": "1000, 0.5 Mimg",
        "public": "public (50000)"}
SEEN = {"public": "e1_public_seen1000"}
THR = {"0.2": 0.2, "1/3": RATIO, "0.5": 0.5}


def load(m, arm):
    return np.load(SW / (SEEN.get(m, f"e2_{m}_seed0") if arm == "seen" else f"e1_{m}_unseen") / "swap_per_sample.npz")


def eqL(z, s):
    return (z[f"net2exact@{s:g}:nn"] == z["learned:nn"]).astype(float)


def state_eq(z, s):
    sig = np.asarray(z["sigma"], float)
    k = int(np.nonzero(sig <= s)[0].min()) if np.any(sig <= s) else len(sig) - 1
    return (z["learned:proxyX_nn"][:, k] == z["learned:nn"]).astype(float)


def on_curves(z, swaps, crit, d_abs):
    out = []
    for s in swaps:
        d1, d2 = z[f"exact2net@{s:g}:d1"], z[f"exact2net@{s:g}:d2"]
        off = d1 >= d_abs if crit == "abs" else d1 / d2 >= THR[crit]
        out.append(~off)
    return np.stack(out).astype(float)          # (levels, n)


def half(axis, curve):
    v, st = crossing(axis, curve, 0.5, True)
    if st == "reached_at_max_s":
        return float(axis.max()), ">="
    if st == "not_reached":
        return float(axis.min()), "<"
    return float(v), "="


def ci(x):
    lo, hi = np.percentile(x, [2.5, 97.5])
    return [float(lo), float(hi)]


def main():
    rng = np.random.default_rng(SEED)
    z5 = load("sub500s0", "seen")
    r5 = z5["learned:d1"] / z5["learned:d2"]
    d_abs = 2.0 * float(np.median(z5["learned:d1"][r5 < RATIO]))   # as in paperB_robustness_20261130 (R10)
    res = {"d_abs": d_abs, "bootstrap": {"B": B, "seed": SEED}, "models": {}}
    for m in ORDER:
        a, b = load(m, "seen"), load(m, "unseen")
        assert np.array_equal(a["label"], b["label"])
        n = len(a["label"])
        swaps = np.asarray(a["swap_sigmas"], float)
        axes = {"nominal": swaps, "effective": np.array([x["s_eff"] for x in effective_levels(np.asarray(a["sigma"], float), swaps)])}
        idx = rng.integers(0, n, size=(B, n))
        r = {"n": n, "learned_new": float(np.mean(a["learned:d1"] / a["learned:d2"] >= RATIO)), "eqL": [], "state": [],
             "landing": {}}
        for s in swaps:
            ea, eb = eqL(a, s), eqL(b, s)
            sa, sb = state_eq(a, s), state_eq(b, s)
            bd = ea[idx].mean(1) - eb[idx].mean(1)
            r["eqL"].append({"s": float(s), "seen": float(ea.mean()), "unseen": float(eb.mean()),
                             "diff": float(ea.mean() - eb.mean()), "ci": ci(bd)})
            r["state"].append({"s": float(s), "seen": float(sa.mean()), "unseen": float(sb.mean())})
        for crit in list(THR) + ["abs"]:
            ca, cb = on_curves(a, swaps, crit, d_abs), on_curves(b, swaps, crit, d_abs)
            for ax, sax in axes.items():
                va, ta = half(sax, ca.mean(1)); vb, tb = half(sax, cb.mean(1))
                bl = []
                for j in range(B):
                    xa = half(sax, ca[:, idx[j]].mean(1))[0]; xb = half(sax, cb[:, idx[j]].mean(1))[0]
                    bl.append(math.log(xa) - math.log(xb))
                r["landing"][f"{crit}|{ax}"] = {"seen": [va, ta], "unseen": [vb, tb],
                                                "log_ratio": math.log(va) - math.log(vb), "log_ratio_ci": ci(np.array(bl))}
        res["models"][m] = r
    # R10: per-run values (seen reference): latent seeds 0 and 1, and the two 500-image training runs
    runs = {}
    for m in ORDER:
        for seed in (0, 1):
            z = np.load(SW / f"e2_{m}_seed{seed}" / "swap_per_sample.npz")
            swaps = np.asarray(z["swap_sigmas"], float)
            on = on_curves(z, swaps, "1/3", d_abs).mean(1)
            runs[f"{m}|seed{seed}"] = {"eqL": {f"{s:g}": float(eqL(z, s).mean()) for s in swaps},
                                       "half_land": half(swaps, on),
                                       "learned_new": float(np.mean(z["learned:d1"] / z["learned:d2"] >= RATIO))}
    res["runs"] = runs
    # R9: seen folds of the public model, if E3 has run
    folds = {}
    for k in range(5):
        p = E3 / f"public_fold{k}" / "swap_per_sample.npz"
        if p.exists():
            z = np.load(p)
            swaps = np.asarray(z["swap_sigmas"], float)
            folds[f"fold{k}"] = {"eqL": {f"{s:g}": float(eqL(z, s).mean()) for s in swaps},
                                 "half_land": half(swaps, on_curves(z, swaps, "1/3", d_abs).mean(1))}
    res["public_folds"] = folds
    # S6: the public model's unseen arm with the deduplicated test set, against seen fold 0, paired over latents
    p = E3 / "public_dedup" / "swap_per_sample.npz"
    if p.exists():
        zd, za = np.load(p), load("public", "seen")
        swaps = np.asarray(zd["swap_sigmas"], float)
        idx = np.random.default_rng(SEED + 1).integers(0, len(zd["label"]), size=(B, len(zd["label"])))
        dd = {"eqL": [], "half_land": half(swaps, on_curves(zd, swaps, "1/3", d_abs).mean(1))}
        for s in swaps:
            ea, eb = eqL(za, s), eqL(zd, s)
            dd["eqL"].append({"s": float(s), "seen": float(ea.mean()), "dedup": float(eb.mean()),
                              "diff": float(ea.mean() - eb.mean()), "ci": ci(ea[idx].mean(1) - eb[idx].mean(1))})
        res["public_dedup"] = dd
    E3.mkdir(parents=True, exist_ok=True)
    (E3 / "SEEN_UNSEEN_STATS.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    L = ["# Paired seen-minus-unseen statistics (paper B, panel 2026-12-03)", "",
         f"Paired bootstrap over latents, B={B}, seed {SEED}. d_abs = {d_abs:.3f}.", "",
         "## =L and state readout, seen / unseen, difference [95% CI]", "",
         "| model | s | =L seen | =L unseen | diff [CI] | state seen | state unseen |", "|---|---|---|---|---|---|---|"]
    for m in ORDER:
        for e, st in zip(res["models"][m]["eqL"], res["models"][m]["state"]):
            L.append(f"| {NAME[m]} | {e['s']:g} | {e['seen']:.3f} | {e['unseen']:.3f} | {e['diff']:+.3f} "
                     f"[{e['ci'][0]:+.3f}, {e['ci'][1]:+.3f}] | {st['seen']:.3f} | {st['unseen']:.3f} |")
    L += ["", "## Half-landing level, seen / unseen, log ratio [95% CI] (criterion | axis)", "",
          "| model | criterion | seen | unseen | log(seen/unseen) [CI] |", "|---|---|---|---|---|"]
    for m in ORDER:
        for k, v in res["models"][m]["landing"].items():
            L.append(f"| {NAME[m]} | {k} | {v['seen'][1]}{v['seen'][0]:.3g} | {v['unseen'][1]}{v['unseen'][0]:.3g} | "
                     f"{v['log_ratio']:+.2f} [{v['log_ratio_ci'][0]:+.2f}, {v['log_ratio_ci'][1]:+.2f}] |")
    L += ["", "## Per-run values (seen reference)", "", "| run | new | =L s=5 | =L s=1 | =L s=0.5 | half-land |",
          "|---|---|---|---|---|---|"]
    for k, v in runs.items():
        L.append(f"| {k} | {v['learned_new']:.3f} | {v['eqL']['5']:.3f} | {v['eqL']['1']:.3f} | {v['eqL']['0.5']:.3f} | "
                 f"{v['half_land'][1]}{v['half_land'][0]:.3g} |")
    if folds:
        L += ["", "## Public model, five disjoint seen folds (1000 per class)", "",
              "| fold | =L s=5 | =L s=1 | =L s=0.5 | half-land |", "|---|---|---|---|---|"]
        for k, v in folds.items():
            L.append(f"| {k} | {v['eqL']['5']:.3f} | {v['eqL']['1']:.3f} | {v['eqL']['0.5']:.3f} | "
                     f"{v['half_land'][1]}{v['half_land'][0]:.3g} |")
    if "public_dedup" in res:
        dd = res["public_dedup"]
        L += ["", "## Public model, deduplicated unseen reference (prepare_e3), against seen fold 0", "",
              f"half-land {dd['half_land'][1]}{dd['half_land'][0]:.3g}", "",
              "| s | =L seen | =L dedup | diff [CI] |", "|---|---|---|---|"]
        for e in dd["eqL"]:
            L.append(f"| {e['s']:g} | {e['seen']:.3f} | {e['dedup']:.3f} | {e['diff']:+.3f} "
                     f"[{e['ci'][0]:+.3f}, {e['ci'][1]:+.3f}] |")
    (E3 / "SEEN_UNSEEN_STATS.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
