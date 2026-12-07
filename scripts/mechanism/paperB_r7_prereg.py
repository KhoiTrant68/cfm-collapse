"""Paper B, re-review 2026-12-07 (R7): fix the equivalence margins of the confirmatory seen/unseen run BEFORE it
is run, from quantities that do not involve the public model.

Margin rule (fixed here, not changed after the run). For every cell (a swap level s for =L or for the landing share
under one of the four on-atom criteria; a criterion and axis for the half-landing log ratio), with the two
2000-image models of Table tab:seen-unseen (half of whose own samples are new; latent seed 0, 500 latents,
results/paperB_rr_20261206/PAIRED_ALL.json):

    informative  iff the paired 95% intervals of BOTH 2000-image models exclude 0 from above (lower end > 0);
    margin m     = F * mean of their two seen-minus-unseen differences, with F = 1/2.

Only informative cells are tested. Test: the public model's paired 95% interval (latent seed 2, 2000 latents,
paired bootstrap B = 4000 over latents, generator seed 20261207) lies inside [-m, m]. Each cell is reported,
whether or not it passes. Uninformative cells are reported with their interval as a resolution only.

Writes results/paperB_rr_20261207/PREREG.{json,md}; refuses to overwrite them, and refuses to run if a
confirmatory run directory already holds results.

    PYTHONPATH=. /mnt/data/khoitm8/envs/bench/bin/python -m scripts.mechanism.paperB_r7_prereg
"""
from __future__ import annotations

import datetime
import hashlib
import json
import pathlib

SRC = pathlib.Path("results/paperB_rr_20261206/PAIRED_ALL.json")
OUT = pathlib.Path("results/paperB_rr_20261207")
RUNS = ["public_seen_s2", "public_unseen_s2"]
F = 0.5
CRITS = ["0.2", "1/3", "0.5", "abs"]
AXES = ["nominal", "effective"]
DESIGN = {
    "network": "edm-cifar10-32x32-cond-vp.pkl (public model)",
    "seen_reference": "results/paperB_20261201/reference_sets/public_seen1000_indices.npy (as public_fold0 / Table 1)",
    "unseen_reference": "results/paperB_20261201/reference_sets/cifar10_test.npz (as public_unseen / Table 1)",
    "latent_seed": 2, "n_per_class": 200, "n_latents": 2000, "steps": 18,
    "swap_sigmas": [5, 2, 1, 0.5, 0.2, 0.1, 0.05, 0.02],
    "sampler_and_criteria": "unchanged from Table 1 (n3_swap.py --record-handover); d_abs = 3.396 as in PAIRED_ALL",
    "bootstrap": {"B": 4000, "generator_seed": 20261207, "unit": "latent, same indices in both arms",
                  "interval": "95% percentile"},
    "test": "cell passes iff its paired 95% interval lies inside [-m, m]; all informative cells reported",
    "family": "no multiplicity adjustment: a joint claim over cells needs every interval inside its margin "
              "(intersection-union), and 95% intervals are conservative for a 5% two-one-sided test",
    "if_a_cell_fails": "the paper says that this cell is not shown equivalent and gives its difference and interval",
}


def cells(models):
    a, b = models["sub2000"], models["sub2000s1"]
    out = []
    for k, (ea, eb) in enumerate(zip(a["eqL"], b["eqL"])):
        out.append(("eqL", f"s={ea['s']:g}", ea, eb))
    for c in CRITS:
        for ea, eb in zip(a["landing"][c], b["landing"][c]):
            out.append(("landing", f"{c}|s={ea['s']:g}", ea, eb))
    for c in CRITS:
        for ax in AXES:
            ha, hb = a["half"][f"{c}|{ax}"], b["half"][f"{c}|{ax}"]
            out.append(("half", f"{c}|{ax}", {"diff": ha["log_ratio"], "ci": ha["ci"]},
                        {"diff": hb["log_ratio"], "ci": hb["ci"]}))
    return out


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for f in ("PREREG.json", "PREREG.md"):
        if (OUT / f).exists():
            raise SystemExit(f"{OUT / f} exists; the margins are fixed once")
    for r in RUNS:
        if (OUT / r / "swap_per_sample.npz").exists():
            raise SystemExit(f"{OUT / r} already holds results; a margin written now would not be prior to them")
    src = json.loads(SRC.read_text())
    rows = []
    for kind, key, ea, eb in cells(src["models"]):
        inf = ea["ci"][0] > 0 and eb["ci"][0] > 0
        rows.append({"kind": kind, "cell": key, "d2000_first": ea["diff"], "d2000_second": eb["diff"],
                     "ci2000_first": ea["ci"], "ci2000_second": eb["ci"], "informative": inf,
                     "margin": F * 0.5 * (ea["diff"] + eb["diff"]) if inf else None})
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    res = {"script": "scripts/mechanism/paperB_r7_prereg.py", "written": now, "F": F,
           "source": str(SRC), "source_sha256": hashlib.sha256(SRC.read_bytes()).hexdigest(),
           "design": DESIGN, "cells": rows,
           "n_informative": sum(r["informative"] for r in rows)}
    (OUT / "PREREG.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    L = ["# Paper B, R7: equivalence margins fixed before the confirmatory run", "",
         f"Written {now} by `scripts/mechanism/paperB_r7_prereg.py`, before `{RUNS[0]}` and `{RUNS[1]}` existed.",
         f"Source of the margins: `{SRC}` (sha256 `{res['source_sha256']}`), the two 2000-image models only.", "",
         f"Rule: a cell is informative iff both 2000-image paired 95% intervals have lower end > 0; its margin is "
         f"m = {F:g} x the mean of their two differences. {res['n_informative']} of {len(rows)} cells are informative.", ""]
    L += [f"- **{k}**: {v}" for k, v in DESIGN.items() if not isinstance(v, (dict, list))]
    L += [f"- **bootstrap**: {DESIGN['bootstrap']}", f"- **swap_sigmas**: {DESIGN['swap_sigmas']}", "",
          "| kind | cell | 2000 first | 2000 second | informative | margin m |", "|---|---|---|---|---|---|"]
    for r in rows:
        f2 = lambda d, c: f"{d:+.3f} [{c[0]:+.3f}, {c[1]:+.3f}]"
        L.append(f"| {r['kind']} | {r['cell']} | {f2(r['d2000_first'], r['ci2000_first'])} | "
                 f"{f2(r['d2000_second'], r['ci2000_second'])} | {'yes' if r['informative'] else 'no'} | "
                 f"{'' if r['margin'] is None else format(r['margin'], '.4f')} |")
    (OUT / "PREREG.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
