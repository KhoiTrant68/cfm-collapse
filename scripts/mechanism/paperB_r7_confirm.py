"""Paper B, re-review 2026-12-07 (R7): the confirmatory seen/unseen test on the public model against the margins
fixed beforehand in results/paperB_rr_20261207/PREREG.json (paperB_r7_prereg.py).

Runs: results/paperB_rr_20261207/public_{seen,unseen}_s2 (run_paperB_r7.sh; latent seed 2, 2000 latents). The two
arms share network, latents and learned trajectory, so the paired bootstrap draws the same latent indices in both
(B and generator seed from PREREG). Quantities, criteria and d_abs are those of paperB_paired_all_levels.py.
Every informative cell is tested (paired 95% interval inside [-m, m]) and reported; the other cells are reported
as a resolution only. Writes results/paperB_rr_20261207/CONFIRM.{json,md}.

    PYTHONPATH=. /mnt/data/khoitm8/envs/bench/bin/python -m scripts.mechanism.paperB_r7_confirm
"""
from __future__ import annotations

import datetime
import json
import math
import pathlib

import numpy as np

from scripts.mechanism.paperB_seen_unseen_stats import ci, effective_levels, eqL, half, on_curves

OUT = pathlib.Path("results/paperB_rr_20261207")
CRITS = ["0.2", "1/3", "0.5", "abs"]
AXES = ["nominal", "effective"]


def main():
    pre = json.loads((OUT / "PREREG.json").read_text())
    written = datetime.datetime.strptime(pre["written"], "%Y-%m-%d %H:%M:%S UTC").replace(tzinfo=datetime.timezone.utc)
    a = np.load(OUT / "public_seen_s2" / "swap_per_sample.npz")
    b = np.load(OUT / "public_unseen_s2" / "swap_per_sample.npz")
    for r in ("public_seen_s2", "public_unseen_s2"):
        t = datetime.datetime.fromtimestamp((OUT / r / "swap_per_sample.npz").stat().st_mtime, datetime.timezone.utc)
        assert t > written, f"{r} is older than PREREG.json"
    assert np.array_equal(a["label"], b["label"])
    n = len(a["label"])
    assert n == pre["design"]["n_latents"], n
    d_abs = json.loads(pathlib.Path("results/paperB_rr_20261206/PAIRED_ALL.json").read_text())["d_abs"]
    rng = np.random.default_rng(pre["design"]["bootstrap"]["generator_seed"])
    idx = rng.integers(0, n, size=(pre["design"]["bootstrap"]["B"], n))
    swaps = np.asarray(a["swap_sigmas"], float)
    axes = {"nominal": swaps,
            "effective": np.array([x["s_eff"] for x in effective_levels(np.asarray(a["sigma"], float), swaps)])}
    val = {}
    for s in swaps:
        ea, eb = eqL(a, s), eqL(b, s)
        val[("eqL", f"s={s:g}")] = (ea.mean(), eb.mean(), ea.mean() - eb.mean(), ci(ea[idx].mean(1) - eb[idx].mean(1)))
    for c in CRITS:
        ca, cb = on_curves(a, swaps, c, d_abs), on_curves(b, swaps, c, d_abs)
        for k, s in enumerate(swaps):
            val[("landing", f"{c}|s={s:g}")] = (ca[k].mean(), cb[k].mean(), ca[k].mean() - cb[k].mean(),
                                               ci(ca[k][idx].mean(1) - cb[k][idx].mean(1)))
        for ax, sax in axes.items():
            va, _ = half(sax, ca.mean(1)); vb, _ = half(sax, cb.mean(1))
            bl = np.array([math.log(half(sax, ca[:, idx[j]].mean(1))[0]) - math.log(half(sax, cb[:, idx[j]].mean(1))[0])
                           for j in range(len(idx))])
            val[("half", f"{c}|{ax}")] = (va, vb, math.log(va) - math.log(vb), ci(bl))
    rows = []
    for cell in pre["cells"]:
        sa, sb, d, iv = val[(cell["kind"], cell["cell"])]
        m = cell["margin"]
        rows.append({"kind": cell["kind"], "cell": cell["cell"], "seen": float(sa), "unseen": float(sb),
                     "diff": float(d), "ci": iv, "informative": cell["informative"], "margin": m,
                     "pass": (m is not None and -m <= iv[0] and iv[1] <= m) if cell["informative"] else None})
    inf = [r for r in rows if r["informative"]]
    summ = {k: {"pass": sum(r["pass"] for r in inf if r["kind"] == k), "of": sum(r["kind"] == k for r in inf)}
            for k in ("eqL", "landing", "half")}
    res = {"script": "scripts/mechanism/paperB_r7_confirm.py", "prereg_written": pre["written"], "n_latents": n,
           "d_abs": d_abs, "summary": summ, "failed": [f"{r['kind']} {r['cell']}" for r in inf if not r["pass"]],
           "max_abs_ci_uninformative": {k: max((max(abs(r["ci"][0]), abs(r["ci"][1])) for r in rows
                                               if not r["informative"] and r["kind"] == k), default=None)
                                        for k in ("eqL", "landing", "half")},
           "rows": rows}
    (OUT / "CONFIRM.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    fmt = lambda r: (f"{r['diff']:+.3f} [{r['ci'][0]:+.3f}, {r['ci'][1]:+.3f}]" if r["kind"] != "half"
                     else f"{r['diff']:+.3f} [{r['ci'][0]:+.3f}, {r['ci'][1]:+.3f}]")
    L = ["# Paper B, R7: confirmatory seen/unseen test on the public model (latent seed 2, 2000 latents)", "",
         f"Margins from `PREREG.json` (written {pre['written']}, before both runs). Paired bootstrap B = "
         f"{pre['design']['bootstrap']['B']}, 95% percentile intervals. d_abs = {d_abs:.3f}.", "",
         "Summary (informative cells inside their margin): " +
         ", ".join(f"{k} {v['pass']}/{v['of']}" for k, v in summ.items()) + ".",
         "Not shown equivalent: " + (", ".join(res["failed"]) if res["failed"] else "none") + ".", "",
         "| kind | cell | seen | unseen | seen - unseen [95% CI] | margin m | inside |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['kind']} | {r['cell']} | {r['seen']:.3f} | {r['unseen']:.3f} | {fmt(r)} | "
                 f"{'' if r['margin'] is None else format(r['margin'], '.4f')} | "
                 f"{'' if r['pass'] is None else ('yes' if r['pass'] else 'NO')} |")
    (OUT / "CONFIRM.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L[:7]))


if __name__ == "__main__":
    main()
