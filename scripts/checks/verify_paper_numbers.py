# -*- coding: utf-8 -*-
"""Check the numbers in the paper against the result files they came from.

The numbers of papers A and B (paper_theory/main.tex, paper_mechanism/main.tex) are meant
to be reproducible from the repo. This enforces it for the realistic-capacity section and the two EXP-1 controls, which between them
are the parts written directly from JSON summaries rather than from a table the
analysis scripts emit. Each assertion names the file and field it reads, so a stale
number fails loudly instead of surviving a rewrite of the surrounding prose.

Exits non-zero if any check fails, so it can be run before a submission build.

    PYTHONPATH=. uv run python scripts/checks/verify_paper_numbers.py
"""
import csv
import glob
import gzip
import hashlib
import json
import math
import os
import pathlib
import re

import numpy as np
import pandas as pd
import yaml

# The pre-split paper/main.tex is gone; its numbers now live in paper A or paper B, so the
# text checks run against both sources joined.
# PAPER_A_TEX=paper_theory/main_conf.tex checks the shortened conference version of paper A instead.
tex = "\n".join(pathlib.Path(p).read_text(encoding="utf-8")
                for p in (os.environ.get("PAPER_A_TEX", "paper_theory/main.tex"),
                          "paper_mechanism/main.tex"))
# The conference version prints a shorter appendix; the extended version keeps all of it, and the
# conference text cites it with the S prefix. In the conference run, text that is missing from
# main_conf.tex but sits in the appendix of main.tex is checked there and tagged [ext].
CONF = "main_conf" in os.environ.get("PAPER_A_TEX", "")
_ext_only = ""
if CONF:
    _m = pathlib.Path("paper_theory/main.tex").read_text(encoding="utf-8")
    _ext_only = _m[_m.index("\n\\appendix\n"):]
ext = 0
reev = {f"{float(r['h']):.0f}": r
        for r in json.loads(pathlib.Path("results/exp3/_cifar_ddpm/reeval.json")
                            .read_text(encoding="utf-8"))}
stats = json.loads(pathlib.Path("results/exp3/_cifar_ddpm/stats.json")
                   .read_text(encoding="utf-8"))

ok = fail = 0


def check(label, claimed, actual, tol=5e-3):
    global ok, fail
    good = abs(claimed - actual) <= tol * max(1.0, abs(actual))
    print(f"  {'OK ' if good else 'BAD'} {label:44s} paper={claimed:<12g} file={actual:<12g}")
    ok, fail = ok + good, fail + (not good)


def in_tex(s):
    global ok, fail, ext
    good = s in tex
    tag = ""
    if not good and s in _ext_only:
        good, tag, ext = True, " [ext]", ext + 1
    print(f"  {'OK ' if good else 'BAD'} present in main.tex: {s[:60]!r}{tag}")
    ok, fail = ok + good, fail + (not good)


def _src(anchor, src):
    """src if it holds anchor; in the conference run, else the cut parts of the extended version."""
    if anchor in src or not CONF or anchor not in _ext_only:
        return src
    print(f"  [ext] {anchor!r} is only in the extended version; read from there")
    return _ext_only


print("CIFAR/DDPM, per bandwidth")
for h in ("4", "5", "6"):
    f = stats["per_h"][h]
    check(f"h={h} beta", {"4": 0.481, "5": 0.349, "6": -0.156}[h], f["slope"], 1e-3)
    check(f"h={h} R^2", {"4": 0.785, "5": 0.522, "6": 0.135}[h], f["r2"], 1e-3)
    check(f"h={h} decades", {"4": 4.57, "5": 2.16, "6": 0.74}[h], f["decades"], 5e-3)
    check(f"h={h} CV of reference", {"4": 1.102, "5": 0.537, "6": 0.208}[h],
          f["ref_cv"], 5e-3)
    check(f"h={h} median ratio", {"4": 5.30, "5": 1.38, "6": 1.15}[h],
          f["ratio_median"], 5e-3)

print("\nCIFAR/DDPM, other claims")
check("h=0 trace_cov at M=256", 0.458, reev["0"]["trace_cov"], 5e-3)
check("h=0 nn_correct_rate", 1.0, reev["0"]["nn_correct_rate"])
check("h=0 memorization_ratio", 1.0, reev["0"]["memorization_ratio"])
for h, v in (("0", 1.000), ("4", 0.829), ("5", 0.717), ("6", 0.620)):
    check(f"h={h} memorization_ratio", v, reev[h]["memorization_ratio"], 1e-3)
check("Spearman(n_eff, ratio)", -0.858, stats["pooled"]["spearman_neff_ratio"], 1e-3)
check("Spearman(h, ratio)", -0.554, stats["pooled"]["spearman_h_ratio"], 1e-3)
check("pooled n", 144, stats["pooled"]["n"])
check("n_eff h=4", 2.6, reev["4"]["n_eff"], 2e-2)
check("n_eff h=5", 16.4, reev["5"]["n_eff"], 2e-2)
check("n_eff h=6", 74.9, reev["6"]["n_eff"], 2e-2)

print("\nCIFAR/DDPM, training-time trajectory of the displayed instance")
for name, it, col, want in (
        ("h0 iter500 trace_cov", 500, "trace_cov_mean", 179.1),
        ("h0 iter60000 trace_cov", 60000, "trace_cov_mean", 0.431)):
    run = name.split()[0]
    df = pd.read_csv(f"results/exp3/exp3_cifar_ddpm_{run}/raw/metrics.csv")
    row = df[df["iter"] == it].iloc[0]
    check(name, want, float(row[col]), 2e-3)

# Table tab:seed3, rebuilt from the twelve re-trained runs re-measured at 48 conditions
# and M=256 (scripts/experiments/analyze_cifar_reruns.py -> results/exp3/_rerun/seed_table.json).
# The direction of the comparison (aggregate ratio against raw trace) is checked as well
# as the values, because that is the claim the table supports.
print("\nSeed reproducibility (Table tab:seed3, re-measured at 48 conditions, M=256)")
_st = json.loads(pathlib.Path("results/exp3/_rerun/seed_table.json").read_text(encoding="utf-8"))
_tab = {int(h): t for h, t in _st["table"].items()}
_rows = {h: sorted(t["rows"], key=lambda r: r["seed"]) for h, t in _tab.items()}
for h, traces, aggs in ((0, (0.411, 0.503, 0.444), None),
                        (4, (187.2, 207.1, 158.4), (2.261, 2.440, 2.490)),
                        (5, (297.6, 290.0, 288.1), (1.396, 1.260, 1.494)),
                        (6, (408.3, 315.9, 383.2), (1.177, 0.904, 1.127))):
    for s, want in enumerate(traces):
        check(f"h={h} seed {s} tr Cov", want, _rows[h][s]["trace"], 2e-3)
    for s, want in enumerate(aggs or ()):
        check(f"h={h} seed {s} aggregate ratio", want, _rows[h][s]["aggregate"], 1e-3)
for h, lo, hi in ((4, 1.8, 3.8), (5, 10.7, 24.0), (6, 58, 91)):
    ne = [r["n_eff"] for r in _rows[h]]
    check(f"h={h} n_eff min", lo, min(ne), 3e-2)
    check(f"h={h} n_eff max", hi, max(ne), 3e-2)
for s, want in enumerate((2.6, 3.8, 1.8)):
    check(f"h=4 seed {s} n_eff (text)", want, _rows[4][s]["n_eff"], 3e-2)
check("h=0 3-seed spread, raw (%)", 20.3, _tab[0]["spread_raw_pct"], 3e-3)
for h, want_raw, want_agg, want_mor in ((4, 26.5, 9.6, 274.0),
                                        (5, 3.3, 16.9, 48.0),
                                        (6, 25.0, 25.5, 27.0)):
    check(f"h={h} 3-seed spread, raw (%)", want_raw, _tab[h]["spread_raw_pct"], 2e-2)
    check(f"h={h} 3-seed spread, aggregate (%)", want_agg, _tab[h]["spread_aggregate_pct"], 2e-2)
    check(f"h={h} 3-seed spread, mean-of-ratios (%)", want_mor,
          _tab[h]["spread_mean_of_ratios_pct"], 2e-2)
want = {4: True, 5: False, 6: False}
for h in (4, 5, 6):
    got = _tab[h]["spread_aggregate_pct"] < _tab[h]["spread_raw_pct"]
    good = got == want[h]
    print(f"  {'OK ' if good else 'BAD'} "
          f"{f'h={h}: aggregate more stable than raw?':44s} "
          f"paper={str(want[h]):<12} file={str(got):<12}")
    ok, fail = ok + good, fail + (not good)
for h, vals in ((4, (40.7, 2364, 142.9)), (5, (2.86, 4.37, 4.78))):
    for s, want_v in enumerate(vals):
        check(f"h={h} seed {s} mean-of-ratios", want_v, _rows[h][s]["mean_of_ratios"], 2e-3)
_ref5 = [r["trace"] / r["aggregate"] for r in _rows[5]]
check("h=5 reference min (193)", 193, min(_ref5), 3e-3)
check("h=5 reference max (230)", 230, max(_ref5), 3e-3)
check("h=5 reference spread (18%)", 18, (max(_ref5) - min(_ref5)) / np.mean(_ref5) * 100, 3e-2)
check("h=5 raw traces min (288)", 288, min(r["trace"] for r in _rows[5]), 3e-3)
check("h=5 raw traces max (298)", 298, max(r["trace"] for r in _rows[5]), 3e-3)
_dev6 = sorted(abs(r["aggregate"] - 1) * 100 for r in _rows[6])
check("h=6 largest deviation from 1 (18%)", 18, _dev6[-1], 3e-2)
check("h=6 smallest deviation from 1 (10%)", 10, _dev6[0], 5e-2)
_gap = [r["log_vs_reeval_pct"] for h in (4, 5, 6) for r in _rows[h]]
check("training-time vs re-measured, min (%)", -15, min(_gap), 3e-2)
check("training-time vs re-measured, max (%)", 13, max(_gap), 3e-2)
check("training-time vs re-measured, median |.| (%)", 9.7, float(np.median(np.abs(_gap))), 1e-2)
_g0 = [100 * (r["log_trace"] / r["trace"] - 1) for r in _rows[0]]
check("h=0 training-time vs re-measured, max (%)", -5, max(_g0), 1e-1)
check("h=0 training-time vs re-measured, min (%)", -10, min(_g0), 3e-2)
for s in range(3):
    check(f"h=0 seed {s} correct image at 48/48", 1.0, _rows[0][s]["nn_correct"])

print("\nh_eff at the two ends, h=0 and h=6 (App. app:heffends)")
_he = {int(h): v for h, v in _st["heff"].items()}
check("h=0 agreement from 5k", 0, sum(x["agree_from_5k"] for x in _he[0]))
check("h=0 checkpoints from 5k", 18, sum(x["n_from_5k"] for x in _he[0]))
check("h=0 runs monotone", 3, sum(x["monotone"] for x in _he[0]))
check("h=0 final h_eff min", 3.44, min(x["h_eff"][-1] for x in _he[0]), 2e-3)
check("h=0 final h_eff max", 3.74, max(x["h_eff"][-1] for x in _he[0]), 2e-3)
check("h=6 agreement from 5k", 8, sum(x["agree_from_5k"] for x in _he[6]))
check("h=6 checkpoints from 5k", 18, sum(x["n_from_5k"] for x in _he[6]))
check("h=6 final h_eff/h min", 1.05, min(x["h_eff"][-1] for x in _he[6]) / 6, 5e-3)
check("h=6 final h_eff/h max", 1.14, max(x["h_eff"][-1] for x in _he[6]) / 6, 5e-3)
_hm0 = [c["h_means"] for f in sorted(glob.glob("results/exp3/_rerun/heff_exp3_cifar_heff_h0_s*.json"))
        for c in json.loads(pathlib.Path(f).read_text(encoding="utf-8"))["checkpoints"]
        if c["iter"] >= 5000]
check("h=0 h_mean max from 5k (at or below 2.8)", 2.8, max(_hm0), 2e-2)
# The h_eff prose these values supported was cut from main.tex on 2026-10-20; the values
# themselves are still checked above against the result files.

print("\nBeta trajectory (optimisation gap, not a fixed exponent)")
bt = json.loads(pathlib.Path("results/exp3/_cifar_ddpm/beta_trajectory.json")
                .read_text(encoding="utf-8"))
for h, it, want in ((4, 500, -0.031), (4, 8000, -0.045), (4, 20000, 0.119),
                    (4, 60000, 0.390), (5, 60000, 0.223), (6, 60000, -0.202)):
    row = next(r for r in bt if r["h"] == h and r["iter"] == it)
    check(f"beta h={h} at iter {it}", want, row["slope"], 5e-3)

collapse = 179.1 / 0.431
check("h=0 collapse factor 415x", 415, collapse, 3e-3)

print("\nEXP-1 controls (from the analysis summaries)")
p6 = json.loads(pathlib.Path("results/exp1/_p6_exposure/summary.json")
                .read_text(encoding="utf-8"))
check("P6 spread, fixed budget", 20.2, p6["spread_fixed_budget"], 5e-3)
check("P6 spread, fixed exposure", 2.28, p6["spread_fixed_exposure"], 5e-3)
for r in p6["rows"]:
    check(f"P6 N={r['N']} fixed-exposure mean",
          {50: 0.444, 200: 0.774, 1000: 0.928, 5000: 1.014}[r["N"]],
          r["ratio_mean"], 2e-3)

ss = json.loads(pathlib.Path("results/exp1/_seed_split/summary.json")
                .read_text(encoding="utf-8"))
check("seed split, std run", 0.0675, ss["std_run"], 2e-3)
check("seed split, std instance", 0.1261, ss["std_instance"], 2e-3)
check("seed split, quadrature", 0.1431, ss["quadrature"], 2e-3)
check("seed split, instance share", 0.78, ss["instance_share_of_variance"], 6e-3)

print("\nEntropic OT: the numbers, and whether the estimator can resolve them")
# Every OT value in the paper was, until this was caught, produced by a Sinkhorn
# whose log-domain dual mixed two unit conventions. Nothing here checked them,
# which is why it survived. These checks close that hole: the values, and -- for
# the differences the text reads -- whether they clear the estimator's own floor.
res = pd.read_csv("results/exp1/_theory/raw/ot_resolution.csv")
for d, N, want in ((2, 200, 0.0138), (2, 50, 0.0194), (2, 1000, 0.0198),
                   (5, 200, 0.6227), (10, 200, 4.2731)):
    row = res[(res["d"] == d) & (res["N"] == N)].iloc[0]
    check(f"OT sampling floor d={d} N={N}", want, row["ot_floor"], 2e-2)

pop = pd.read_csv("results/exp1/_theory/raw/target_noise_population.csv")


def cell(h, rho, col):
    r = pop[(pop["h"] == h) & (pop["rho"] == rho)]
    return float(r[col].iloc[0])


check("population best MMD (h=0.5, rho=0)", 0.0089, cell(0.5, 0.0, "mmd"), 2e-2)
check("smoothing at the best h hurts MMD", 0.0123, cell(0.5, 0.2, "mmd"), 2e-2)
check("population OT at h=0.5, rho=0", 0.106, cell(0.5, 0.0, "sinkhorn"), 3e-2)
check("smoothing at the best h hurts OT", 0.131, cell(0.5, 0.2, "sinkhorn"), 3e-2)
check("population OT at h=0.1, rho=0", 0.168, cell(0.1, 0.0, "sinkhorn"), 3e-2)
check("population OT at h=0.1, rho=0.1", 0.158, cell(0.1, 0.1, "sinkhorn"), 3e-2)
# The claim the paper actually makes about that pair: the improvement is smaller
# than the floor, so it is not a measurement. Checked as an inequality.
gain = cell(0.1, 0.0, "sinkhorn") - cell(0.1, 0.1, "sinkhorn")
flr = float(res[(res["d"] == 2) & (res["N"] == 200)]["ot_floor"].iloc[0])
print(f"  {'OK ' if gain < flr else 'BAD'} "
      f"{'h=0.1 OT gain is below the estimator floor':44s} "
      f"gain={gain:<12.4g} floor={flr:<12.4g}")
ok, fail = ok + (gain < flr), fail + (gain >= flr)

trn = pd.read_csv("results/exp1/_theory/raw/target_noise_trained.csv").set_index("arm")
b, sm = trn.loc["rho=0.0"], trn.loc["rho=0.3"]
check("trained-model MMD gain from rho", 1.49, b["mmd"] / sm["mmd"], 1e-2)
check("trained-model OT gain from rho", 1.29, b["sinkhorn"] / sm["sinkhorn"], 1e-2)
check("trained-model OT, rho=0", 0.692, b["sinkhorn"], 2e-2)
check("trained-model OT, rho=0.3", 0.537, sm["sinkhorn"], 2e-2)
# The ordering is the corrected claim: MMD gains MORE than OT, where the paper
# previously said the reverse.
mmd_wins = (b["mmd"] / sm["mmd"]) > (b["sinkhorn"] / sm["sinkhorn"])
print(f"  {'OK ' if mmd_wins else 'BAD'} "
      f"{'MMD gain exceeds OT gain (the reversal)':44s} "
      f"mmd={b['mmd'] / sm['mmd']:<12.3g} ot={b['sinkhorn'] / sm['sinkhorn']:<12.3g}")
ok, fail = ok + mmd_wins, fail + (not mmd_wins)

print("\nThe loss form against the measured collapse (Corollary cor:lossform)")
_m = pd.concat([pd.read_csv(f) for f in
                sorted(glob.glob("results/exp1/exp1_cond_seed[0-9]/raw/metrics.csv"))])
_m = _m[_m["group"] == "train"]
_g = _m.groupby("iter")[["train_loss", "trace_cov_mean"]].mean()
_it = _g.index.values
_k = _it >= 1000
_sl = np.polyfit(np.log(_g["train_loss"].values[_k]),
                 np.log(np.sqrt(_g["trace_cov_mean"].values[_k])), 1)[0]
_sl2 = np.polyfit(np.log(_g["train_loss"].values[_it >= 30000]),
                  np.log(np.sqrt(_g["trace_cov_mean"].values[_it >= 30000])), 1)[0]
check("sqrt-loss pacing, slope from iter 1000", 0.429, _sl, 5e-3)
check("sqrt-loss pacing, slope over last three", 0.485, _sl2, 5e-3)

print("\nThe atomicity floor over i.i.d. atoms (the paper no longer cites Zador for it)")
# Zador is about the optimal N-point quantiser; the floor is over the atoms the
# training set drew. The paper now reports measured exponents for the latter, so
# they belong here.
af = pd.read_csv("results/exp1/_theory/raw/atom_floor_scaling.csv")
for d, want in ((3, -0.612), (5, -0.379), (8, -0.249)):
    g = af[(af["d"] == d) & (af["N"] >= 200)]
    sl = np.polyfit(np.log(g["N"]), np.log(g["floor"]), 1)[0]
    check(f"i.i.d. floor slope, d={d}", want, sl, 5e-3)
g2 = af[(af["d"] == 2) & (af["N"] >= 200)]
r_log = (g2["floor"] * g2["N"] / np.log(g2["N"])).values
r_pow = (g2["floor"] * g2["N"]).values
check("d=2 log-model drift", 1.05, r_log.max() / r_log.min(), 1e-2)
check("d=2 power-model drift", 1.52, r_pow.max() / r_pow.min(), 1e-2)
_logwins = (r_log.max() / r_log.min()) < (r_pow.max() / r_pow.min())
print(f"  {'OK ' if _logwins else 'BAD'} "
      f"{'d=2 i.i.d. floor is log(N)/N, not 1/N':44s} "
      f"log drift={r_log.max() / r_log.min():<12.3g} "
      f"pow drift={r_pow.max() / r_pow.min():<12.3g}")
ok, fail = ok + _logwins, fail + (not _logwins)

print("\nProposition prop:survival(c): the bound is attained, so a>1 really diverges")
# The proposition used to infer divergence from a diverging upper bound. It now
# exhibits an error attaining the bound; that closed form is what makes the claim
# a claim, so it is checked here as well as in verify_error_survival.py.


def _e_closed(eps, a, c=1.0):
    if abs(a) < 1e-12:
        return -c * eps * np.log(eps)
    return c * (eps ** (1.0 - a) - eps) / a


check("a=1 retains exactly c at 1-t=1e-8", 1.0, _e_closed(1e-8, 1.0), 1e-6)
check("a=0.5 has vanished by 1-t=1e-8", 0.0002, _e_closed(1e-8, 0.5), 1e-3)
_div = _e_closed(1e-16, 1.3) > 1e4 and _e_closed(1e-8, 1.3) > 1e2
print(f"  {'OK ' if _div else 'BAD'} "
      f"{'a=1.3 diverges as the truncation tightens':44s} "
      f"1e-8={_e_closed(1e-8, 1.3):<12.4g} 1e-16={_e_closed(1e-16, 1.3):<12.4g}")
ok, fail = ok + _div, fail + (not _div)

print("\nProposition prop:survival(d): the fourth case of the converse is occupied")
# The converse claims four cases and calls them exhaustive. Exhaustiveness is free
# (e_t = (1-t)I(t) is an identity), but "bounded at the critical scale, yet with no
# limit" would be an empty case if nothing realised it. The rotating error
# Delta(t) = c (1-t)^{-1} exp(i log(1/(1-t))) does: e_t = c e^{i theta}/(1+i) + O(1-t).


def _e_rot(eps, c=1.0):
    th = np.log(1.0 / eps)
    return c * (np.exp(1j * th) - np.exp(-th)) / (1.0 + 1j)


check("rotating error holds |e_t| at c/sqrt2", 0.7071,
      abs(_e_rot(1e-5)), 1e-3)
_args = [np.angle(_e_rot(e)) for e in (1e-2, 1e-3, 1e-4, 1e-5)]
_mags = [abs(_e_rot(e)) for e in (1e-2, 1e-3, 1e-4, 1e-5)]
# bounded away from 0 and from a single value: magnitude flat, argument not settling
_nolimit = (max(_mags) - min(_mags) < 2e-3) and (max(_args) - min(_args) > 1.0)
print(f"  {'OK ' if _nolimit else 'BAD'} "
      f"{'critical magnitude, no endpoint (case 4)':44s} "
      f"|e| spread={max(_mags) - min(_mags):<10.3g} "
      f"arg spread={max(_args) - min(_args):<10.3g}")
ok, fail = ok + _nolimit, fail + (not _nolimit)

print("\nWhich reference family (Table tab:families, scripts/experiments/heff_family_test.py)")
# Interval agreement is what the paper used to call an out-of-sample check; it does
# not separate the families, so the table carries the fit-quality columns as well.
fam = json.loads(pathlib.Path("results/exp1/_heff/heff_families.json")
                 .read_text(encoding="utf-8"))
f48 = fam["summary"]["h<=0.1, iter>=1e4 (the paper's 48)"]
for f, agree, r2med in (("gauss", 48, 0.86), ("laplace", 45, 0.82), ("cauchy", 43, 0.65),
                        ("knn", 48, 0.36), ("posterior", 42, -0.12)):
    check(f"{f}: intervals agree (of 48)", agree, f48[f]["overlap"])
    check(f"{f}: median log-space R^2", r2med, f48[f]["median_r2_var"], 1e-2)
for f, best, bestm in (("gauss", 36, 41), ("laplace", 9, 5), ("cauchy", 3, 1),
                       ("knn", 0, 1)):
    check(f"{f}: best variance fit (of 48)", best, f48["best_variance_fit_counts"][f])
    check(f"{f}: best mean prediction (of 48)", bestm, f48["best_cross_prediction_counts"][f])
check("posterior optimum at grid edge (of 48)", 37, f48["posterior"]["at_edge"])
_rows = [r for r in fam["rows"] if r["h"] <= 0.1 and r["iter"] >= 10000]
_d = np.array([r["laplace"]["rmse_log"] - r["gauss"]["rmse_log"] for r in _rows])
check("gauss beats laplace (checkpoints of 48)", 36, int((_d > 0).sum()))
check("gauss vs laplace median log-RMSE gap", 0.020, float(np.median(_d)), 5e-2)
_runs = sorted({r["run"] for r in _rows})
_rd = [np.mean([r["laplace"]["rmse_log"] - r["gauss"]["rmse_log"]
                for r in _rows if r["run"] == u]) for u in _runs]
check("gauss beats laplace (runs of 12)", 9, sum(x > 0 for x in _rd))
_pl = fam["summary"]["paired_vs_gauss_48"]["laplace"]
check("gauss vs laplace gap, 95% CI low", 0.011, _pl["median_gap_ci95"][0], 5e-2)
check("gauss vs laplace gap, 95% CI high", 0.024, _pl["median_gap_ci95"][1], 5e-2)
for f, n in (("cauchy", 41), ("knn", 48)):
    check(f"gauss beats {f} (checkpoints of 48)", n,
          sum(r[f]["rmse_log"] > r["gauss"]["rmse_log"] for r in _rows))
_pub = {(r["run"], r["iter"]): r["h_eff"] for r in json.loads(
    pathlib.Path("results/exp1/_heff/heff_synthetic.json").read_text(encoding="utf-8"))}
check("gauss family reproduces published h_eff (of 120)", 120,
      sum(abs(np.log(r["gauss"]["s_var"] / _pub[(r["run"], r["iter"])])) < 1e-9
          for r in fam["rows"]))
f05 = fam["summary"]["h=0.5, iter>=3000"]
check("h=0.5: gauss best variance fit (of 15)", 14, f05["best_variance_fit_counts"]["gauss"])
check("h=0.5: gauss intervals agree (of 15)", 9, f05["gauss"]["overlap"])

print("\nNumbers introduced by the 2026-10-11 corrections (paper_verification_2026-10-10.md (removed, in git history))")
# (The seed-0 comparison of the training-time estimator with the M=256 re-evaluation that
# stood here is superseded by the twelve-run comparison in the seed-reproducibility block.)
check("beta h=6 at 60000, standard error", 0.06,
      next(r for r in bt if r["h"] == 6 and r["iter"] == 60000)["se"], 0.1)

# EXP-1 ablation, population SD over its two seeds.
for k, want in (("width32", 0.041), ("width64", 0.041), ("width256", 0.056),
                ("depth2", 0.110), ("depth6", 0.090), ("sgd", 0.136)):
    vals = [pd.read_csv(f).query("group == 'train'").set_index("iter").loc[200000, "trace_cov_mean"]
            for f in sorted(glob.glob(f"results/exp1/ablation_{k}_seed[01]/raw/metrics.csv"))]
    check(f"ablation {k} population SD", want, float(np.std(vals)), 1.5e-2)

# Table tab:gaph01, the aggregate row, and seed 4's aggregate at 1e6.
_g = [pd.read_csv(f).query("group == 'train'").set_index("iter")
      for f in sorted(glob.glob("results/exp1/exp1_ext_sched_h01_seed[0-4]/raw/metrics.csv"))]
for it, want in ((100, 1.045), (10000, 1.036), (100000, 0.991), (400000, 0.990), (1000000, 0.996)):
    check(f"h=0.1 aggregate ratio @{it} (median)", want,
          float(np.median([d.loc[it, "trace_cov_mean"] / d.loc[it, "trace_cov_kernel_mean"] for d in _g])), 1e-3)
check("h=0.1 seed 4 aggregate ratio @1e6", 0.987,
      float(_g[4].loc[1000000, "trace_cov_mean"] / _g[4].loc[1000000, "trace_cov_kernel_mean"]), 1e-3)
check("h=0.1 median tr Sigma_post", 1.015, float(np.median([d["trace_post"].iloc[0] for d in _g])), 1e-3)

# Table tab:p7kernel footnote, per-seed ratio at h=0.01.
_p7 = pd.read_csv("results/exp1/_theory/raw/p7_kernel.csv")
_r = _p7[_p7["h"] == 0.01].set_index("seed")["ratio_to_kernel"]
check("h=0.01 seed 0 ratio", 1.48, float(_r[0]), 5e-3)
check("h=0.01 seed 4 ratio", 1.96, float(_r[4]), 5e-3)
check("h=0.01 other seeds, low", 0.92, float(_r[[1, 2, 3]].min()), 5e-3)
check("h=0.01 other seeds, high", 1.10, float(_r[[1, 2, 3]].max()), 5e-3)
# Table tab:dagger caption: ||J||^2 across seeds, and seed 0's expansion vs measured.
_j = _p7[_p7["h"] == 0.5].set_index("seed")
check("||J||^2 smallest seed", 0.38, float(_j["j_fro_sq"].min()), 1e-2)
check("||J||^2 largest seed", 4.46, float(_j["j_fro_sq"].max()), 1e-2)
check("seed 0 expansion at h=0.5", 1.10, float(_j.loc[0, "trace_expansion"]), 1e-2)
check("seed 0 measured at h=0.5", 1.29, float(_j.loc[0, "trace_meas"]), 1e-2)
check("5-seed tr Cov_h at h=0.5", 1.28, float(_p7[_p7["h"] == 0.5]["trace_kernel"].mean()), 1e-2)
# Velocity-field factor, closer to the kernel field than to (star).
_kv = pd.read_csv("results/exp1/_theory/raw/kernel_verification.csv").groupby("h")
_fac = (_kv["rel_err_vs_star"].mean() / _kv["rel_err_vs_kernel"].mean())
check("velocity-field factor, smallest", 1.9, float(_fac.min()), 2e-2)
check("velocity-field factor, largest", 4.8, float(_fac.max()), 2e-2)
# Endpoint smoothing: per-arm and per-seed agreement with tr Cov_h + d rho^2.
_tn = pd.read_csv("results/exp1/_theory/raw/target_noise_trained.csv").set_index("arm")
check("rho arms, worst mean deviation (%)", 3.1,
      float((abs(_tn["trace_cov"] / _tn["predicted"] - 1)).max() * 100), 2e-2)
check("rho arms, worst per-seed deviation (%)", 6.0,
      max(abs(0.5870 / 0.6236 - 1), abs(0.2176 / 0.2108 - 1)) * 100, 3e-2)
# P5: between-seed SD of the collapse ratio.
_p5 = json.loads(pathlib.Path("results/exp1/_sweeps/summary.json").read_text(encoding="utf-8"))["P5"]
_rsd = [s / t for s, t in zip(_p5["trace_cov_std"], _p5["trace_post"])]
check("P5 ratio SD, smallest", 0.11, min(_rsd), 2e-2)
check("P5 ratio SD, largest", 0.15, max(_rsd), 2e-2)
# Held-out: largest train/held-out factor among seeds 1-4, and the two within 15%.
_tr = [0.547, 0.450, 0.417, 0.162]; _ho = [0.212, 0.429, 0.364, 0.564]
_fx = [max(a / b, b / a) for a, b in zip(_tr, _ho)]
check("held-out factor, largest (seeds 1-4)", 3.5, max(_fx), 1e-2)
check("held-out seeds within 15%", 2, sum(f <= 1.15 for f in _fx))
# Small corrections.
_a = json.loads(pathlib.Path("results/exp1/_heff/audit_v2_analysis.json").read_text(encoding="utf-8"))
check("Spearman of iteration with coverage", -0.41, _a["pooled"]["iter"]["test_coverage_90"], 1e-2)
check("EXP-2 final MMD", 0.24, json.loads(pathlib.Path("results/exp2/_analysis/summary.json")
      .read_text(encoding="utf-8"))["final_mmd"]["mean"], 3e-2)
_t3 = json.loads(pathlib.Path("results/theory/t3_coverage.json").read_text(encoding="utf-8"))
good = (max(r["mean_err"] for r in _t3["t3a"]) <= 0.018
        and max(r["cov_rel_err"] for r in _t3["t3a"]) <= 0.0075
        and abs(_t3["t3c"]["Var_mean_over_S"] - _t3["t3c"]["pred_Var_mean_over_S"]) <= 2e-3
        and abs(_t3["t3c"]["E_cov_over_S"] - _t3["t3c"]["pred_E_cov_over_S"]) <= 2e-3)
print(f"  {'OK ' if good else 'BAD'} {'T3 thresholds (0.018, 0.75%, 2e-3)':44s}")
ok, fail = ok + good, fail + (not good)
_t2f = json.loads(pathlib.Path("results/theory/t2_filtered.json").read_text(encoding="utf-8"))
check("filtered flow: worst endpoint distance to an atom", 0.0032,
      max(r["max_endpoint_dist_to_atom"] for r in _t2f["flow"]), 2e-2)
_ref = pd.read_csv("results/exp1/_theory/raw/posterior_reference_scales.csv").set_index("h")
check("atomic prediction over sampling floor, W2", 4.4,
      float(np.sqrt(_ref.loc[0.5, "sinkhorn_atomic"] / _ref.loc[0.5, "sinkhorn_floor"])), 1e-2)

print("\nNumbers introduced by the round-6 revision (simulated_review_round6_2026-10-11.md (removed, in git history))")
# The endpoint-smoothed family and the split by h (Table tab:families, bottom).
_er = f48["gauss_rho"]
check("endpoint-smoothed: 0 in rho interval (of 48)", 41, _er["rho_ci_includes_zero"])
check("endpoint-smoothed: max d rho^2 / trace", 0.08, _er["max_share_of_trace"], 5e-2)
check("endpoint-smoothed: held-out lower (of 48)", 10, _er["loo_better_than_gauss"])
check("endpoint-smoothed: held-out equal (of 48)", 21, _er["loo_equal_to_gauss"])
for hv, gb, lb, r2g, r2l, ci0, mx, lo, eq in (
        ("0", 7, 3, 0.82, 0.75, 9, 0.06, 6, 4), ("0.01", 8, 3, 0.82, 0.81, 10, 0.08, 1, 5),
        ("0.05", 11, 1, 0.94, 0.91, 12, 0.03, 1, 6), ("0.1", 10, 2, 0.95, 0.95, 10, 0.07, 2, 6)):
    s_ = fam["summary"][f"h={hv}, iter>=1e4 (of the 48)"]
    check(f"h={hv}: gauss / laplace best (of 12)", gb * 100 + lb,
          s_["best_variance_fit_counts"]["gauss"] * 100 + s_["best_variance_fit_counts"]["laplace"])
    check(f"h={hv}: median R^2 gauss", r2g, s_["gauss"]["median_r2_var"], 1e-2)
    check(f"h={hv}: median R^2 laplace", r2l, s_["laplace"]["median_r2_var"], 1e-2)
    check(f"h={hv}: 0 in rho interval (of 12)", ci0, s_["gauss_rho"]["rho_ci_includes_zero"])
    check(f"h={hv}: max d rho^2 / trace", mx, s_["gauss_rho"]["max_share_of_trace"], 0.1)
    check(f"h={hv}: held-out lower / equal", lo * 100 + eq,
          s_["gauss_rho"]["loo_better_than_gauss"] * 100 + s_["gauss_rho"]["loo_equal_to_gauss"])
check("h=0: median held-out gain", 0.0007,
      fam["summary"]["h=0, iter>=1e4 (of the 48)"]["gauss_rho"]["median_loo_gain"], 0.1)
# Run-level uncertainty of the coverage prediction.
_u = json.loads(pathlib.Path("results/theory/t3_coverage_uncertainty.json").read_text(encoding="utf-8"))
check("coverage R^2, run-resampled CI low", 0.85, _u["local_90"]["r2_ci95"][0], 1e-2)
check("coverage R^2, run-resampled CI high", 0.93, _u["local_90"]["r2_ci95"][1], 1e-2)
check("coverage R^2, binomial noise ceiling", 0.97, _u["noise_ceiling_r2_90"], 1e-2)
check("reference-law R^2, CI low", 0.89, _u["ref_90"]["r2_ci95"][0], 1e-2)
check("reference-law R^2, CI high", 0.96, _u["ref_90"]["r2_ci95"][1], 1e-2)
# Image-scale held-out calibration (second training of the six h_eff runs).
_ci = json.loads(pathlib.Path("results/exp3/_rerun/calib_image_summary.json").read_text(encoding="utf-8"))
_sp, _pa = _ci["spearman"], _ci["partial_given_log_iter"]
check("image: checkpoints", 42, _ci["n"])
check("image: Spearman h_eff with coverage", 0.63, _sp["coverage_90"]["h_eff"], 1e-2)
check("image: Spearman h_eff/h with coverage", 0.36, _sp["coverage_90"]["h_eff_over_h"], 2e-2)
check("image: Spearman pixel sd with coverage", 0.98, _sp["coverage_90"]["pixel_sd"], 1e-2)
check("image: partial h_eff | iteration", 0.59, _pa["coverage_90"]["h_eff"], 1e-2)
check("image: partial pixel sd | iteration", 0.97, _pa["coverage_90"]["pixel_sd"], 1e-2)
check("image: Spearman iteration with extraction", 0.98, _sp["extraction"]["log_iter"], 1e-2)
_by = {}
for r in _ci["rows"]:
    _by.setdefault(r["iter"], []).append(r)
for it, key, lo, hi in ((2000, "coverage_90", 0.91, 0.95), (20000, "coverage_90", 0.67, 0.78),
                        (60000, "coverage_90", 0.72, 0.81), (60000, "extraction", 0.67, 0.76)):
    v = [r[key] for r in _by[it]]
    check(f"image: {key} at {it // 1000}k, low", lo, min(v), 1e-2)
    check(f"image: {key} at {it // 1000}k, high", hi, max(v), 1e-2)
# A calibrated sampler's coverage by the 5-95% quantile interval of M=64 draws.
_g = np.random.default_rng(0).random((200000, 65))
_lo, _hi = np.quantile(_g[:, :64], 0.05, axis=1), np.quantile(_g[:, :64], 0.95, axis=1)
check("M=64 quantile interval, calibrated coverage", 0.873,
      float(((_g[:, 64] >= _lo) & (_g[:, 64] <= _hi)).mean()), 5e-3)
# The second rerun reproduces h_eff (the six runs at h in {4, 5}; h=0 and h=6 are
# checked separately above).
_he = {}
for f in sorted(glob.glob("results/exp3/_rerun/heff_exp3_cifar_heff_h[45]_s*.json")):
    d = json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
    _he[(d["h"], d["seed"])] = d
check("rerun h_eff at 60k, h=4 seed 0", 4.93,
      [c["h_eff"] for c in _he[(4.0, 0)]["checkpoints"] if c["iter"] == 60000][0], 5e-3)
check("rerun h_eff at 60k, h=5 seed 0", 5.65,
      [c["h_eff"] for c in _he[(5.0, 0)]["checkpoints"] if c["iter"] == 60000][0], 5e-3)
_ag = [not (c["h_eff_ci"][1] < c["h_means_ci"][0] or c["h_means_ci"][1] < c["h_eff_ci"][0])
       for d in _he.values() for c in d["checkpoints"] if c["iter"] >= 5000]
check("rerun: h_eff and h_mean agree from 5k (of 36)", 31, sum(_ag))
_end = [c["h_eff"] / d["h"] for d in _he.values() for c in d["checkpoints"] if c["iter"] == 60000]
check("rerun: h_eff/h at 60k, low", 1.13, min(_end), 1e-2)
check("rerun: h_eff/h at 60k, high", 1.34, max(_end), 1e-2)
# Prop heffid: the bound against the bootstrap half-widths.
_t1 = json.loads(pathlib.Path("results/theory/t1_check.json").read_text(encoding="utf-8"))["width_vs_kappa"]
check("heffid bound holds (of 75)", 75, round(_t1["bound_holds_fraction"] * _t1["n"]))
check("heffid bound ranks widths, Spearman", 0.91, _t1["spearman_pred_vs_meas"], 1e-2)
# Audit box: trace error at M=128.
check("relative trace error at M=128 (%)", 12.5, 100 * np.sqrt(2 / 127), 5e-3)

print("\nImage-scale calibration at several levels (scripts/experiments/summarize_calib_levels.py)")
_cl = json.loads(pathlib.Path("results/exp3/_rerun/calib_levels_summary.json").read_text(encoding="utf-8"))
check("calib levels: checkpoints", 84, _cl["n"])
check("calib levels: runs", 12, _cl["runs"])
check("calib levels: 90% reference", 0.908, _cl["rows"][0]["ref90_central"], 2e-3)
_a = _cl["at_60k"]
_hp = [k for k in _a if float(k) > 0]
_marg = [x for k in _hp for st in ("pixel", "pc8", "pc32") for x in _a[k][st]["cov90"]]
check("60k marginal 90% coverage, h>0, min", 0.77, min(_marg), 1e-2)
check("60k marginal 90% coverage, h>0, max", 0.87, max(_marg), 1e-2)
_m0 = [x for st in ("pixel", "pc8", "pc32") for x in _a["0.0"][st]["cov90"]]
check("60k marginal 90% coverage, h=0, min", 0.06, min(_m0), 1e-1)
check("60k marginal 90% coverage, h=0, max", 0.08, max(_m0), 1e-1)
for st, lo, hi in (("joint8", 0.59, 0.78), ("joint32", 0.47, 0.77)):
    j = [x for k in _hp for x in _a[k][st]["cov90"]]
    check(f"60k {st} 90% coverage, h>0, min", lo, min(j), 1e-2)
    check(f"60k {st} 90% coverage, h>0, max", hi, max(j), 1e-2)
    check(f"60k {st} 90% coverage, h=0", 0.0, max(_a["0.0"][st]["cov90"]), 1e-9)
    check(f"{st} gap larger than per-pixel (of 84)", 84, _cl[f"{st}_worse_than_pixel"])
_sp = _cl["spearman_h_pos"]
_sd = [abs(_sp[st]["pixel_sd"]["spearman"]) for st in _sp]
_sdp = [abs(_sp[st]["pixel_sd"]["partial_given_log_iter"]) for st in _sp]
_he = [abs(_sp[st]["h_eff"]["spearman"]) for st in _sp]
check("spread |rho| min", 0.85, min(_sd), 1e-2)
check("spread |rho| max", 0.93, max(_sd), 1e-2)
check("spread partial |rho| min", 0.83, min(_sdp), 1e-2)
check("spread partial |rho| max", 0.92, max(_sdp), 1e-2)
check("h_eff |rho| min", 0.49, min(_he), 1e-2)
check("h_eff |rho| max", 0.65, max(_he), 1e-2)
check("spread has the smaller gap (negative rho), all", 5,
      sum(_sp[st]["pixel_sd"]["spearman"] < 0 for st in _sp))

print("\nIncremental value of h_eff over the free quantities (scripts/mechanism/audit_incremental_r2.py)")
_ir = json.loads(pathlib.Path("results/exp1/_heff/audit_incremental_r2.json").read_text(encoding="utf-8"))["targets"]
_c = _ir["test_coverage_90"]
check("coverage: baseline CV R^2", 0.88, _c["r2_baseline"], 5e-3)
check("coverage: baseline + h_eff CV R^2", 0.92, _c["r2_baseline_plus_heff"], 5e-3)
check("coverage: delta R^2", 0.04, _c["delta_r2"], 5e-3)
check("coverage: delta R^2 CI low", -0.04, _c["delta_r2_ci95"][0], 5e-3)
check("coverage: delta R^2 CI high", 0.22, _c["delta_r2_ci95"][1], 5e-3)
check("PIT error: delta R^2", -0.13, _ir["test_pit_error"]["delta_r2"], 5e-3)
check("W2: delta R^2", -0.06, _ir["test_w2_median"]["delta_r2"], 5e-3)

print("\nTheorem thm:labelmix on the linear-Gaussian problem (scripts/theory/theory_b_check.py)")
_tb = json.loads(pathlib.Path("results/theory/theorem_b_check.json").read_text(encoding="utf-8"))
check("Theorem B: violations (of 750)", 0, sum(v["violations"] for v in _tb["summary"].values()))
check("Theorem B: cases", 750, sum(v["cases"] for v in _tb["summary"].values()))
for n, mb, hb, he, eb in (("200", 2.34, 0.40, 0.225, 0.007), ("2000", 1.07, 0.17, 0.0949, 0.002),
                          ("10000", 0.62, 0.095, 0.0533, 0.004)):
    sm = _tb["summary"][n]
    check(f"N={n}: minimum bound", mb, sm["min_bound"], 5e-3)
    check(f"N={n}: minimiser of the bound", hb, sm["h_min_bound"], 1e-2)
    check(f"N={n}: best measured |C-0.9|", eb, sm["min_err90"], 1e-3)
    check(f"N={n}: minimiser ratio (1.8)", 1.8, sm["h_min_bound"] / sm["h_min_err90"], 2e-2)
    check(f"N={n}: bound / 2E[D] (about 5.6)", 5.6, sm["ratio_bound_to_2ED_median"], 3e-2)
_h3 = [r["err_0.9"] for r in _tb["rows"] if abs(r["h"] - 3.0) < 1e-9]
check("measured |C-0.9| at h=3 (0.03)", 0.03, float(np.mean(_h3)), 5e-3)

print("\nThree tests of the mechanism (App. app:specbias)")
_e3 = json.loads(pathlib.Path("results/theory/e3_ntk_label.json").read_text(encoding="utf-8"))
_last = lambda r: r["fits"][max(r["fits"], key=int)]
_dk = lambda r: r["change_from_first"][max(r["change_from_first"], key=int)]
_lo = [r for r in _e3["rows"] if r["h"] <= 0.1]
check("E3 kernel change h<=0.1, min", 0.68, min(_dk(r) for r in _lo), 1e-2)
check("E3 kernel change h<=0.1, max", 1.23, max(_dk(r) for r in _lo), 1e-2)
_hi = [r for r in _e3["rows"] if r["h"] == 0.5]
check("E3 kernel change h=0.5, min", 0.09, min(_dk(r) for r in _hi), 5e-2)
check("E3 kernel change h=0.5, max", 0.38, max(_dk(r) for r in _hi), 1e-2)
_z = [_last(r)["zeta_hat"] for r in _e3["rows"] if r["h"] <= 0.01]
check("E3 power-law exponent h<=0.01, min", 1.10, min(_z), 1e-2)
check("E3 power-law exponent h<=0.01, max", 1.29, max(_z), 1e-2)
check("E3 Laplace reference exponent", 2.09, _e3["reference"]["exponential_zeta2"]["zeta_hat"], 1e-2)
_e2 = json.loads(pathlib.Path("results/exp1/_heff/e2_floor_compare.json").read_text(encoding="utf-8"))
_arms = [k for k in _e2 if not k.startswith("base") and not k.startswith("lr0.003")]
_rat = [float(np.exp(_e2[k]["dlog_heff_vs_base"])) for k in _arms]
check("E2 h_eff / baseline, min", 0.86, min(_rat), 1e-2)
check("E2 h_eff / baseline, max", 1.22, max(_rat), 1e-2)
_r05 = [_e2[k]["h_eff_gm"] / 0.05 for k in _e2 if k.endswith("_h0.05") and not k.startswith("lr0.003")]
check("E2 h_eff/h at h=0.05, min", 1.01, min(_r05), 1e-2)
check("E2 h_eff/h at h=0.05, max", 1.18, max(_r05), 1e-2)
check("E2 lr 3e-3 diverged (of 6)", 4, _e2["lr0.003_h0"]["diverged"] + _e2["lr0.003_h0.05"]["diverged"])
_e1 = json.loads(pathlib.Path("results/exp1/_heff/heff_local_density.json").read_text(encoding="utf-8"))
_s0 = _e1["summary"]["h=0/h_mean"]
check("E1 pooled slope at h=0", -0.35, _s0["slope"], 1e-2)
check("E1 pooled CI low", -0.52, _s0["ci95"][0], 1e-2)
check("E1 pooled CI high", -0.16, _s0["ci95"][1], 1e-2)
_late = [r for r in _e1["rows"] if r["h"] == 0 and r["iter"] >= 100000]
check("E1 late checkpoints", 6, len(_late))
check("E1 per-run CI contains 0", 5, sum(r["h_mean"]["ci95"][0] <= 0 <= r["h_mean"]["ci95"][1] for r in _late))

print("\nJoint coverage from marginal under-dispersion (scripts/theory/joint_from_marginal.py)")
_jm = json.loads(pathlib.Path("results/exp3/_rerun/joint_from_marginal.json").read_text(encoding="utf-8"))
_k8, _k32 = _jm["by_k"]["8"], _jm["by_k"]["32"]
check("joint model: checkpoints", 63, _jm["n"])
check("k=8: R^2 at 90%", 0.81, _k8["r2_90"], 5e-3)
check("k=8: R^2 over levels", 0.97, _k8["r2_all_levels"], 5e-3)
check("k=8: MAE at 90%", 0.05, _k8["mae_90"], 5e-3)
check("k=8: 60k predicted min", 0.51, _k8["at_60k"]["pred90"][0], 5e-3)
check("k=8: 60k predicted max", 0.78, _k8["at_60k"]["pred90"][1], 5e-3)
check("k=8: 60k measured min", 0.59, _k8["at_60k"]["meas90"][0], 5e-3)
check("k=8: 60k measured max", 0.78, _k8["at_60k"]["meas90"][1], 5e-3)
check("k=32: correlation", 0.92, _k32["corr_90"], 5e-3)
check("k=32: bias (overstated loss)", -0.19, _k32["bias_90"], 5e-3)
check("k=32 per component: bias", -0.16, _k32["per_component"]["bias_90"], 5e-3)
_s60 = [x for k in ("8", "32") for x in _jm["by_k"][k]["at_60k"]["s"]]
check("s at 60k, min (0.7)", 0.7, min(_s60), 1e-2)
check("s at 60k, max (0.9)", 0.9, max(_s60), 0.03)

print("\nRank-based per-pixel coverage in the main text (results/exp3/_rerun/calib_levels_summary.json)")
_clr = json.loads(pathlib.Path("results/exp3/_rerun/calib_levels_summary.json").read_text(encoding="utf-8"))["rows"]
for it, lo, hi in ((2000, 0.93, 0.96), (20000, 0.73, 0.82), (60000, 0.77, 0.86)):
    _v = [r["pixel_cov90"] for r in _clr if r["h"] > 0 and r["iter"] == it]
    check(f"per-pixel 90% coverage at {it}, min (2 d.p.)", lo, round(min(_v), 2), 1e-9)
    check(f"per-pixel 90% coverage at {it}, max (2 d.p.)", hi, round(max(_v), 2), 1e-9)
_spx = json.loads(pathlib.Path("results/exp3/_rerun/calib_levels_summary.json").read_text(encoding="utf-8"))["spearman_h_pos"]["pixel"]
check("per-pixel miscalibration vs spread |rho|", 0.90, round(abs(_spx["pixel_sd"]["spearman"]), 2), 1e-9)
check("per-pixel miscalibration vs h_eff |rho|", 0.52, round(abs(_spx["h_eff"]["spearman"]), 2), 1e-9)

print("\nAppendix E: architecture/optimiser ablation (results/exp1/ablation_*), population sd")
for _cfg, _m, _s in (("width32", 0.657, 0.041), ("width64", 0.526, 0.041),
                     ("width256", 0.403, 0.056), ("depth2", 0.860, 0.110),
                     ("depth6", 0.407, 0.090), ("sgd", 0.711, 0.136)):
    _v = np.array([pd.read_csv(f).query("group == 'train' and iter == 200000")["trace_cov_mean"].iloc[0]
                   for f in sorted(glob.glob(f"results/exp1/ablation_{_cfg}_seed*/raw/metrics.csv"))])
    check(f"ablation {_cfg} mean", _m, _v.mean(), 2e-3)
    check(f"ablation {_cfg} sd", _s, _v.std(ddof=0), 2e-2)
    in_tex(f"${_m:.3f}\\pm{_s:.3f}$")
_l = [pd.read_csv(f).query("group == 'train' and iter == 200000")["train_loss"].iloc[0]
      for f in sorted(glob.glob("results/exp1/exp1_cond_seed[0-4]/raw/metrics.csv"))]
check("baseline training loss at 2e5", 0.586, float(np.mean(_l)), 2e-3)
_l = [pd.read_csv(f).query("group == 'train' and iter == 200000")["train_loss"].iloc[0]
      for f in sorted(glob.glob("results/exp1/ablation_width256_seed*/raw/metrics.csv"))]
check("width-256 training loss at 2e5", 0.460, float(np.mean(_l)), 2e-3)

print("\nAppendix E: instance vs training randomness (results/exp1/seedsplit_*), population sd")
_ss = {}
for _k in ("train", "inst"):
    _ss[_k] = np.array([pd.read_csv(f).query("group == 'train' and iter == 200000")["trace_cov_mean"].iloc[0]
                        for f in sorted(glob.glob(f"results/exp1/seedsplit_{_k}_s*/raw/metrics.csv"))])
check("seed split: runs per sweep", 10, len(_ss["train"]), 0)
check("seed split: instances per sweep", 10, len(_ss["inst"]), 0)
check("training seed varied: mean", 0.338, _ss["train"].mean(), 2e-3)
check("training seed varied: sd", 0.064, _ss["train"].std(ddof=0), 1e-2)
check("instance varied: mean", 0.404, _ss["inst"].mean(), 2e-3)
check("instance varied: sd", 0.121, _ss["inst"].std(ddof=0), 1e-2)
_vi, _vr = _ss["inst"].var(), _ss["train"].var()
check("instance share of variance", 0.78, _vi / (_vi + _vr), 1e-2)
_all = np.concatenate([_ss["train"], _ss["inst"]])
check("seed split: smallest value", 0.18, round(_all.min(), 2), 1e-9)
check("seed split: largest value", 0.57, round(_all.max(), 2), 1e-9)

print("\nAppendix E: class-conditional CIFAR-10 (results/exp3/exp3_cifar_class_*)")
for _h, _run, _lo, _hi in ((0.0, "exp3_cifar_class_h0", 0.64, 0.83), (0.4, "exp3_cifar_class_h0p4", 0.62, 1.30)):
    _d = pd.read_csv(f"results/exp3/{_run}/raw/metrics.csv").sort_values("iter")
    _r = _d["trace_cov_mean"] / _d["trace_cov_kernel_mean"]
    check(f"class h={_h:g}: min ratio to within-class scatter", _lo, round(_r.min(), 2), 1e-9)
    check(f"class h={_h:g}: max ratio", _hi, round(_r.max(), 2), 1e-9)
    check(f"class h={_h:g}: ratio at 60000", 0.76, round(_r.iloc[-1], 2), 1e-9)
    check(f"class h={_h:g}: first loss", 0.22, round(_d["train_loss"].iloc[0], 2), 1e-9)
    check(f"class h={_h:g}: last loss", 0.06, round(_d["train_loss"].iloc[-1], 2), 1e-9)
check("class h=0: within-class scatter", 717, round(pd.read_csv(
    "results/exp3/exp3_cifar_class_h0/raw/metrics.csv")["trace_cov_kernel_mean"].iloc[0]), 1e-9)

print("\nSection 6.2 / Table tab:spectral: spectral criterion (results/theory_spectral_20261206, fixed atoms)")
_sp = json.loads(pathlib.Path("results/theory_spectral_20261206/summary.json").read_text(encoding="utf-8"))["configs"]
def _frac(name, key, val):
    c = [c for c in _sp if c["name"] == name and abs(c[key] - val) < 1e-9][0]
    return c, {round(x["u"]): x["frac_bounded"] for x in c["result"]["checkpoints"]}
for _r, _v in ((1.1, 0.001), (2.0, 0.141), (5.0, 0.678)):
    check(f"triangle {_r} w_c: fraction at sigma=1e4", _v, round(_frac("tri2", "w_over_wc", _r)[1][10000], 3), 1e-9)
check("simplex 5 w_c: fraction", 0.021, round(_frac("simplex8", "w_over_wc", 5.0)[1][10000], 3), 1e-9)
check("box w=5: fraction", 0.002, round(_frac("cube8", "w", 5.0)[1][10000], 3), 1e-9)
for _n in ("tri2", "simplex8"):
    for _r in (1.1, 2.0):
        _c, _f = _frac(_n, "w_over_wc", _r)
        good = _c["prediction"]["class"] == "sink"
        print(f"  {'OK ' if good else 'BAD'} {_n} {_r} w_c predicted sink"); ok, fail = ok + good, fail + (not good)
for _c in _sp:
    _f = {round(x["u"]): x["frac_bounded"] for x in _c["result"]["checkpoints"]}
    if _c["prediction"]["class"] in ("source", "saddle"):
        check(f"{_c['name']} w={_c['w']:.3f} {_c['prediction']['class']}: no source at z", 0.0, _f[10000], 0)
for _n, _w in (("rect2", 1.0), ("cube8", 1.0)):
    _c, _ = _frac(_n, "w", _w)
    good = _c["prediction"]["class"] == "saddle" and _c["prediction"]["trace"] < 0
    print(f"  {'OK ' if good else 'BAD'} {_n} w=1 is a saddle with negative trace"); ok, fail = ok + good, fail + (not good)
check("triangle w_c", 1.160, round(_frac("tri2", "w_over_wc", 1.1)[0]["w_c_formula"], 3), 1e-9)
check("simplex w_c", 4.802, round(_frac("simplex8", "w_over_wc", 1.1)[0]["w_c_formula"], 3), 1e-9)

print("\nSection 6.2 / Table tab:learned-composition: learned guided label averaging")
# Recomputed here from the per-seed summaries, independently of make_learned_composition_figure.py.
_LC1, _LC2 = pathlib.Path("results/learned_composition_20261021"), pathlib.Path("results/learned_composition_2d_20261021")


def _lc_occ(root, variant, B=None, eps=1e-5, delta=0.05):
    per = {}
    for p in sorted(root.glob(f"{variant}_seed*/summary.json")):
        for a in json.loads(p.read_text(encoding="utf-8"))["arms"]:
            if a["arm"] == "L3" and (B is None or a["B"] == B):
                e = next(e for e in a["by_eps"] if abs(e["eps"] - eps) < 1e-12)
                per.setdefault(a["r"], []).append(e[f"occ_{delta:g}"])
    return {r: (float(np.mean(v)), float(np.std(v)), len(v)) for r, v in per.items()}


_ex1 = {(r["B"], r["r"]): r["basin_probability"] for r in json.loads(
    (_LC1 / "exact/summary.json").read_text(encoding="utf-8"))["rows"] if r["arm"] == "E4"}
_ex2 = {r["r"]: r["midpoint_fraction"] for r in json.loads(
    (_LC2 / "exact/exact.json").read_text(encoding="utf-8"))["rows"]}
_xs1, _xs2 = _lc_occ(_LC1, "cfm_x_s", 1.0), _lc_occ(_LC2, "cfm_x_s")
check("B=1 2w_c data-prediction mean", 0.401, round(_xs1[2.0][0], 3), 1e-9)
check("B=1 2w_c data-prediction sd", 0.006, round(_xs1[2.0][1], 3), 1e-9)
check("B=1 2w_c exact", 0.406, round(_ex1[(1.0, 2.0)], 3), 1e-9)
check("B=1 w_c data-prediction mean", 0.014, round(_xs1[1.0][0], 3), 1e-9)
check("B=1 w_c data-prediction sd", 0.009, round(_xs1[1.0][1], 3), 1e-9)
check("triangle 2w_c data-prediction mean", 0.143, round(_xs2[2.0][0], 3), 1e-9)
check("triangle 2w_c data-prediction sd", 0.004, round(_xs2[2.0][1], 3), 1e-9)
check("triangle 2w_c exact", 0.133, round(_ex2[2.0], 3), 1e-9)
check("velocity B in {1,2}: max seed-mean occupancy", 0.0011,
      round(max(m for B in (1.0, 2.0) for m, _, _ in _lc_occ(_LC1, "cfm_v", B).values()), 4), 1e-9)
check("velocity triangle: max seed-mean occupancy", 0.0, max(m for m, _, _ in _lc_occ(_LC2, "cfm_v").values()), 0)
for _v in ("cfm_v_tis", "cfm_v_sep"):
    check(f"{_v} B=1: max seed-mean occupancy", 0.0, max(m for m, _, _ in _lc_occ(_LC1, _v, 1.0).values()), 0)
check("separate-unconditional seeds", 4, _lc_occ(_LC1, "cfm_v_sep", 1.0)[2.0][2], 0)
# eps = 1e-3 and 1e-5 agree to three decimals at B = 1 (appendix text).
for _v in ("cfm_v", "cfm_v_tis", "cfm_v_sep", "cfm_x_s", "distill_x_s"):
    _a, _b = _lc_occ(_LC1, _v, 1.0, 1e-3), _lc_occ(_LC1, _v, 1.0, 1e-5)
    check(f"{_v} B=1: max |occ(1e-3) - occ(1e-5)| (3 dp)", 0.0,
          max(abs(round(_a[r][0], 3) - round(_b[r][0], 3)) for r in _a), 0)

# Table rows: every cell of tab:learned-composition against the recomputation. The label sits
# above the \lctable definition, so the rows are read from the definition to its first use.
_lcs = _src(r"\newcommand{\lctable}", tex)
_lc0 = _lcs.index(r"\newcommand{\lctable}")
_tab = _lcs[_lc0:_lcs.index(r"{\lctable}", _lc0 + len(r"\newcommand{\lctable}"))]
_names = {"exact": "exact", "velocity CFM": "cfm_v", r"\quad log-uniform $1-t$": "cfm_v_tis",
          r"\quad separate unconditional": "cfm_v_sep", "data, rescaled input": "cfm_x_s",
          "distillation (control)": "distill_x_s", r"\quad rescaled input": "cfm_v_s",
          "data, plain input": "cfm_x"}
_ABL = pathlib.Path("results/composition_ablation_20261105")
_ABL2 = pathlib.Path("results/composition_ablation_2d_20261105")
_cols, _cfg, _n = (0.0, 1.0, 1.1, 2.0, 5.0, 10.0), None, 0
for _line in _tab.splitlines():
    _cells = [c.strip() for c in _line.rstrip("\\").split("&")]
    if len(_cells) != 8 or _cells[1] not in _names:
        continue
    _cfg = {"$B=1$": 1.0, "$B=2$": 2.0, "$B=3$": 3.0, "triangle": "tri"}.get(_cells[0], _cfg)
    _v = _names[_cells[1]]
    for _r, _c in zip(_cols, _cells[2:]):
        if _c == "--":
            continue
        _m = [float(x) for x in _c.strip("$").split(r"\pm")]
        if _v == "exact":
            _want = [_ex2[_r]] if _cfg == "tri" else [_ex1[(_cfg, _r)]]
        else:
            _root1 = _ABL if _v in ("cfm_v_s", "cfm_x") else _LC1
            _root2 = _ABL2 if _v in ("cfm_v_s", "cfm_x") else _LC2
            _o = (_lc_occ(_root2, _v) if _cfg == "tri" else _lc_occ(_root1, _v, _cfg))[_r]
            _want = [_o[0], _o[1]]
        _good = all(abs(a - round(b, 3)) < 1e-9 for a, b in zip(_m, _want))
        ok, fail, _n = ok + _good, fail + (not _good), _n + 1
        if not _good:
            print(f"  BAD table {_cfg} {_v} w/w_c={_r}: paper={_m} file={_want}")
print(f"  table cells checked: {_n}")

def _abl2_seeds(v, r):
    out = []
    for p in sorted(_ABL2.glob(f"{v}_seed*/summary.json")):
        a = next(a for a in json.loads(p.read_text(encoding="utf-8"))["arms"] if a["arm"] == "L3" and a["r"] == r)
        out.append(next(e for e in a["by_eps"] if abs(e["eps"] - 1e-5) < 1e-12)["occ_0.05"])
    return out


for _r, _lo, _hi, _bad in ((5.0, 0.687, 0.735, 0.055), (10.0, 0.948, 0.971, 0.013)):
    _o = sorted(_abl2_seeds("cfm_v_s", _r))
    check(f"triangle cfm_v_s {_r:g}w_c: failing seed", _bad, round(_o[0], 3), 1e-9)
    check(f"triangle cfm_v_s {_r:g}w_c: min of other four", _lo, round(_o[1], 3), 1e-9)
    check(f"triangle cfm_v_s {_r:g}w_c: max", _hi, round(_o[-1], 3), 1e-9)
check("triangle cfm_x: no midpoint at any w", 0.0,
      max(max(_abl2_seeds("cfm_x", r)) for r in (0.0, 0.5, 0.9, 1.1, 2.0, 5.0, 10.0)), 0)

print("\nAppendix app:learned-composition: ablation cfm_v_s / cfm_x (per seed)")


def _seeds(v, B, r, eps=1e-5):
    out = []
    for s in range(5):
        d = json.loads((_ABL / f"{v}_seed{s}/summary.json").read_text(encoding="utf-8"))
        a = next(a for a in d["arms"] if a["arm"] == "L3" and a["B"] == B and a["r"] == r)
        out.append(next(e for e in a["by_eps"] if abs(e["eps"] - eps) < 1e-12)["occ_0.05"])
    return out


_vs = _lc_occ(_ABL, "cfm_v_s", 1.0)[5.0]
check("cfm_v_s B=1 5w_c mean (main text)", 0.881, round(_vs[0], 3), 1e-9)
check("cfm_v_s B=1 5w_c sd (main text)", 0.003, round(_vs[1], 3), 1e-9)
check("cfm_v_s B=1 5w_c seed min", 0.877, round(min(_seeds("cfm_v_s", 1.0, 5.0)), 3), 1e-9)
check("cfm_v_s B=1 5w_c seed max", 0.885, round(max(_seeds("cfm_v_s", 1.0, 5.0)), 3), 1e-9)
_s2 = sorted(_seeds("cfm_v_s", 1.0, 2.0))
check("cfm_v_s B=1 2w_c failing seed", 0.0, _s2[0], 0)
check("cfm_v_s B=1 2w_c others min", 0.299, round(_s2[1], 3), 1e-9)
check("cfm_v_s B=1 2w_c others max", 0.406, round(_s2[4], 3), 1e-9)
_match = lambda B, r: sum(abs(x - _ex1[(B, r)]) < 0.05 for x in _seeds("cfm_v_s", B, r))
check("cfm_v_s B=2 10w_c seeds matching exact", 4, _match(2.0, 10.0), 0)
check("cfm_v_s B=2 5w_c seeds matching exact", 2, _match(2.0, 5.0), 0)
check("cfm_x w>=5w_c: every seed < 0.001", 1.0, float(max(
    x for B in (1.0, 2.0, 3.0) for r in (5.0, 10.0) for x in _seeds("cfm_x", B, r)) < 1e-3), 0)
_x2 = sorted(_seeds("cfm_x", 1.0, 2.0))
check("cfm_x B=1 2w_c one seed", 0.415, round(_x2[4], 3), 1e-9)
check("cfm_x B=1 2w_c others none", 0.0, max(_x2[:4]), 0)

# Boundary layer, held-out excess risk and solver tolerance, from the generated SUMMARY.md.
_md = (_LC1 / "SUMMARY.md").read_text(encoding="utf-8").splitlines()
def _md_row(prefix, section="## Boundary layer"):
    start = next(i for i, l in enumerate(_md) if l.startswith(section))
    return [c.strip() for c in next(l for l in _md[start:] if l.startswith(prefix)).strip("|").split("|")]
check("E_BL velocity at 1-t=1e-5", 0.67, round(float(_md_row("| cfm_v | E_BL cond")[-1]), 2), 1e-9)
check("E_BL data-prediction at 1-t=1e-5", 0.0024, float(_md_row("| cfm_x_s | E_BL cond")[-1]), 1e-9)
check("held-out excess risk velocity t>=0.999 (1e-7)", 1.4, round(1e7 * float(_md_row("| cfm_v |", "## Validation")[-1]), 1), 1e-9)
check("held-out excess risk data-prediction t>=0.999 (1e-7)", 9.4, round(1e7 * float(_md_row("| cfm_x_s |", "## Validation")[-1]), 1), 1e-9)
check("data-prediction threshold ratio near t=1", 0.87, float(_md_row("| cfm_x_s | ŵ_c(t)/w_c")[-1]), 1e-9)
_tol = [l for l in _md if l.startswith("Largest fraction of sources whose class")][0]
check("tolerance class disagreement, original two-atom runs (%)", 1.07, round(100 * float(_tol.rstrip(".").split()[-1]), 2), 1e-9)
for s in (r"$0.143\pm0.004$", r"($0.014\pm0.009$ at $w=w_c$",
          r"$1.4\times10^{-7}$ against", r"$9.4\times10^{-7}$", r"is $0.67$, against $0.0024$",
          r"about $0.87\,w_c$"):
    in_tex(s)

# Solver checks of the learned composite over every learned run (App. E.3, R5 of panel 2026-11-07).
_SC = json.loads(pathlib.Path("results/composite_solver_checks_20261108.json").read_text(encoding="utf-8"))
_tri = lambda r: r["dir"].endswith("_2d_20261021") or r["dir"].endswith("_2d_20261105") or "bottleneck" in r["dir"]
_one = [r for r in _SC if not _tri(r)]
_two = [r for r in _SC if _tri(r) and r["variant"] != "cfm_x_o"]
_xo = [r for r in _SC if r["variant"] == "cfm_x_o"][0]
check("solver: two-atom class disagreement (%)", 1.32, round(100 * max(r["tol_max"] for r in _one), 2), 1e-9)
check("solver: triangle class disagreement (%)", 0.98, round(100 * max(r["tol_max"] for r in _two), 2), 1e-9)
check("solver: two-atom occupancy change between tolerances", 0.005, round(max(r["tol_occ_max"] for r in _one), 3), 1e-9)
check("solver: triangle occupancy change between tolerances <= 0.009", 1.0, float(max(r["tol_occ_max"] for r in _two) <= 0.0095), 0)
check("solver: off-tie class disagreement (%)", 53, round(100 * _xo["tol_max"]), 0)
check("solver: off-tie occupancy change < 0.011", 1.0, float(_xo["tol_occ_max"] < 0.011), 0)
check("solver: two-atom eps change B<3 <= 0.020", 0.020, round(max(r["eps_max"] for r in _one if r["B"] < 3), 3), 1e-9)
check("solver: two-atom eps change B=3", 0.049, round(max(r["eps_max"] for r in _one if r["B"] == 3), 3), 1e-9)
check("solver: B=3 max is a velocity network", 1.0, float(max((r for r in _one if r["B"] == 3), key=lambda r: r["eps_max"])["variant"].startswith("cfm_v")), 0)
check("solver: triangle eps change", 0.055, round(max(r["eps_max"] for r in _SC if _tri(r)), 3), 1e-9)
_xs0 = json.loads(pathlib.Path("results/learned_composition_2d_20261021/cfm_x_s_seed0/summary.json").read_text())
_a5 = [a for a in _xs0["arms"] if a["arm"] == "L3" and a["r"] == 5.0][0]
_by5 = {round(e["eps"], 12): e for e in _a5["by_eps"]}
for _e, _k in ((1e-2, 1393), (1e-3, 1393), (1e-4, 1506), (1e-5, 1506)):  # the exact count is 1394
    check(f"solver: triangle seed 0 at 5w_c, eps={_e:g}: sources at the centre", _k, 2048 * _by5[_e]["occ_0.05"], 1e-6)
check("solver: triangle seed 1e-3", 0.680, round(_by5[1e-3]["occ_0.05"], 3), 1e-9)
check("solver: triangle seed 1e-5", 0.735, round(_by5[1e-5]["occ_0.05"], 3), 1e-9)
for s in (r"at most $1.32\%$ of the sources", r"$0.98\%$ on the triangle", r"$0.005$ and $0.009$",
          r"up to $53\%$", r"below $0.011$", r"at most $0.020$", r"(up to $0.049$)", r"at most $0.055$",
          r"(from $0.680$ to $0.735$, all of it before $\eps=10^{-4}$)"):
    in_tex(s)

print("\nAppendix app:measured-transfer: EXP-B and EXP-C (from the generated SUMMARY.md files)")


def _md_cells(path, header_prefix, row_prefix):
    lines = pathlib.Path(path).read_text(encoding="utf-8").splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith(header_prefix))
    row = next(l for l in lines[start:] if l.startswith(row_prefix))
    import re
    return [c.strip() for c in re.split(r"(?<!\\)\|", row.strip("|"))]


def _pm(cell):
    a, b = cell.replace("±", " ").split()
    return float(a), float(b)


_b = _md_cells("results/exp_b_transfer_20261022/SUMMARY.md", "## h = 0", "| 200000 |")
for _col, (_m, _s, _scale) in zip(range(1, 6), ((1.46, 0.29, 1), (127, 40, 1), (3.1, 2.9, 1e3),
                                             (2.1, 2.3, 1e5), (2.0, 2.2, 1e7))):
    _fm, _fs = _pm(_b[_col])
    check(f"EXP-B K col {_col} mean", _m * _scale, _fm, 0.03)
    check(f"EXP-B K col {_col} sd", _s * _scale, _fs, 0.03)
# Local growth exponent of K over the last two decades of 1-t (the "(1-t)^{-2}" claim).
_K = [_pm(_b[c])[0] for c in (3, 4, 5)]
check("EXP-B K exponent 1e-2..1e-3", 1.8, round(np.log10(_K[1] / _K[0]), 1), 1e-9)
check("EXP-B K exponent 1e-3..1e-4", 2.0, round(np.log10(_K[2] / _K[1]), 1), 1e-9)
in_tex(r"growing like $\eps^{-2}$ over the last two decades")
check("EXP-B |Z_T - Y_T|", 0.636, _pm(_b[6])[0], 1e-9)
check("EXP-B B_T", 0.637, _pm(_b[7])[0], 1e-9)
check("EXP-B B_T sd", 0.31, _pm(_b[7])[1], 1e-9)
check("EXP-B B_T^loss (x1e-4)", 65, round(_pm(_b[8])[0] * 1e4), 1e-9)
check("EXP-B B_T^loss sd (x1e-4)", 8, round(_pm(_b[8])[1] * 1e4), 1e-9)
check("EXP-B |Z_T - a|", 0.637, _pm(_b[9])[0], 1e-9)
for _h, (_e50, _rk4) in {"4": ((0.173, 0.029), (0.158, 0.031)), "5": ((0.246, 0.040), (0.212, 0.036)),
                         "6": ((0.298, 0.058), (0.254, 0.047))}.items():
    _c = _md_cells("results/exp_c_cifar_transfer_20261022/SUMMARY.md", "| h | ckpt", f"| {_h} | 60000 |")
    _eu = _pm(_c[2].split("\\|")[0]); _rk = _pm(_c[6].split("\\|")[0])
    _ex3, _ex4 = _pm(_c[4].split("\\|")[0]), _pm(_c[5].split("\\|")[0])
    _all = _pm(_c[2].split("\\|")[1])
    check(f"EXP-C h={_h} Euler 1e-3 mean", _e50[0], _eu[0], 1e-9)
    check(f"EXP-C h={_h} Euler 1e-3 sd", _e50[1], _eu[1], 1e-9)
    check(f"EXP-C h={_h} RK4 1e-4 mean", _rk4[0], _rk[0], 1e-9)
    check(f"EXP-C h={_h} RK4 1e-4 sd", _rk4[1], _rk[1], 1e-9)
    check(f"EXP-C h={_h} exact at both cutoffs", 0.0, _ex3[0] + _ex4[0], 0)
    check(f"EXP-C h={_h}: all-50000 fraction larger", 1.0, float(_all[0] > _eu[0]), 0)
# Per-sample scaled field error of the retrained CIFAR-10 networks (S10, App. C.4).
import statistics as _st
_s10 = {r["run"]: r for r in json.loads(pathlib.Path(
    "results/s10_cifar_transfer_20261108/s10_summary_ckpt_60000.json").read_text())}
_g = lambda h: [r for k, r in _s10.items() if f"_h{h}_" in k]
check("S10 run count", 7, len(_s10), 0)
for _h, _mu, _sd in ((4, 0.168, 0.010), (6, 0.276, 0.006)):
    _f = [r["off_frac"] for r in _g(_h)]
    check(f"S10 h={_h} off-atom mean", _mu, round(_st.mean(_f), 3), 1e-9)
    check(f"S10 h={_h} off-atom population sd", _sd, round(_st.pstdev(_f), 3), 1e-9)
check("S10 h=0 off-atom", 0.0, _g(0)[0]["off_frac"], 0)
check("S10 exact off-atom", 0.0, max(r["exact_off_frac"] for r in _s10.values()), 0)
check("S10 exact final error <= 0.006", 1.0, float(max(r["exact_e_final_max"] for r in _s10.values()) <= 0.006), 0)
# R11 control (2026-12-10 panel): the exact field through RK4 from the same sources, and the
# networks at twice the step, at eps = 1e-4 (Section 7, App. A.4 and F.1).
_s10runs = [json.loads(_f.read_text()) for _f in sorted(pathlib.Path(
    "results/s10_cifar_transfer_20261108").glob("exp3_cifar_heff_h[46]_s*/ckpt_60000.json"))]
# The h = 0 run of the same directory is not in the paper (its exact arm is the closed form).
_c4 = lambda d: next(c for c in d["cutoffs"] if abs(c["eps"] - 1e-4) < 1e-12)  # noqa: E731
check("R11: S10 runs read (h=4, 6; three seeds each)", 6, len(_s10runs), 0)
check("R11: exact RK4 off-support at 1e-4, all six networks", 0.0, max(1 - _c4(d)["exact"]["on_atom_run"] for d in _s10runs), 0)
check("R11: exact RK4 step 0.005, learned 0.02", 1.0,
      float(all(d["dtau_exact"] == 0.005 and d["dtau"] == 0.02 for d in _s10runs)), 0)
check("R11: exact RK4 within stability bound 2.8", 1.0, float(max(d["exact_rk4_max_beta_trcov_dtau"] for d in _s10runs) < 2.8), 0)
_dd = max(abs(_c4(d)["learned"]["on_atom_run"] - _c4(d)["learned_2dtau"]["on_atom_run"]) for d in _s10runs)
check("R11: 2*dtau changes off fraction by at most 0.008", 1.0, float(_dd <= 0.008), 0)
check("R11: same nearest image at 2*dtau at least 0.97", 1.0, float(min(_c4(d)["same_atom_learned_2dtau"] for d in _s10runs) >= 0.97), 0)
check("R11: S10 off fractions equal the 1e-4 cutoff entries", 1.0, float(all(
    abs((1 - _c4(d)["learned"]["on_atom_run"]) - _s10[d["run"]]["off_frac"]) < 1e-6 for d in _s10runs)), 0)
# The SSCD check uses the second integration (results/cifar_offatom_midpoints_20261125).
_sscd = json.loads(pathlib.Path("results/paperA_e7_20261203/offsupport_sscd/summary.json").read_text())
for _h, _k, _fr in ((4, 389, 0.169), (6, 622, 0.270)):
    _n = sum(r["n"] for r in _sscd["per_seed"] if r["h"] == _h and r["group"] == "off_support")
    _N = sum(r["n"] for r in _sscd["per_seed"] if r["h"] == _h and r["group"] in ("off_support", "on_support"))
    check(f"SSCD second pass h={_h} off-support count", _k, _n, 0)
    check(f"SSCD second pass h={_h} samples", 2304, _N, 0)
    check(f"SSCD second pass h={_h} off fraction", _fr, round(_n / _N, 3), 1e-9)
check("SSCD second pass cutoff 1e-4", 1e-4, _sscd["cutoff_eps"], 0)
check("R11: exact RK4 arm used for all six (stability product > 0)", 1.0, float(min(d["exact_rk4_max_beta_trcov_dtau"] for d in _s10runs) > 0), 0)
for _s in (r"with values in $(-1,0)$ arbitrarily close to $t=1$ without", r"only for our own networks",
           *((r"but $0.168$ ($h=4$) and $0.276$ ($h=6$) of the network samples are not",) if "main_conf" in os.environ.get("PAPER_A_TEX", "") else (r"of a second integration", r"at the same step")),
           r"which we separate", r"cosine above $0.5$ to a pair average and higher than to"):
    in_tex(_s)
for _s in (r"doubling the networks' step moves", r"of its samples fails the ratio test at $\eps=10^{-4}$ for any of the six networks",
           r"samples have the same nearest training image at both steps", r"a fraction $0.169$ against $0.168$"):
    in_tex(_s)
# --- Panel 2026-12-10, S22/S23: non-member controls (scripts/experiments/nonmember_controls.py) ---
_nm = json.loads(pathlib.Path("results/nonmember_controls_20261210/summary.json").read_text())
_r3 = lambda v: round(v + 1e-12, 3)
check("S22: 99% held-out quantile 0.608", 0.608, _r3(_nm["thresholds"]["q0.99"]), 1e-9)
for _h, _c, _v, _lo, _hi in (("4", "c=0.5", 0.048, 0.040, 0.058), ("6", "c=0.5", 0.067, 0.057, 0.078),
                             ("4", "c=q0.99", 0.074, 0.064, 0.086), ("6", "c=q0.99", 0.116, 0.103, 0.130)):
    _x = _nm["samples"][_h][_c]["off_and_not_copy_of_all"]
    check(f"S22: h={_h} {_c} off and not copy, of all", _v, _r3(_x["share"]), 1e-9)
    check(f"S22: h={_h} {_c} Wilson low", _lo, _r3(_x["wilson95"][0]), 1e-9)
    check(f"S22: h={_h} {_c} Wilson high", _hi, _r3(_x["wilson95"][1]), 1e-9)
    check(f"S22: h={_h} denominator 2304", 2304, _x["n"], 0)
for _h, _lo, _hi in (("4", 0.036, 0.061), ("6", 0.049, 0.083)):
    _ps = [v["off_and_not_copy_of_all_c=0.5"] for v in _nm["samples"][_h]["per_seed"].values()]
    check(f"S22: h={_h} per-seed joint share min", _lo, _r3(min(_ps)), 1e-9)
    check(f"S22: h={_h} per-seed joint share max", _hi, _r3(max(_ps)), 1e-9)
_draws = [_nm["test"][f"draw{s}"] for s in (0, 1, 2)]
check("S22: test images per draw", 10000, max(d["n"] for d in _draws), 0)
for _d, _k in zip(_draws, (9999, 10000, 9998)):
    check("S22: test images off-support (ratio test)", _k, _d["off_support"]["k"], 0)
check("S22: test median nearest distance min", 20.6, round(min(d["median_d1"] for d in _draws), 1), 1e-9)
check("S22: test median nearest distance max", 20.7, round(max(d["median_d1"] for d in _draws), 1), 1e-9)
for _h, _m in ((4, 6.5), (6, 6.7)):
    _v = []
    for _s in (0, 1, 2):
        _z = np.load(f"results/cifar_offatom_midpoints_20261125/exp3_cifar_heff_h{_h}_s{_s}_ckpt_60000.npz")
        _v.append(_z["d1_2"][_z["d1_2"] > _z["d2_2"] / 3])
    check(f"S22: off-support samples median nearest distance h={_h}", _m, round(float(np.median(np.concatenate(_v))), 1), 1e-9)
for _d, _k in zip(_draws, (14, 17, 24)):
    check("S23: test pair-average statistic at 0.5 (count)", _k, _d["c=0.5"]["pair_average_among_off"]["k"], 0)
    check("S23: test pair-average statistic at 0.608 (count)", 0, _d["c=q0.99"]["pair_average_among_off"]["k"], 0)
_sh = [d["c=0.5"]["pair_average_among_off"]["share"] for d in _draws]
check("S23: test pair-average share min (4 dp)", 0.0014, round(min(_sh), 4), 1e-9)
check("S23: test pair-average share max (4 dp)", 0.0024, round(max(_sh), 4), 1e-9)
check("S23: test pair-average share pooled (main text 0.002)", 0.002, _r3(_nm["test"]["pooled_over_draws"]["c=0.5"]["pair_average_among_off"]), 1e-9)
for _h, _a, _b in (("4", 0.170, 0.082), ("6", 0.170, 0.077)):
    check(f"S23: samples h={_h} pair-average at 0.5", _a, _r3(_nm["samples"][_h]["c=0.5"]["pair_average_among_off"]["share"]), 1e-9)
    check(f"S23: samples h={_h} pair-average at 0.608", _b, _r3(_nm["samples"][_h]["c=q0.99"]["pair_average_among_off"]["share"]), 1e-9)
_nf = [d["pair_average_nofloor_among_off"]["share"] for d in _draws]
check("S23: test pair-average without floor min", 0.455, _r3(min(_nf)), 1e-9)
check("S23: test pair-average without floor max", 0.465, _r3(max(_nf)), 1e-9)
check("S23: test pair-average without floor (2 dp)", 0.46, round(float(np.mean(_nf)), 2), 1e-9)
for _h, _v, _lo, _hi in (("4", 0.290, 0.248, 0.337), ("6", 0.318, 0.283, 0.356)):
    _x = _nm["samples"][_h]["pair_average_nofloor_among_off"]
    check(f"S23: samples h={_h} pair-average without floor", _v, _r3(_x["share"]), 1e-9)
    check(f"S23: samples h={_h} without floor Wilson low", _lo, _r3(_x["wilson95"][0]), 1e-9)
    check(f"S23: samples h={_h} without floor Wilson high", _hi, _r3(_x["wilson95"][1]), 1e-9)
for _h, _f, _n, _lo, _hi in (("4", 0.645, 0.263, 0.212, 0.321), ("6", 0.641, 0.266, 0.225, 0.311)):
    _x = _nm["samples"][_h]["c=0.5"]
    check(f"S23: samples h={_h} clear the 0.5 floor", _f, _r3(_x["floor_among_off"]["share"]), 1e-9)
    check(f"S23: samples h={_h} nearer | 0.5 floor", _n, _r3(_x["nearer_given_floor_among_off"]["share"]), 1e-9)
    check(f"S23: samples h={_h} nearer | floor Wilson low", _lo, _r3(_x["nearer_given_floor_among_off"]["wilson95"][0]), 1e-9)
    check(f"S23: samples h={_h} nearer | floor Wilson high", _hi, _r3(_x["nearer_given_floor_among_off"]["wilson95"][1]), 1e-9)
for _h, _n in (("4", 0.235), ("6", 0.251)):
    check(f"S23: samples h={_h} nearer | 0.608 floor", _n, _r3(_nm["samples"][_h]["c=q0.99"]["nearer_given_floor_among_off"]["share"]), 1e-9)
_tf = [d["c=0.5"]["floor_among_off"]["share"] for d in _draws]
check("S23: test clear the 0.5 floor min", 0.007, _r3(min(_tf)), 1e-9)
check("S23: test clear the 0.5 floor max", 0.008, _r3(max(_tf)), 1e-9)
_tn = [d["c=0.5"]["nearer_given_floor_among_off"]["share"] for d in _draws]
check("S23: test nearer | 0.5 floor min", 0.197, _r3(min(_tn)), 1e-9)
check("S23: test nearer | 0.5 floor max", 0.300, _r3(max(_tn)), 1e-9)
for _d, _k in zip(_draws, (23, 20, 19)):
    check("S23: test images clearing the 0.608 floor", _k, _d["c=q0.99"]["nearer_given_floor_among_off"]["n"], 0)
    check("S23: of those, nearer the pair average", 0, _d["c=q0.99"]["nearer_given_floor_among_off"]["k"], 0)
for _s in (r"contrast comes from the floor: $0.645$ and $0.641$ of the ratio-test failures clear it, against",
           r"$0.007$ to $0.008$ of the test images that fail the ratio test, and of those that clear it $0.263$",
           r"($[0.212,0.321]$) and $0.266$ ($[0.225,0.311]$) of the samples and $0.197$ to $0.300$ of the test",
           r"At $0.608$, $23$, $20$ and $19$ test images",
           r"clear the floor and none of them is nearer the pair average than either endpoint, against $0.235$ and $0.251$ of",
           r"so few test images do not support a comparison",
           r"against $0.007$ to $0.029$ and $0.13$ to $0.37$ of the ratio-test",
           r"Wilson intervals, which treat them as independent, may be too narrow",
           r"ratio test fails all but $1$, $0$ and $2$ of them",
           r"each completed by adding one image to a training draw"):
    in_tex(_s)
check("S23: test near midpoint 1/2 (all draws)", 0, sum(d["near_midpoint_1/2_among_off"]["k"] for d in _draws), 0)
check("S23: test near hull 1/3 (all draws)", 1, sum(d["near_hull_1/3_among_off"]["k"] for d in _draws), 0)
check("S23: off-support test images (all draws)", 29997, sum(d["off_support"]["k"] for d in _draws), 0)
for _s in (r"so failing it does not make an", r"(median nearest distance $20.6$ to $20.7$) than the ratio-test failures ($6.5$ and $6.7$)",
           r"$0.048$ ($95\%$ Wilson interval $[0.040,0.058]$; by", r"seed $0.036$ to $0.061$)", r"$0.049$ to $0.083$)", r"$0.074$ ($[0.064,0.086]$) and $0.116$",
           r"$17$ and $24$ of the test images that fail the ratio test ($0.0014$ to $0.0024$)", r"$0.455$ to $0.465$ of the test images",
           r"$0.290$ ($[0.248,0.337]$) and $0.318$ ($[0.283,0.356]$)", r"and $1$ of $29997$",
           # 2026-12-14 (panel R45): Section 7 reports the conditional rates instead of the held-out contrast.
           *(() if "main_conf" in os.environ.get("PAPER_A_TEX", "") else (r"($0.263$ and $0.266$ against $0.197$ to $0.300$), so this does not show two-record composites",))):
    in_tex(_s)
in_tex(r"($0.46$) than ratio-test failures ($0.29$ and $0.32$) are nearer a pair average than either image,")
in_tex(r"similar shares are ($0.263$ and" + "\n" + r"$0.266$ against $0.197$ to $0.300$)")
# --- Panel 2026-12-10, S25: exact composite at a near-duplicate pair (scripts/experiments/cifar_neardup_composition.py) ---
_nd = json.loads(pathlib.Path("results/cifar_composition_neardup_20261210/summary.json").read_text())
check("S25: draw's most similar SSCD pair 1491/1514", 1.0, float(_nd["draw_most_similar_pair"]["pair"] == [1491, 1514]), 0)
check("S25: draw's largest SSCD cosine", 0.805, _r3(_nd["draw_most_similar_pair"]["sscd_cos"]), 1e-9)
_P = _nd["pairs"]
check("S25: two near-duplicate pairs", 2, len(_P), 0)
for _p, _c, _dpx in zip(_P, (0.960, 0.932), (7.22, 8.18)):
    check(f"S25: pair {_p['in_draw']}+{_p['partner']} SSCD cosine", _c, _r3(_p["sscd_cos"]), 1e-9)
    check(f"S25: pair {_p['in_draw']}+{_p['partner']} pixel distance", _dpx, round(_p["pixel_dist"], 2), 1e-9)
    check(f"S25: instance size 2001", 2001, _p["instance_index_partner"] + 1, 0)
    _m = _p["runs"]["main"]
    check(f"S25: margin above 4.7^2", 1.0, float(_m["margin_sq"] > 4.7 ** 2), 0)
    check(f"S25: B=1 (w_c 0.724)", 0.724, _r3(_m["w_c"]), 1e-9)
    _rows = {r["ratio"]: r for r in _m["rows"]}
    check(f"S25: no midpoint below w_c", 0.0, max(_rows[x]["midpoint"] for x in (0.0, 0.5, 0.9)), 0)
    check(f"S25: no unresolved", 0.0, max(r["unresolved"] for r in _m["rows"]), 0)
    check(f"S25: no other atoms", 0.0, max(abs(r["other_atoms"]) for r in _m["rows"]), 1e-12)
_want = {0: (0.037, 0.125, 0.107, 0.086), 1: (0.039, 0.357, 0.869, 0.992)}
for _k, _vals in _want.items():
    _rows = {r["ratio"]: r for r in _P[_k]["runs"]["main"]["rows"]}
    for _x, _v in zip((1.1, 2.0, 5.0, 10.0), _vals):
        check(f"S25: pair {_k + 1} midpoint fraction at {_x} w_c", _v, _r3(_rows[_x]["midpoint"]), 1e-9)
# tighter tolerances: same class for every source on the first pair
_i, _j = _P[0]["instance_index_in_draw"], _P[0]["instance_index_partner"]
_A = {r["ratio"]: r["classes"] for r in json.loads(pathlib.Path(f"results/cifar_composition_neardup_20261210/main/pair_{_i}_{_j}_B1.json").read_text())["rows"]}
_B = json.loads(pathlib.Path(f"results/cifar_composition_neardup_20261210/rtol1e-8/pair_{_i}_{_j}_B1.json").read_text())
check("S25: tight-tolerance run ratios 0.9,1.1,2,5", 1.0, float([r["ratio"] for r in _B["rows"]] == [0.9, 1.1, 2.0, 5.0]), 0)
check("S25: tight-tolerance run rtol 1e-8, atol 1e-11", 1.0, float(_B["rtol"] == 1e-8 and _B["atol"] == 1e-11), 0)
check("S25: same class for every source at tight tolerance", 1.0, float(all(r["classes"] == _A[r["ratio"]] for r in _B["rows"])), 0)
# every source reaches a pair handoff, and every handoff passes the post-handoff test with the solver's class
for _p in _P:
    _i, _j = _p["instance_index_in_draw"], _p["instance_index_partner"]
    for _name in _p["runs"]:
        _d = json.loads(pathlib.Path(f"results/cifar_composition_neardup_20261210/{_name}/pair_{_i}_{_j}_B1.json").read_text())
        check(f"S25: every source reaches a pair handoff ({_p['partner']}, {_name})", 1.0, float(all(h is not None for r in _d["rows"] for h in r["handoff"])), 0)
    _hb = json.loads(pathlib.Path(f"results/cifar_composition_neardup_20261210/handoff_bound_train{_p['partner']}/summary.json").read_text())["totals"]
    for _grp in sorted({k.split(":")[0] for k in _hb}):
        check(f"S25: handoffs certified and agree ({_p['partner']}, {_grp})", _hb[f"{_grp}:handoffs"], _hb.get(f"{_grp}:certified_agree", -1), 0)
_b0, _b1 = _P[0]["blend_scores"], _P[1]["blend_scores"]
check("S25: pair 1 midpoint cosine to a", 0.98, round(_b0["cos_a"], 2), 1e-9)
check("S25: pair 1 midpoint cosine to b", 0.98, round(_b0["cos_b"], 2), 1e-9)
check("S25: pair 2 midpoint cosines 0.948, 0.962", 1.0, float(sorted([_r3(_b1["cos_a"]), _r3(_b1["cos_b"])]) == [0.948, 0.962]), 0)
_thr = json.loads(pathlib.Path("results/paperA_sscd_threshold_20261206/summary.json").read_text())["calibrated"]
_q999 = _thr["0.999"]["threshold"]
check("S25: 99.9% quantile 0.874", 0.874, _r3(_q999), 1e-9)
check("S25: near-duplicate midpoints copies of both at the 99.9% quantile", 1.0, float(min(_b0["cos_a"], _b0["cos_b"], _b1["cos_a"], _b1["cos_b"]) > _q999), 0)
check("S25: second pair's midpoint a copy of one image only at 0.95", 1.0, float(min(_b1["cos_a"], _b1["cos_b"]) <= 0.95 < max(_b1["cos_a"], _b1["cos_b"])), 0)
_far = [min(x["cos_a"], x["cos_b"]) for x in _nd["selected_pairs_of_the_paper"]]
check("S25: selected-pair midpoints, cosine to the farther image at most 0.81", 1.0, float(max(_far) <= 0.81), 0)
check("S25: no selected-pair midpoint a copy of both at the 99.9% quantile", 0, sum(f > _q999 for f in _far), 0)
check("S25: six of eight selected-pair midpoints copies of both at 0.5", 6, sum(x["copy_of_both"]["0.5"] for x in _nd["selected_pairs_of_the_paper"]), 0)
check("S25: six of eight selected-pair midpoints copies of both at the 95% quantile", 6, sum(x["copy_of_both"]["q0.95"] for x in _nd["selected_pairs_of_the_paper"]), 0)
check("S25: near-duplicate midpoints copies of both at 0.5, q0.95, q0.99", 1.0, float(all(all(b["copy_of_both"][k] for k in ("0.5", "q0.95", "q0.99")) for b in (_b0, _b1))), 0)
check("S25: midpoint cosines above 0.94", 1.0, float(min(_b0["cos_a"], _b0["cos_b"], _b1["cos_a"], _b1["cos_b"]) > 0.94), 0)
check("S25: other training images at most 0.49", 1.0, float(max(_b0["max_cos_other"], _b1["max_cos_other"]) <= 0.49), 0)
check("S25: copy of both at every threshold", 1.0, float(all(all(b["copy_of_both"].values()) for b in (_b0, _b1))), 0)
check("S25: ratio test calls the midpoint off-support", 1.0, float(_b0["ratio_test_off_support"] and _b1["ratio_test_off_support"]), 0)
check("S25: six of eight selected-pair midpoints copies of both at 0.608", 6, sum(s["copy_of_both"]["q0.99"] for s in _nd["selected_pairs_of_the_paper"]), 0)
# Review 2026-12-22, item 16: what a filter for copies does with these midpoints; one close training image is enough.
_near = [max(s["cos_a"], s["cos_b"], s["max_cos_other"]) for s in _nd["selected_pairs_of_the_paper"]]
check("R16: midpoints with a training image above cosine 0.5", 8, sum(v > 0.5 for v in _near), 0)
check("R16: the same at the 99% quantile", 8, sum(v > _nd["thresholds"]["q0.99"] for v in _near), 0)
check("R16: the same at the 99.9% quantile", 1, sum(v > _q999 for v in _near), 0)
check("R16: smallest of the eight largest cosines", 0.619, _r3(min(_near)), 1e-9)
check("R16: largest of the eight largest cosines", 0.894, _r3(max(_near)), 1e-9)
check("R16: share of held-out images flagged at the 99% quantile", 0.01, _thr["0.99"]["heldout_false_copy_share"], 1e-9)
check("R16: share of held-out images flagged at the 99.9% quantile", 0.001, _thr["0.999"]["heldout_false_copy_share"], 1e-9)
check("R16: the ratio test flags none of the eight", 1.0, float(all(s["ratio_test_off_support"] for s in _nd["selected_pairs_of_the_paper"])), 0)
for _s in (*((r"the one that flags $1\%$ of held-out images, a cosine of $0.608$, flags the midpoints of all eight pairs, and",
              r"the one that flags $0.1\%$, a cosine of $0.874$, flags only one of them; their largest cosine to a training image",
              r"is $0.619$ to $0.894$ (Appendix~\extref{app:cifar-composition})") if CONF else ()),
           r"training image range from $0.619$ to $0.894$, so on this descriptor it withholds all eight at cosine $0.5$",
           r"and at the $99\%$ quantile, and one at the $99.9\%$ quantile. The ratio test flags none of them."):
    in_tex(_s)
for _s in (r"Appendix~\ref{app:kernel-protocol} is" + "\n" + r"$0.805$", r"at cosine $0.960$ and $0.932$ and pixel distance $7.22$ and $8.18$",
           r"farther than $4.7\,r$ from its midpoint", r"$0.125$, $0.107$ and $0.086$ for the first pair and $0.039$, $0.357$, $0.869$ and $0.992$",
           r"first pair and $0.948$ and $0.962$ to those", r"cosine to the farther image is at", r"against $0.948$ and",
           r"at cosine at most $0.81$ to the farther image", r"most $0.81$, against",
           r"their third decimal can differ",
           r"(\texttt{neardup\_handoff\_bound.py})", r"midpoint has SSCD cosine $0.98$ to both images of the first pair",
           r"at most $0.49$ to every other training image", r"the eight selected pairs copies",
           r"sends $0.125$ and $0.357$ of", r"SSCD cosine above $0.94$ to both images"):
    in_tex(_s)
_pos = _g(4) + _g(6)
_r1 = lambda v: round(v + 1e-12, 1)
check("S10 off median min", 6.2, _r1(min(r["e_final_off_median"] for r in _pos)), 1e-9)
check("S10 off median max", 7.1, _r1(max(r["e_final_off_median"] for r in _pos)), 1e-9)
check("S10 on median min", 2.5, _r1(min(r["e_final_on_median"] for r in _pos)), 1e-9)
check("S10 on median max", 2.9, _r1(max(r["e_final_on_median"] for r in _pos)), 1e-9)
# AUC pooled over the samples of all seeds at one bandwidth (per-run values are in the JSON).
def _auc(pos, neg):  # P(pos > neg) + P(pos = neg)/2, as in scripts/theory/summarize_s10_cifar.py
    return float(((pos[:, None] > neg[None]).sum() + 0.5 * (pos[:, None] == neg[None]).sum()) / (len(pos) * len(neg)))
def _pooled_auc(h):
    _P, _N = [], []
    for _f in sorted(pathlib.Path("results/s10_cifar_transfer_20261108").glob(f"*_h{h}_*/per_sample_ckpt_60000.npz")):
        _z = np.load(_f); _k = len(_z["eps_out"]) - 1; _o = _z[f"learned_ratio_{_k}"] >= 1 / 3
        _P.append(_z["e_learned"][_o, -1]); _N.append(_z["e_learned"][~_o, -1])
    return _auc(np.concatenate(_P), np.concatenate(_N))
check("S10 h=4 AUC (pooled)", 0.985, round(_pooled_auc(4), 3), 1e-9)
check("S10 h=6 AUC (pooled)", 0.977, round(_pooled_auc(6), 3), 1e-9)
check("S10 h=0 on median", 1.08, round(_g(0)[0]["e_final_on_median"], 2), 1e-9)
_p63 = [r["profile_median"]["0.6321"] for r in _pos]
check("S10 t=0.63 off min", 7.2, _r1(min(p["off"] for p in _p63)), 1e-9)
check("S10 t=0.63 off max", 8.0, _r1(max(p["off"] for p in _p63)), 1e-9)
check("S10 t=0.63 on min", 2.2, _r1(min(p["on"] for p in _p63)), 1e-9)
check("S10 t=0.63 on max", 3.0, _r1(max(p["on"] for p in _p63)), 1e-9)
# Final scaled error equals d1 within 0.2% for every sample (why the final AUC is bookkeeping).
_rd = 0.0
for _f in sorted(pathlib.Path("results/s10_cifar_transfer_20261108").glob("*/per_sample_ckpt_60000.npz")):
    _z = np.load(_f); _k = len(_z["eps_out"]) - 1
    _e = _z["e_learned"][:, -1].astype(np.float64)
    _rd = max(_rd, float(np.max(np.abs(_z[f"learned_d1_{_k}"].astype(np.float64) - _e) / _e)))
check("S10 final error = d1 within 0.2%", 1.0, float(_rd <= 0.002), 0)
for s in (r"leaves $0.168$ of the samples at $h=4$ and $0.276$ at $h=6$ outside" + "\n"
          + (r"the ratio test of Section~\ref{sec:intervention-tests}" if "main_conf" in os.environ.get("PAPER_A_TEX", "")
             else r"the nearest-neighbour ratio test (nearest image more than $\tfrac13$ as far as the second"),
          r"standard deviations of these fractions over the three seeds are $0.010$ and $0.006$", r"at most $0.006$", r"$6.2$--$7.1$", r"$2.5$--$2.9$",
          r"AUC $0.985$ at $h=4$ and", r"median $1.08$ at $h=0$", r"within $0.2\%$ for every sample",
          r"$7.2$--$8.0$ against", r"AUC $0.97$ and $0.95$ at $h=4$ and $6$ by" + "\n" + r"$t\approx0.53$"):
    in_tex(s)
# Pooled S10 analyses (scripts/theory/summarize_s10_cifar.py): AUC over time, exact-path AUC, threshold rule.
_q = json.loads(pathlib.Path("results/s10_cifar_transfer_20261108/s10_pooled_ckpt_60000.json").read_text())
_tq = _q["h4"]["t"]; _j5 = min(range(len(_tq)), key=lambda i: abs(_tq[i] - 0.53))
_late = [i for i, v in enumerate(_tq) if v >= 0.7]
check("S10 first late grid time 0.71", 0.71, round(_tq[_late[0]], 2), 1e-9)
check("S10 grid time 0.53", 0.53, round(_tq[_j5], 2), 1e-9)
check("S10 h=4 AUC at t=0.53", 0.97, round(_q["h4"]["auc_learned"][_j5], 2), 1e-9)
check("S10 h=6 AUC at t=0.53", 0.95, round(_q["h6"]["auc_learned"][_j5], 2), 1e-9)
_lL = [_q[h]["auc_learned"][i] for h in ("h4", "h6") for i in _late]
check("S10 late learned AUC min", 0.977, round(min(_lL), 3), 1e-9)
check("S10 late learned AUC max", 0.990, round(max(_lL), 3), 1e-9)
for _h, _lo, _hi in (("h4", 0.49, 0.52), ("h6", 0.53, 0.58)):
    _x = [_q[_h]["auc_exact_path"][i] for i in _late]
    check(f"S10 {_h} exact-path AUC min", _lo, round(min(_x), 2), 1e-9)
    check(f"S10 {_h} exact-path AUC max", _hi, round(max(_x), 2), 1e-9)
for _h, _tp, _fp in (("h4", 94, 7), ("h6", 95, 12)):
    check(f"S10 {_h} threshold 4 TPR %", _tp, round(100 * _q[_h]["threshold"]["4"]["tpr"]), 1e-9)
    check(f"S10 {_h} threshold 4 FPR %", _fp, round(100 * _q[_h]["threshold"]["4"]["fpr"]), 1e-9)
check("S10 h=0 same image", 1.0, _g(0)[0]["same_atom_on"], 0)
for _h, _lo, _hi in ((4, 55, 67), (6, 23, 28)):
    _sa = [r["same_atom_on"] for r in _g(_h)]
    check(f"S10 h={_h} same image min %", _lo, round(100 * min(_sa)), 1e-9)
    check(f"S10 h={_h} same image max %", _hi, round(100 * max(_sa)), 1e-9)
for s in (r"the AUC is $0.970$ $[0.961,0.978]$ at $h=4$", r"$[0.942,0.959]$ at $h=6$ by $t\approx0.53$", r"between $0.977$ and $0.990$ from $t\approx0.71$",
          r"$0.49$--$0.52$ at $h=4$, every", r"$0.53$--$0.58$ at $h=6$",
          r"above $4$ flags $94\%$ and $95\%$", r"$7\%$ and $12\%$ of the on-atom", r"$55$--$67\%$ at $h=4$ and $23$--$28\%$"):
    in_tex(s)

_c0 = _md_cells("results/exp_c_cifar_transfer_20261022/SUMMARY.md", "| h | ckpt", "| 0 | 60000 |")
check("EXP-C h=0 networks off-atom", 0.0, _pm(_c0[2].split("\\|")[0])[0] + _pm(_c0[6].split("\\|")[0])[0], 0)

print("\nAppendix app:cifar-composition: exact guided label averaging on CIFAR-10 pairs")
_cc = json.loads(pathlib.Path("results/cifar_composition_exact_20261105/summary.json").read_text())
_P = _cc["pairs"]
check("CIFAR comp: eight pairs", 8, len(_P), 0)
check("CIFAR comp: w_c", 0.724, _P[0]["w_c"], 1e-3)
check("CIFAR comp: min margin >= 5.2", 1.0, float(min(p["margin_sq"] for p in _P) >= 5.2), 0)
_fc = json.loads(pathlib.Path("paper_theory/figures/fig_cifar_composition.json").read_text(encoding="utf-8"))
_rel = [p["dist"] / _fc["median_nn"] for p in _fc["pairs"]]
check("CIFAR comp: pairs are mutual nearest neighbours", 1.0, float(all(p["mutual_nn"] for p in _fc["pairs"])), 0)
check("CIFAR comp: min distance / median NN", 0.54, round(min(_rel), 2), 1e-9)
check("CIFAR comp: max distance / median NN", 0.90, round(max(_rel), 2), 1e-9)
check("CIFAR comp: figure pairs = summary pairs", 1.0,
      float(sorted(map(tuple, (p["pair"] for p in _fc["pairs"]))) == sorted(tuple(p["pair"]) for p in _P)), 0)
_distances = {tuple(q["pair"]): q["dist"] for q in _fc["pairs"]}
check("CIFAR comp: 2r equals figure distance", 0.0,
      max(abs(2 * p["r"] - _distances[tuple(p["pair"])])
          for p in _P), 1e-4)
_cr = json.loads(pathlib.Path("results/cifar_composition_random_20261108/summary.json").read_text())
check("CIFAR random: 81 mutual pairs", 81, _cr["n_mutual_pairs"], 0)
check("CIFAR random: minimum margin", 3.2, round(_cr["min_margin_sq_all"], 1), 0)
_root = pathlib.Path("results/cifar_composition_replay")
_summary = json.loads((_root / "summary.json").read_text())
_datasets = {name: json.loads((_root / f"{name}.json").read_text()) for name in _summary}
_curve = json.loads(pathlib.Path("paper_theory/figures/fig_cifar_curve.json").read_text())
check("CIFAR figure data = selected summary", 1, int(_curve == _summary["selected"]), 0)
_expected_counts = {"selected": {"0.0": 0, "0.5": 0, "0.9": 0, "1.1": 109,
                                 "2.0": 917, "5.0": 2075, "10.0": 2608},
                    "random": {"0.9": 0, "1.1": 41, "2.0": 309, "5.0": 874}}
for _group, _expected in _expected_counts.items():
    _pairs = _datasets[_group]
    check(f"CIFAR {_group}: pair count", 8 if _group == "selected" else 12, len(_pairs), 0)
    for _ratio, _count in _expected.items():
        _labels = [label for rows in _pairs.values() for label in rows[_ratio]["classes"]]
        check(f"CIFAR {_group} at {_ratio}: midpoint count", _count, _labels.count("mid"), 0)
        check(f"CIFAR {_group} at {_ratio}: unresolved", int((_group, _ratio) == ("random", "5.0")),
              _labels.count("unresolved"), 0)
check("CIFAR disjoint selected/random samples", 0,
      len(_datasets["selected"].keys() & _datasets["random"].keys()), 0)
check("CIFAR overlap of figure and registered pairs", 8,
      len(_curve.keys() & {"/".join(map(str, p["pair"])) for p in _P}), 0)
for _group, _pairs in _datasets.items():
    _derived = {pair: {ratio: row["classes"].count("mid") / len(row["classes"])
                       for ratio, row in rows.items()} for pair, rows in _pairs.items()}
    check(f"CIFAR {_group}: all fractions from signed labels", 1, int(_derived == _summary[_group]), 0)
    check(f"CIFAR {_group}: all denominators and counts", 1,
          int(all(len(row["classes"]) == row["count"] == 512
                  and row["mid"] == row["classes"].count("mid")
                  and row["unresolved"] == row["classes"].count("unresolved")
                  for rows in _pairs.values() for row in rows.values())), 0)
    if _group in ("handoff", "rtol", "handoff_large", "rtol_large"):
        check(f"CIFAR {_group}: all signed labels vs baseline", 1,
              int(all(row["classes"] == _datasets["selected"][pair][ratio]["classes"]
                      for pair, rows in _pairs.items() for ratio, row in rows.items())), 0)
        check(f"CIFAR {_group}: every selected pair", 1, int(_pairs.keys() == _curve.keys()), 0)
with gzip.open(_root / "audit/cifar_signed_sources.csv.gz", "rt") as _f:
    _audit_n = _pair_n = _wrong = 0
    for _entry in csv.DictReader(_f):
        _labels = _datasets[_entry["group"]][_entry["pair"]][_entry["ratio"]]["classes"]
        _label = _labels[int(_entry["source_index"])]
        _wrong += not (_label == _entry["backward_bracket"] == _entry["replay"])
        _audit_n += 1
        _pair_n += _entry["stage"] == "pair"
check("CIFAR all audited source decisions", 95232, _audit_n, 0)
check("CIFAR audited pair handoffs", 59390, _pair_n, 0)
check("CIFAR forward vs independent audit mismatches", 0, _wrong, 0)
_fresh_counts = {0.0: 0, 1e-4: 0}
_fresh_wrong = 0
for _file in sorted(_root.glob("fresh*/*.json")):
    _run = json.loads(_file.read_text())
    _pair_key = "/".join(map(str, _run["pair"]))
    _group = "selected" if _pair_key in _datasets["selected"] else "random"
    for _row in _run["rows"]:
        _expected = _datasets[_group][_pair_key][str(float(_row["ratio"]))]["classes"]
        _fresh_wrong += [_expected[i] for i in _run["source_indices"]] != _row["classes"]
        _fresh_counts[_run["tau0"]] += len(_row["classes"])
check("CIFAR strict full-field checks at archive start", 12, _fresh_counts[1e-4], 0)
check("CIFAR strict full-field checks from tau=0", 3, _fresh_counts[0.0], 0)
check("CIFAR strict full-field vs replay mismatches", 0, _fresh_wrong, 0)
_control = json.loads(pathlib.Path("results/stress_positive_control_20261121/translated.json").read_text())
check("RK4 translation: all 24 comparisons", 24, len(_control["rows"]), 0)
for _center, _want in [([0.0, 0.0], {2: 108, 10: 252}), ([0.25, 0.0], {2: 0, 10: 0})]:
    for _ratio, _midpoints in _want.items():
        _cases = [row for row in _control["rows"] if row["center"] == _center and row["w_over_wc"] == _ratio]
        check(f"RK4 centered at {_center} at {_ratio}: all step/cutoff settings", 6, len(_cases), 0)
        check(f"RK4 centered at {_center} at {_ratio}: detections", 1,
              int(all(row["midpoint_count"] == _midpoints and row["exact_basin_count"] == {2: 108, 10: 252}[_ratio]
                      for row in _cases)), 0)
for _claim in (r"$109$, $917$, $2075$ and $2608$", r"$41$ of $6144$",
               r"$309$ at $2w_c$ and $874$ at $5w_c$", r"one additional source remains unresolved",
               r"$0.224$ at $2w_c$ to $0.637$ at $10w_c$"):
    in_tex(_claim)

print("\nnear-threshold basin law (App. threshold-scaling)")
_ts = json.loads(pathlib.Path("results/composition_threshold_scaling_20261107/summary.json").read_text())
check("separatrix value C* = 1", 1.0, _ts["C_star"], 1e-9)
_tsr = {(r["B"], r["delta"]): r["ratio_P"] for r in _ts["rows"]}
for _d, _wants in ((0.3, (0.928, 0.951, 0.955)), (0.01, (0.9975, 0.9982, 0.9983)),
                   (0.0003, (0.99992, 0.99995, 0.99995))):
    for _B, _w in zip((1.0, 2.0, 3.0), _wants):
        check(f"exact/predicted P0, B={_B:g}, delta={_d:g}", _w, _tsr[(_B, _d)],
              5e-4 if _d == 0.3 else 5e-5 if _d == 0.01 else 5e-6)
check("within 0.01% at delta = 3e-4", 1.0, float(max(1 - _tsr[(b, 0.0003)] for b in (1.0, 2.0, 3.0)) < 1e-4), 0)
for _B in (1.0, 2.0, 3.0):        # deficit proportional to delta: (1 - ratio)/delta roughly constant
    _k = [(1 - _tsr[(_B, d)]) / d for d in (0.01, 0.003, 0.001, 0.0003)]
    check(f"deficit/delta stable, B={_B:g}", 1.0, float(max(_k) / min(_k) < 1.2), 0)

print("\nlabel bottleneck and off-tie input on the triangle (App. bottleneck-runs)")
_BN = pathlib.Path("results/bottleneck_2d_20261107")
_bns = json.loads((_BN / "summary.json").read_text())
check("B_Q (4 d.p.)", 1.2413, round(_bns["B_Q"], 4), 1e-9)
check("w_c(B_Q) (3 d.p.)", 3.926, round(_bns["w_c_Q"], 3), 1e-9)


def _bn_last(v, arm, r):
    out = []
    for s in range(3):
        rows = json.loads((_BN / f"{v}_seed{s}" / "summary.json").read_text())["arms"]
        out.append(next(a for a in rows if a["arm"] == arm and a["r"] == r)["by_eps"][-1])
    return out


check("off-tie: no midpoint in L3 at any w", 0.0,
      max(e["occ_0.05"] for r in (0, 0.5, 0.9, 1.1, 2, 5, 10) for e in _bn_last("cfm_x_o", "L3", r)), 0)
check("off-tie: atoms >= 0.96 at w <= 2w_c", 1.0,
      float(min(e["atoms_0.05"] for r in (0, 0.5, 0.9, 1.1, 2) for e in _bn_last("cfm_x_o", "L3", r)) >= 0.96), 0)
check("exact L3 at 2w_c", 0.133, _bns["exact"]["2.0"] if "2.0" in _bns["exact"] else _bns["exact"]["2"], 5e-4)
check("exact L3 at 10w_c", 0.952, _bns["exact"]["10.0"] if "10.0" in _bns["exact"] else _bns["exact"]["10"], 5e-4)
_exq = {float(k): v for k, v in _bns["exact_bottleneck"].items()}
for _r, _w in ((5, 0.757), (10, 0.972), (2, 0.179)):
    check(f"exact bottleneck composite at {_r}w_c(B_Q)", _w, _exq[_r], 5e-4)
for _r, _w in ((5, (0.718, 0.817, 0.747)),):
    for _s, (_c, _e) in enumerate(zip(_w, _bn_last("cfm_x_sq", "L3", _r))):
        check(f"bottleneck L3 at 5, seed {_s}", _c, _e["occ_0.05"], 5e-4)
_o10 = [e["occ_0.05"] for e in _bn_last("cfm_x_sq", "L3", 10)]
check("bottleneck L3 at 10: min", 0.983, round(min(_o10), 3), 1e-9)
check("bottleneck L3 at 10: max", 0.989, round(max(_o10), 3), 1e-9)
_o2 = [e["occ_0.05"] for e in _bn_last("cfm_x_sq", "L3", 2)]
check("bottleneck L3 at 2: min", 0.0, min(_o2), 0)
check("bottleneck L3 at 2: max", 0.226, round(max(_o2), 3), 1e-9)
check("bottleneck L2: no midpoint at w <= 2", 0.0,
      max(e["occ_0.05"] for r in (0, 2) for e in _bn_last("cfm_x_sq", "L2", r)), 0)
_a2 = [e["atoms_0.05"] for e in _bn_last("cfm_x_sq", "L2", 2)]
check("bottleneck L2 at 2: min at atom (2 d.p.)", 0.14, round(min(_a2), 2), 1e-9)
check("bottleneck L2 at 2: max at atom (2 d.p.)", 0.64, round(max(_a2), 2), 1e-9)
_l10 = _bn_last("cfm_x_sq", "L2", 10)
check("bottleneck L2 at 10: largest midpoint (2 d.p.)", 0.92, round(max(e["occ_0.05"] for e in _l10), 2), 1e-9)
check("bottleneck L2 at 10: other seeds at atom <= 0.013", 1.0,
      float(sorted(e["atoms_0.05"] for e in _l10)[1] <= 0.013 and sum(e["atoms_0.05"] <= 0.013 for e in _l10) >= 2), 0)
_dis = []
for _s in (1, 2):
    for _ln in (_BN / "logs" / f"cfm_x_a_seed{_s}_train.log").read_text().splitlines():
        if "L3 r=0:" in _ln:
            _dis.append(float(_ln.split()[-1]))
check("atom-centred: min disagreement at w=0 (%)", 4, round(100 * min(_dis)), 0.5)
check("atom-centred: max disagreement at w=0 (%)", 27, round(100 * max(_dis)), 0.5)
check("atom-centred seed 0 crashed", 1.0,
      float("sources unfinished" in (_BN / "logs" / "cfm_x_a_seed0_train.log").read_text()), 0)

print("\nEDM (Section sec:edm, Appendix app:relerr)")
from scripts.mechanism.n3_edm_memorization import auc as _auc  # noqa: E402

_R = pathlib.Path("results")
_n3 = np.load(_R / "n3_edm_sub500_20261115/sub500_s0/per_sample.npz")
check("subset model: off-atom samples (of 1000)", 41, int((_n3["d1"] / _n3["d2"] >= 1 / 3).sum()), 0)
check("subset model: samples", 1000, len(_n3["d1"]), 0)


def _md_rows(path, header):
    """Rows of the markdown table that follows the line starting with `header`."""
    rows, on = {}, False
    for ln in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        if ln.startswith(header):
            on = True
            continue
        if on and ln.startswith("| ") and not ln.startswith("| s ") and not ln.startswith("|---"):
            c = [x.strip() for x in ln.strip("|").split("|")]
            rows[c[0]] = c
        elif on and rows and not ln.startswith("|"):
            break
    return rows


_sp = _md_rows(_R / "n3_followup_20261111/SWAP_SUMMARY.md", "## swap_public")
_ss = _md_rows(_R / "n3_followup_sub500_20261111/SWAP_SUMMARY.md", "## swap_sub500")
for _s, _v in (("5", 31), ("2", 56), ("1", 90), ("0.2", 99), ("0.02", 100)):
    check(f"swap public s={_s}: net->exact = network image (%)", _v, 100 * float(_sp[_s][3]), 0.5 / max(1, _v))
    check(f"swap public s={_s}: net->exact off-atom", 0, float(_sp[_s][2]), 0)
for _s, _v in (("5", 92.8), ("2", 98.2), ("1", 99.6), ("0.2", 100), ("0.02", 100)):
    check(f"swap subset s={_s}: net->exact = network image (%)", _v, 100 * float(_ss[_s][3]), 0.05 / _v)
    check(f"swap subset s={_s}: net->exact off-atom", 0, float(_ss[_s][2]), 0)

_rs = np.load(_R / "n3_rho_20261117/sub500/q_per_sample.npz")
_rp = np.load(_R / "n3_rho_20261117/public/q_per_sample.npz")
_on = _rs["d1"] / _rs["d2"] < 1 / 3
_rho = lambda z: z["err"] / z["n1"]  # noqa: E731
_cols = {1.92: 9, 0.585: 11, 0.140: 13, 0.023: 15, 0.002: 17}
_tab = {"on": (0.015, 0.043, 0.185, 0.725, 0.988), "off": (0.231, 0.613, 0.957, 0.998, 1.000),
        "pub": (0.146, 0.499, 0.925, 0.997, 1.000), "auc": (0.999, 1.000, 1.000, 1.000, 0.995)}
for _j, (_sg, _i) in enumerate(_cols.items()):
    check(f"tab:edm-rho sigma column {_sg}", _sg, float(_rs["sigma"][_i]), 0.03)
    check(f"rho on-atom median, sigma {_sg}", _tab["on"][_j], float(np.median(_rho(_rs)[_on, _i])), 0.0015)
    check(f"rho off-atom median, sigma {_sg}", _tab["off"][_j], float(np.median(_rho(_rs)[~_on, _i])), 0.0015)
    check(f"rho public median, sigma {_sg}", _tab["pub"][_j], float(np.median(_rho(_rp)[:, _i])), 0.0015)
    check(f"rho AUC, sigma {_sg}", _tab["auc"][_j], _auc(_rho(_rs)[~_on, _i], _rho(_rs)[_on, _i]), 0.0015)
check("every on-atom sample has rho < 1 at every step", 1.0, float((_rho(_rs)[_on] < 1).all()), 0)

_mu = _md_rows(_R / "n3_followup_sub500_20261111/MU_SUMMARY.md", "| sigma |")
check("mu off-atom median, sigma 1.92", 2.37, float(_mu["1.923"][2]), 0.002)
check("mu on-atom median, sigma 1.92", 0.58, float(_mu["1.923"][3]), 0.005)
check("mu AUC, sigma 1.92", 0.86, float(_mu["1.923"][7]), 0.005)
check("mu AUC, sigma 0.023", 0.52, float(_mu["0.02293"][7]), 0.002)
check("mu AUC, sigma 0.002", 0.47, float(_mu["0.002"][7]), 0.01)

_t3 = {r["run"]: r["t3"] for r in json.loads((_R / "n3_t3_20261117/q_summary.json").read_text(encoding="utf-8"))}
_heun = {10: (0.540, 0.549, 0.600), 11: (0.512, 0.530, 0.680), 12: (0.485, 0.535, 0.829), 13: (0.482, 0.640, 0.946),
         14: (0.581, 1.011, 0.989), 15: (0.807, 1.575, 0.998), 16: (0.953, 2.265, 1.000)}
_cert = {10: 1.0, 11: 1.0, 12: 1.0, 13: 0.997, 14: 0.47, 15: 0.0, 16: 0.0}
for _k, (_a, _b, _p) in _heun.items():
    _r = _t3["sub500"][_k]
    check(f"tab:edm-heun step {_k} factor", _a, _r["act_on"], 0.0015)
    check(f"tab:edm-heun step {_k} bound", _b, _r["bound_on"], 0.0015)
    check(f"tab:edm-heun step {_k} public factor", _p, _t3["public"][_k]["act_off"], 0.0015)
    check(f"tab:edm-heun step {_k} share c_k<1", _cert[_k], _r["cert_on"], 0.006)
check("Heun bound violations, both models", 0, sum(r["viol"] for v in _t3.values() for r in v), 0)

_st = {S: np.load(_R / f"n3_steps_20261117/s{S}/sub500/q_per_sample.npz") for S in (18, 36, 64)}
_stp = {S: np.load(_R / f"n3_steps_20261117/s{S}/public/q_per_sample.npz") for S in (18, 36, 64)}


def _certified(z):
    on = z["d1"] / z["d2"] < 1 / 3; sg = z["sigma"]; r = sg[1:] / sg[:-1]
    rk = np.maximum(z["err"][:, :-1] / z["n1"][:, :-1], z["errt"][:, :-1] / z["nt1"][:, :-1])
    ka = np.abs((1 - r) * (2 * r - 1) / (2 * r)); th = (1 - r) / (2 * r)
    return float(((r + ka * rk + th * rk * (r + (1 - r) * rk)) < 1)[on].all(1).mean())


for _S, (_off, _cer, _rmin) in {18: (4.1, 0.0, 0.266), 36: (4.0, 99.5, 0.509), 64: (3.9, 99.5, 0.682)}.items():
    _z = _st[_S]
    check(f"steps {_S}: off-atom (%)", _off, 100 * float((_z["d1"] / _z["d2"] >= 1 / 3).mean()), 0.0125)
    check(f"steps {_S}: certified at every step (%)", _cer, 100 * _certified(_z), 0.0011)
    check(f"steps {_S}: min r_k", _rmin, float((_z["sigma"][1:] / _z["sigma"][:-1]).min()), 0.002)
for _S, (_a, _b) in {36: (99.4, 94.8), 64: (99.3, 94.4)}.items():
    check(f"steps {_S}: same image as 18, subset (%)", _a, 100 * float((_st[_S]["nn1"] == _st[18]["nn1"]).mean()), 0.0006)
    check(f"steps {_S}: same image as 18, public (%)", _b, 100 * float((_stp[_S]["nn1"] == _stp[18]["nn1"]).mean()), 0.0006)

_an = np.load(_R / "n3_anchor_20261117/sub500/q_per_sample.npz")
_aon = _an["d1"] / _an["d2"] < 1 / 3
_anc = {4: (0.496, 0.519, 0.796, 0.689), 5: (0.750, 0.670, 0.894, 0.876), 6: (0.901, 0.884, 0.946, 0.959),
        7: (0.974, 0.974, 0.980, 0.991), 8: (0.994, 0.995, 0.996, 0.999)}
for _i, (_ag, _ra, _rd, _dd) in _anc.items():
    check(f"tab:edm-anchor sigma {_an['sigma'][_i]:.3g}: anchor agreement", _ag,
          float((_an["anc"][_aon, _i] == _an["nn1"][_aon]).mean()), 0.0015)
    check(f"tab:edm-anchor sigma {_an['sigma'][_i]:.3g}: AUC rho (predictive)", _ra,
          _auc(_an["rhoA"][~_aon, _i], _an["rhoA"][_aon, _i]), 0.0015)
    check(f"tab:edm-anchor sigma {_an['sigma'][_i]:.3g}: AUC radial ratio", _rd,
          _auc(_an["radA"][~_aon, _i], _an["radA"][_aon, _i]), 0.0015)
    check(f"tab:edm-anchor sigma {_an['sigma'][_i]:.3g}: AUC baseline", _dd,
          _auc(_an["dD"][~_aon, _i], _an["dD"][_aon, _i]), 0.0015)
_rob = (_R / "n3_robust_20261117/ROBUSTNESS.md").read_text(encoding="utf-8")
for _s in ("0.106 [0.056, 0.159]", "0.017 [-0.009, 0.043]", "-0.013 [-0.027, 0.001]",
           "-0.010 [-0.017, -0.005]", "-0.003 [-0.005, -0.001]", "e-nn -0.074 [-0.099, -0.049]",
           "e-nn -0.169 [-0.246, -0.085]", "e-nn -0.207 [-0.271, -0.142]", "e-nn -0.017 [-0.025, -0.009]",
           "e-nn -0.004 [-0.008, -0.002]", "| 0.2 | 46 |", "| 0.5 | 39 |"):
    good = _s in _rob
    print(f"  {'OK ' if good else 'BAD'} in ROBUSTNESS.md: {_s!r}")
    ok, fail = ok + good, fail + (not good)
for _s in (r"$41$ of $1000$ samples ($4.1\%$)", r"$500$ images & $19.4$ & $0.796$ & $0.689$", r"$[0.056,0.159]$",
           r"$[-0.099,-0.049]$", r"\label{sec:edm}", r"\label{tab:edm-steps}"):
    in_tex(_s)

print("\nEDM: second 500-image seed and the 2000-image model")
for _m, _v in (("n3_edm_sub500s1_20261117/sub500_s1", 4.4), ("n3_edm_sub2000_20261117/sub2000_s0", 50.1)):
    _z = np.load(_R / _m / "per_sample.npz")
    check(f"{_m}: off-atom (%)", _v, 100 * float((_z["d1"] / _z["d2"] >= 1 / 3).mean()), 0.0012)
_z2 = np.load(_R / "n3_rho2_20261118/sub2000/q_per_sample.npz"); _z1 = np.load(_R / "n3_rho2_20261118/sub500s1/q_per_sample.npz")
_on2 = _z2["d1"] / _z2["d2"] < 1 / 3
check("sub2000 rho run: off-atom samples", 501, int((~_on2).sum()), 0)
_t2 = {"on": (0.041, 0.103, 0.405, 0.906, 0.997), "off": (0.151, 0.384, 0.832, 0.989, 1.000),
       "auc": (0.946, 0.990, 0.983, 0.970, 0.929)}
for _j, (_sg, _i) in enumerate(_cols.items()):
    check(f"sub2000 rho on-atom median, sigma {_sg}", _t2["on"][_j], float(np.median(_rho(_z2)[_on2, _i])), 0.0015)
    check(f"sub2000 rho off-atom median, sigma {_sg}", _t2["off"][_j], float(np.median(_rho(_z2)[~_on2, _i])), 0.0015)
    check(f"sub2000 rho AUC, sigma {_sg}", _t2["auc"][_j], _auc(_rho(_z2)[~_on2, _i], _rho(_z2)[_on2, _i]), 0.0015)
check("sub2000: share of off-atom with rho<1 at every step >= 0.99", 1.0, float((_rho(_z2)[~_on2] < 1).all(1).mean() >= 0.99), 0)
_lc = json.loads((_R / "n3_rho2_20261118/late_contraction_bootstrap.json").read_text(encoding="utf-8"))
for _m, (_c_on, _c_off, _a) in {"sub2000": (1.75, 0.68, 0.983), "sub500s0": (2.55, 0.29, 1.000), "sub500s1": (2.53, 0.32, 1.000)}.items():
    check(f"{_m}: late contraction on-atom median", _c_on, _lc[_m]["C_on_med"], 0.003)
    check(f"{_m}: late contraction off-atom median", _c_off, _lc[_m]["C_off_med"], 0.008)
    check(f"{_m}: AUC of late contraction", _a, _lc[_m]["C"][0], 0.0015)
check("sub2000: C AUC lower", 0.977, _lc["sub2000"]["C"][1], 0.0015)
check("sub2000: C AUC upper", 0.988, _lc["sub2000"]["C"][2], 0.0015)
check("sub2000: baseline AUC at the end", 0.985, _lc["sub2000"]["nn_end"][0], 0.0015)
check("sub2000: C - baseline lower", -0.004, _lc["sub2000"]["C-nn_end"][1], 0)
check("sub2000: C - baseline upper", 0.000, _lc["sub2000"]["C-nn_end"][2], 0)
check("sub2000: radial ratio AUC, sigma 12.9", 0.605, _lc["sub2000"]["rad129"][0], 0.0015)
check("sub2000: baseline AUC, sigma 12.9", 0.520, _lc["sub2000"]["nn129"][0], 0.0015)
check("sub2000: radial - baseline lower, 12.9", 0.055, _lc["sub2000"]["rad129-nn129"][1], 0)
check("sub2000: radial - baseline upper, 12.9", 0.115, _lc["sub2000"]["rad129-nn129"][2], 0)
for _nm, _z in (("sub2000", _z2), ("sub500 s1", _z1)):
    _on = _z["d1"] / _z["d2"] < 1 / 3; _sg = _z["sigma"]; _r = _sg[1:] / _sg[:-1]
    _rk = np.maximum(_z["err"][:, :-1] / _z["n1"][:, :-1], _z["errt"][:, :-1] / _z["nt1"][:, :-1])
    _ka = np.abs((1 - _r) * (2 * _r - 1) / (2 * _r)); _th = (1 - _r) / (2 * _r)
    _ck = _r + _ka * _rk + _th * _rk * (_r + (1 - _r) * _rk)
    _bk = (_ka + _th * _rk * (1 - _r)) * _z["omega"][:, :-1] + _th * _z["omegat"][:, :-1]
    _act = _z["n1"][:, 1:] / _z["n1"][:, :-1]
    check(f"{_nm}: Heun bound violations", 0, int((_act > (_ck + _bk / _z["n1"][:, :-1]) * (1 + 1e-6) + 1e-9).sum()), 0)
    check(f"{_nm}: every on-atom certified at steps 0..12 (sigma >= 0.30)", 1.0, float((_ck[_on][:, :13] < 1).all()), 0)
_s0 = _st[18]; _on0 = _s0["d1"] / _s0["d2"] < 1 / 3
_r0 = _s0["sigma"][1:] / _s0["sigma"][:-1]
_rk0 = np.maximum(_s0["err"][:, :-1] / _s0["n1"][:, :-1], _s0["errt"][:, :-1] / _s0["nt1"][:, :-1])
_ck0 = _r0 + np.abs((1 - _r0) * (2 * _r0 - 1) / (2 * _r0)) * _rk0 + (1 - _r0) / (2 * _r0) * _rk0 * (_r0 + (1 - _r0) * _rk0)
check("sub500 s0: every on-atom certified at steps 0..12", 1.0, float((_ck0[_on0][:, :13] < 1).all()), 0)
for _s in (r"\label{tab:edm-models}", r"$1.75$", r"$[0.977,0.988]$", r"gives $0.983$ with either" + "\n" + r"anchor, against $0.990$ for that distance at $\sigma=0.585$", r"$[0.055,0.115]$"):
    in_tex(_s)

print("\nsanity: the image-scale numbers and floats the main text quotes")
for s in (r"\label{sec:cifarddpm}", r"\label{tab:cifar-kernel}", r"\label{tab:exp1}",
          r"\label{tab:p7kernel}", r"$179.1$", r"$0.431$", r"$48/48$",
          r"$0.481$ $(0.039)$", r"values are $0.037$, $0.049$ and $0.058$", r"$-0.156$"):
    in_tex(s)

print("\nB re-review 2026-12-05: paired SSCD readouts and the s=2, 0.5 =L differences")
_fp = json.loads(pathlib.Path("results/paperB_rr_20261205/FEATURE_COPIES_PAIRED.json").read_text())["models"]
_fl = {f"{e['s']:g}": e for e in _fp["public"]["f_land"]}
for _s, _d, _lo, _hi in (("5", 0.042, 0.004, 0.078), ("2", 0.042, -0.002, 0.084), ("1", 0.100, 0.052, 0.148)):
    check(f"SSCD public f-land diff s={_s}", _d, round(_fl[_s]["diff"], 3), 1e-9)
    check(f"SSCD public f-land CI lo s={_s}", _lo, round(_fl[_s]["ci"][0], 3), 1e-9)
    check(f"SSCD public f-land CI hi s={_s}", _hi, round(_fl[_s]["ci"][1], 3), 1e-9)
check("SSCD public f-land s=1 seen", 0.808, _fl["1"]["seen"], 1e-9)
check("SSCD public f-land s=1 unseen", 0.708, _fl["1"]["unseen"], 1e-9)
check("SSCD public |diff| <= 0.02 from s=0.5", 1.0, float(max(abs(_fl[k]["diff"]) for k in ("0.5", "0.2", "0.1", "0.05", "0.02")) <= 0.02 + 1e-9), 0)
_h = _fp["public"]["half_f_land"]
check("SSCD public half f-land ratio", 1.10, round(_h["ratio"], 2), 1e-9)
check("SSCD public ratio CI lo", 1.05, round(_h["ratio_ci"][0], 2), 1e-9)
check("SSCD public ratio CI hi", 1.15, round(_h["ratio_ci"][1], 2), 1e-9)
check("SSCD public learned copy diff", 0.022, round(_fp["public"]["learned_copy"]["diff"], 3), 1e-9)
check("SSCD public learned copy CI lo", -0.002, round(_fp["public"]["learned_copy"]["ci"][0], 3), 1e-9)
check("SSCD public learned copy CI hi", 0.046, round(_fp["public"]["learned_copy"]["ci"][1], 3), 1e-9)
_f2 = {f"{e['s']:g}": e for e in _fp["sub2000"]["f_land"]}
check("SSCD sub2000 f-land diff s>=1 min", 0.91, round(min(_f2[k]["diff"] for k in ("5", "2", "1")), 2), 1e-9)
check("SSCD sub2000 f-land diff s>=1 max", 0.94, round(max(_f2[k]["diff"] for k in ("5", "2", "1")), 2), 1e-9)
check("SSCD sub2000 f-land diff s=1 (abstract +0.93)", 0.93, round(_f2["1"]["diff"], 2), 1e-9)
check("SSCD sub2000 half ratio >= 17", 1.0, float(_fp["sub2000"]["half_f_land"]["ratio_ci"][0] >= 16.5), 0)
_su = json.loads(pathlib.Path("results/paperB_20261203/SEEN_UNSEEN_STATS.json").read_text())["models"]
_e5 = json.loads(pathlib.Path("results/paperB_e5_20261204/E5_STATS.json").read_text())
_r3 = lambda v: round(v + 1e-12, 3)
for _m, _s, _d, _lo, _hi in (("sub500s0", 2.0, 0.338, 0.294, 0.382), ("sub500s0", 0.5, 0.050, 0.032, 0.072),
                             ("sub500s1", 2.0, 0.346, 0.302, 0.390), ("sub500s1", 0.5, 0.058, 0.038, 0.080),
                             ("sub2000", 2.0, 0.250, 0.190, 0.310), ("sub2000", 0.5, 0.058, 0.030, 0.088)):
    _e = [x for x in _su[_m]["eqL"] if x["s"] == _s][0]
    check(f"=L diff {_m} s={_s:g}", _d, _r3(_e["diff"]), 1e-9)
    check(f"=L CI {_m} s={_s:g} lo", _lo, _r3(_e["ci"][0]), 1e-9)
    check(f"=L CI {_m} s={_s:g} hi", _hi, _r3(_e["ci"][1]), 1e-9)
for _m, _s, _d, _lo, _hi in (("sub2000_s1", "2", 0.236, 0.178, 0.292), ("sub2000_s1", "0.5", 0.032, 0.004, 0.060),
                             ("sub50000_s0", "2", 0.024, -0.034, 0.086), ("sub50000_s0", "0.5", -0.008, -0.030, 0.014)):
    _e = _e5[_m]["eqL"][_s]
    check(f"E5 =L diff {_m} s={_s}", _d, _r3(_e[2]), 1e-9)
    check(f"E5 =L CI {_m} s={_s} lo", _lo, _r3(_e[3][0]), 1e-9)
    check(f"E5 =L CI {_m} s={_s} hi", _hi, _r3(_e[3][1]), 1e-9)
for _s in (r"$+0.10$ at $\sigma=1$, against $+0.93$ for the $2000$-image model", r"$0.708$ against unseen images ($+0.100$,", r"$+0.100$ $[0.052,0.148]$) and equal within $0.02$",
           r"(ratio $1.10$, $[1.05,1.15]$)", r"$+0.34$ and $+0.05$ on the first $500$-image model",
           r"$+0.25$ and $+0.06$ on the $2000$-image model", r"$\sigma\approx0.14$ to $0.23$"):
    in_tex(_s)

print("\nRevision 2026-12-06: Table 14 faces, Table 9 regenerated, SSCD threshold, paired intervals (B)")
_fc = {(r["name"], r.get("w_over_wc", r["w"])): r for r in json.loads(
    pathlib.Path("results/theory_spectral_20261206/faces.json").read_text())["rows"]}
check("faces simplex 2w_c other blends", 0.954, round(_fc[("simplex8", 2.0)]["blend_fraction"], 3), 1e-9)
check("faces simplex 5w_c other blends", 0.979, round(_fc[("simplex8", 5.0)]["blend_fraction"], 3), 1e-9)
check("faces simplex 1.1w_c other blends", 0.002, round(_fc[("simplex8", 1.1)]["blend_fraction"], 3), 1e-9)
check("faces triangle 2w_c edge midpoints", 0.42, round(_fc[("tri2", 2.0)]["blend_fraction"], 2), 1e-9)
check("faces triangle 5w_c edge midpoints", 0.29, round(_fc[("tri2", 5.0)]["blend_fraction"], 2), 1e-9)
_t9 = json.loads(pathlib.Path("results/paperA_table9_20261206/summary.json").read_text())
check("Table 9 regenerated: all 30 fractions equal the archive", 1.0, float(_t9["all_fractions_equal_archived"]), 0)
_sd = json.loads(pathlib.Path("results/paperA_sscd_threshold_20261206/summary.json").read_text())
check("SSCD 95% held-out quantile", 0.503, round(_sd["calibrated"]["0.95"]["threshold"], 3), 1e-9)
check("SSCD 99% held-out quantile", 0.608, round(_sd["calibrated"]["0.99"]["threshold"], 3), 1e-9)
check("SSCD 99.9% held-out quantile", 0.874, round(_sd["calibrated"]["0.999"]["threshold"], 3), 1e-9)
check("SSCD off copy at q99, h=4", 0.560, round(_sd["calibrated"]["0.99"]["4"]["off"]["copy"], 3), 1e-9)
check("SSCD off copy at q99, h=6", 0.571, round(_sd["calibrated"]["0.99"]["6"]["off"]["copy"], 3), 1e-9)
check("SSCD blend at q99, h=4", 0.082, round(_sd["calibrated"]["0.99"]["4"]["off"]["blend"], 3), 1e-9)
check("SSCD blend at q99, h=6", 0.077, round(_sd["calibrated"]["0.99"]["6"]["off"]["blend"], 3), 1e-9)
_pa = json.loads(pathlib.Path("results/paperB_rr_20261206/PAIRED_ALL.json").read_text())["models"]
def _excl(m):
    r = _pa[m]
    es = list(r["eqL"]) + [e for L in r["landing"].values() for e in L]
    return sum(1 for e in es if e["ci"][0] > 0 or e["ci"][1] < 0), len(es)
check("B public: level-wise intervals excluding 0", 3, _excl("public")[0], 0)
check("B public: level-wise intervals", 40, _excl("public")[1], 0)
check("B subset recipe: level-wise intervals excluding 0", 1, _excl("sub50000")[0], 0)
_e = [e for e in _pa["public"]["landing"]["1/3"] if e["s"] == 1.0][0]
check("B public landing 1/3 s=1 diff", 0.040, round(_e["diff"], 3), 1e-9)
check("B subset recipe half log ratio CI lo", -0.09, round(_pa["sub50000"]["half"]["1/3|nominal"]["ci"][0], 2), 1e-9)

# R7 confirmatory run (margins fixed in PREREG.json before the run)
_cf = json.loads(pathlib.Path("results/paperB_rr_20261207/CONFIRM.json").read_text())
_cr = {(r["kind"], r["cell"]): r for r in _cf["rows"]}
check("B R7 confirm: informative cells", 35, sum(r["informative"] for r in _cf["rows"]), 0)
check("B R7 confirm: cells", 48, len(_cf["rows"]), 0)
check("B R7 confirm: informative cells inside margin", 35, sum(bool(r["pass"]) for r in _cf["rows"]), 0)
check("B R7 confirm: intervals excluding 0", 11, sum(1 for r in _cf["rows"] if r["ci"][0] > 0 or r["ci"][1] < 0), 0)
check("B R7 confirm: excluding 0 all positive landing/half", 1.0, float(all(
    r["ci"][0] > 0 and r["kind"] != "eqL" for r in _cf["rows"] if r["ci"][0] > 0 or r["ci"][1] < 0)), 0)
check("B R7 confirm: max |CI| =L (abstract 0.06)", 1.0, float(max(
    max(abs(r["ci"][0]), abs(r["ci"][1])) for r in _cf["rows"] if r["kind"] == "eqL") <= 0.06), 0)
check("B R7 confirm: max landing diff (abstract 0.06)", 0.056, round(max(
    r["diff"] for r in _cf["rows"] if r["kind"] == "landing"), 3), 1e-9)
check("B R7 confirm: uninformative |CI| <= 0.004", 1.0, float(max(
    max(abs(r["ci"][0]), abs(r["ci"][1])) for r in _cf["rows"] if not r["informative"]) <= 0.004 + 1e-12), 0)
_x = _cr[("landing", "0.5|s=1")]
check("B R7 confirm: landing 0.5 s=1 diff", 0.056, round(_x["diff"], 3), 1e-9)
check("B R7 confirm: landing 0.5 s=1 CI lo", 0.033, round(_x["ci"][0], 3), 1e-9)
check("B R7 confirm: landing 0.5 s=1 CI hi", 0.080, round(_x["ci"][1], 3), 1e-9)
check("B R7 confirm: landing 0.5 s=1 margin", 0.47, round(_x["margin"], 2), 1e-9)
_x = _cr[("half", "1/3|nominal")]
check("B R7 confirm: half 1/3 log ratio", 0.044, round(_x["diff"], 3), 1e-9)
check("B R7 confirm: half 1/3 CI lo", 0.016, round(_x["ci"][0], 3), 1e-9)
check("B R7 confirm: half 1/3 CI hi", 0.070, round(_x["ci"][1], 3), 1e-9)
check("B R7 confirm: half 1/3 seen", 0.59, round(_x["seen"], 2), 1e-9)
check("B R7 confirm: half 1/3 unseen", 0.56, round(_x["unseen"], 2), 1e-9)
check("B R7 confirm: half ratio 4-8%", 1.0, float(all(
    0.04 <= math.exp(r["diff"]) - 1 <= 0.085 for r in _cf["rows"] if r["kind"] == "half" and r["ci"][0] > 0)), 0)
check("B R7 confirm: excluded landing diffs in [0.01, 0.06]", 1.0, float(all(
    0.01 <= r["diff"] <= 0.06 for r in _cf["rows"] if r["kind"] == "landing" and r["ci"][0] > 0)), 0)
_x = _cr[("eqL", "s=1")]
check("B R7 confirm: =L s=1 |CI| <= 0.02 (sec 3 text)", 1.0, float(max(abs(_x["ci"][0]), abs(_x["ci"][1])) <= 0.0215), 0)
for _k, _v in {("eqL", "s=5"): (0.012, -0.019, 0.042, 0.133), ("eqL", "s=2"): (0.024, -0.007, 0.053, 0.122),
               ("eqL", "s=1"): (0.002, -0.017, 0.021, 0.047), ("eqL", "s=0.5"): (-0.002, -0.014, 0.010, 0.023),
               ("eqL", "s=0.2"): (-0.002, -0.009, 0.005, 0.010),
               ("landing", "1/3|s=5"): (0.000, 0.000, 0.000, 0.428), ("landing", "1/3|s=2"): (0.001, -0.001, 0.003, 0.485),
               ("landing", "1/3|s=1"): (0.024, 0.007, 0.041, 0.499), ("landing", "1/3|s=0.5"): (0.034, 0.010, 0.058, 0.487),
               ("landing", "1/3|s=0.2"): (0.017, 0.004, 0.030, 0.217)}.items():
    _r = _cr[_k]
    check(f"B R7 tab {_k[0]} {_k[1]} diff", _v[0], _r["diff"], 6e-4)
    check(f"B R7 tab {_k[0]} {_k[1]} CI lo", _v[1], _r["ci"][0], 6e-4)
    check(f"B R7 tab {_k[0]} {_k[1]} CI hi", _v[2], _r["ci"][1], 6e-4)
    check(f"B R7 tab {_k[0]} {_k[1]} margin", _v[3], _r["margin"], 6e-4)

_ct = json.loads(pathlib.Path(
    "results/paperA_proofs_20261203/wc_case/critical_tie_embedded_check_backward.json").read_text())["intervals"]
_cw = {(r["full"], r["wfac"], r["cperp"], r["tau_s"], r["tau_f"]): r for r in _ct}
check("tie w_c tau_f=3 width", 4.4e-3, round(_cw[(True, 1.0, 0.0, 1.0, 3)]["width"], 4), 1e-9)
check("tie w_c tau_f=8 width (x1e7)", 1.8, round(_cw[(True, 1.0, 0.0, 1.0, 8)]["width"] * 1e7, 1), 1e-9)
check("tie w_c full vs isolated max rel gap < 0.4%", 1.0, float(max(
    abs(_cw[(True, 1.0, 0.0, 1.0, t)]["width"] / _cw[(False, 1.0, 0.0, 1.0, t)]["width"] - 1) for t in range(3, 9)) < 4e-3), 0)
check("tie 0.8w_c tau_f=3 width (x1e9)", 4.6, round(_cw[(True, 0.8, 0.0, 1.0, 3)]["width"] * 1e9, 1), 1e-9)
check("tie 0.8w_c below rounding from tau_f=4", 1.0, float(all(
    abs(_cw[(True, 0.8, c, 1.0, t)]["width"]) < 1e-13 for c in (0.0, 0.4) for t in range(4, 9))), 0)
check("tie 1.5w_c width", 0.169, round(_cw[(True, 1.5, 0.0, 1.0, 8)]["width"], 3), 1e-9)
check("tie 1.5w_c width c_perp=0.4", 0.159, round(_cw[(True, 1.5, 0.4, 1.0, 8)]["width"], 3), 1e-9)
check("tie forward ok for tau_f<=6, w<=w_c", 1.0, float(all(
    r["forward_ok"] for r in _ct if r["wfac"] <= 1.0 and r["tau_f"] <= 6 and r["tau_s"] == 1.0 and r["width"] > 1e-9)), 0)

print("\nRevision 2026-12-09 (A panel 2026-12-08): per-seed counts, negative prompts, finite cutoff")
# The source chosen by PAPER_A_TEX, so the conference run parses the conference version's tables.
_texA = pathlib.Path(os.environ.get("PAPER_A_TEX", "paper_theory/main.tex")).read_text(encoding="utf-8")
_R9 = pathlib.Path("results/paperA_rev_20261209")


def _table_rows(label, src=_texA):
    """Body rows (cells split on &) of the table whose \\label is `label`."""
    src = _src(rf"\label{{{label}}}", src)
    i = src.index(rf"\label{{{label}}}")
    body = src[src.index(r"\midrule", i) + len(r"\midrule"):src.index(r"\bottomrule", i)]
    return [[c.strip() for c in ln.strip().rstrip("\\").split("&")] for ln in body.splitlines()
            if "&" in ln]


def _sig3(x):
    """Three significant digits, rounded half up, as printed in tab:negprompt."""
    from decimal import Decimal, ROUND_HALF_UP
    d = Decimal(repr(x))
    q = Decimal(1).scaleb(d.adjusted() - 2)
    return float(d.quantize(q, rounding=ROUND_HALF_UP))


# Per-seed counts of Table tab:learned-perseed against table2_per_seed.json, and the means of
# tab:learned-main recomputed from them.
_psj = json.loads((_R9 / "table2_per_seed.json").read_text(encoding="utf-8"))
_ps = _psj["rows"]
_psd = {(r["target"], r["w"], r["column"]): r for r in _ps}
_ps_cols = ("velocity", "velocity, oracle", "data", "data, oracle")
_tgt = {r"two atoms, $B=1$: midpoint": "two atoms, B=1: midpoint", r"two atoms, $B=2$: midpoint": "two atoms, B=2: midpoint",
        r"two atoms, $B=3$: midpoint": "two atoms, B=3: midpoint", r"triangle, $\kappa=2$: centre": "triangle, B=2: centre",
        "triangle: edge midpoints": "triangle: edge midpoints"}


def _wkey(c):
    """The strength of a printed row as table2_per_seed.json names it: "$0$" is "0w_c"."""
    c = c.strip("$")
    return "0w_c" if c == "0" else c


_n_ps, _t = 0, None
for _cells in _table_rows("tab:learned-perseed"):
    _t = _tgt.get(_cells[0], _t)
    _w = _wkey(_cells[1])
    # The exact column: the exact field's count of the same sources, equal for every column of a row.
    _ex = {_psd[(_t, _w, _col)].get("exact") for _col in _ps_cols if (_t, _w, _col) in _psd}
    _good = (_cells[2] == "--" and _ex == {None}) or (len(_ex) == 1 and _cells[2].strip("$") == str(next(iter(_ex))))
    ok, fail = ok + _good, fail + (not _good)
    if not _good:
        print(f"  BAD per-seed exact {_t} {_w}: paper={_cells[2]} file={_ex}")
    for _col, _c in zip(_ps_cols, _cells[3:]):
        if _c == "--":
            continue
        _r = _psd.get((_t, _w, _col))
        _paper = [int(x) for x in _c.strip("$").split(",")]
        _good = _r is not None and _paper == _r["counts"]
        ok, fail, _n_ps = ok + _good, fail + (not _good), _n_ps + 1
        if not _good:
            print(f"  BAD per-seed {_t} {_w} {_col}: paper={_paper} file={_r and _r['counts']}")
print(f"  per-seed cells checked: {_n_ps}")
# Every row of the JSON is printed in Table tab:learned-perseed (the 2026-12-10 revision added the
# B = 2, B = 3 and triangle 5, 10 w_c rows).
_printed = set()
_t = None
for _cells in _table_rows("tab:learned-perseed"):
    _t = _tgt.get(_cells[0], _t)
    _printed.add((_t, _wkey(_cells[1])))
check("per-seed: every JSON row is printed", 1.0, float({(r["target"], r["w"]) for r in _ps} <= _printed), 0)
check("per-seed: every target has rows at w = 0 and 0.9w_c", 1.0,
      float({(t, w) for t in _tgt.values() for w in ("0w_c", "0.9w_c")} <= _printed), 0)
check("per-seed: the exact field ends no source at the target in these rows", 0,
      max(r.get("exact", 0) for r in _ps if r["w"] in ("0w_c", "0.9w_c")), 0)
check("per-seed: B=1 2w_c data mean", 0.083, round(_psd[("two atoms, B=1: midpoint", "2w_c", "data")]["mean"], 3), 1e-9)
check("per-seed: B=1 2w_c data sd", 0.166, round(_psd[("two atoms, B=1: midpoint", "2w_c", "data")]["pop_sd"], 3), 1e-9)
check("per-seed: B=1 2w_c velocity-oracle sd", 0.152,
      round(_psd[("two atoms, B=1: midpoint", "2w_c", "velocity, oracle")]["pop_sd"], 3), 1e-9)
# The worst case 1/(2 sqrt 2048) = 0.01105 exceeds 0.011, so the captions bound only the fractions
# shown: every per-seed count and every seed mean of Table tab:learned-main.
_fr = [c / 2048 for r in _ps for c in r["counts"]] + [r["mean"] for r in _ps]
check("per-seed: binomial s.e. of every fraction shown <= 0.011", 1.0,
      float(max(math.sqrt(p * (1 - p) / 2048) for p in _fr) <= 0.011), 0)
check("per-seed: binomial s.e. of 4096 sources <= 0.008", 1.0, float(math.sqrt(0.25 / 4096) <= 0.008), 0)
# The caption's standard error of a five-seed mean: half the population s.d. is the sample s.d. over sqrt(5).
check("per-seed: s.e. of every five-seed mean = population s.d. / 2", 0.0, max(
    abs(np.std(np.array(r["counts"]) / 2048, ddof=1) / math.sqrt(5) - r["pop_sd"] / 2) for r in _ps), 1e-12)

# What "follow" means (R8): differences between a seed and the exact field's count of the same
# sources, as quoted in Section 7 (both branches) and in the caption of tab:learned-perseed.
_tol, _grid = _psj["tolerances"], _psj["grid"]
check("per-seed: sources check, arrays", 610, _psj["meta"]["source_check"]["arrays_checked"], 0)
check("per-seed: sources check, order violations <= 1", 1.0,
      float(_psj["meta"]["source_check"]["order_violations"] <= 1), 0)
check("follow: Table 19 rows B in {1,2} and triangle 2w_c, data oracle, max |seed - exact|", 24,
      _tol["data_oracle_table2_max"], 0)
check("follow: B in {1,2}, full grid, max", 59, _tol["data_oracle_B12_max"], 0)
check("follow: triangle without seed 0 at 5w_c, max", 35, _tol["data_oracle_triangle_max_without_seed0_5wc"], 0)
check("follow: B=3 seeds 1-4, max", 72, _tol["data_oracle_B3_max_without_seed0"], 0)
check("follow: B=3 seed 0 empty up to r", 5.0, _tol["data_oracle_B3_seed0_zero_up_to_r"], 0)
# The printed fractions are the 3-decimal ceilings of these counts over 2048.
for _n, _f in ((24, 0.012), (59, 0.029), (35, 0.018), (72, 0.036)):
    check(f"follow: {_n}/2048 has ceiling {_f}", _f, math.ceil(_n / 2048 * 1000) / 1000, 0)
_g = lambda col, tgt, r: next(g for g in _grid if g["column"] == col and g["target"] == tgt and g["r"] == r)  # noqa: E731
check("follow: triangle seed 0 at 5w_c is 112 above", 112, _g("data, oracle", "triangle, B=2: centre", 5.0)["diff"][0], 0)
check("follow: triangle has one cell beyond 35", 1, sum(abs(d) > 35 for g in _grid if g["column"] == "data, oracle"
                                                     and g["target"] == "triangle, B=2: centre" for d in g["diff"]), 0)
# B = 3: seeds 1 and 4 are empty only just above w_c (r <= 1.5), where the exact count is at most 72;
# seeds 2 and 3 are never empty where the exact count is positive; seed 0 is empty up to 5 w_c.
_b3 = [g for g in _grid if g["column"] == "data, oracle" and g["target"] == "two atoms, B=3"]
_empty = {i: sorted(g["r"] for g in _b3 if g["exact"] > 0 and g["counts"][i] == 0) for i in range(5)}
check("follow: B=3 seed 1 empty only just above w_c", 1.0, float(bool(_empty[1]) and max(_empty[1]) <= 1.5), 0)
check("follow: B=3 seed 4 empty only just above w_c", 1.0, float(bool(_empty[4]) and max(_empty[4]) <= 1.5), 0)
check("follow: B=3 seeds 2 and 3 never empty", 1.0, float(not _empty[2] and not _empty[3]), 0)
check("follow: B=3 exact count where seeds 1, 4 are empty <= 72", 1.0,
      float(max(g["exact"] for g in _b3 if g["r"] in set(_empty[1]) | set(_empty[4])) <= 72), 0)
# The velocity network with the same input comes this close only in some seeds and strengths.
_vd = [abs(d) for g in _grid if g["column"] == "velocity, oracle" for d in g["diff"]]
check("follow: velocity oracle sometimes within 24", 1.0, float(any(d <= 24 for d in _vd)), 0)
check("follow: velocity oracle sometimes beyond 59", 1.0, float(any(d > 59 for d in _vd)), 0)
check("follow: exact B=1 2w_c same sources", 834, _psd[("two atoms, B=1: midpoint", "2w_c", "data, oracle")]["exact"], 0)
check("follow: exact B=1 5w_c same sources", 1798, _psd[("two atoms, B=1: midpoint", "5w_c", "data, oracle")]["exact"], 0)
check("follow: exact triangle 2w_c same sources", 283, _psd[("triangle, B=2: centre", "2w_c", "data, oracle")]["exact"], 0)
check("follow: triangle overshoot 112/2048 printed as 0.055", 0.055, round(112 / 2048, 3), 0)
for _s in (r"data predictors end within $0.029$ of the exact",
           (r"at the triangle's centre except one seed at $5w_c$ ($0.055$" if CONF
            else r"at the centre of the triangle except one seed at $5w_c$ ($0.055$"),
           (r"over). At $B=3$ one seed leaves the midpoint empty up to $5w_c$ (Table~\ref{tab:learned-perseed})" if "main_conf" in os.environ.get("PAPER_A_TEX", "")
            else r"at $B=3$ seed~$0$ leaves the midpoint empty up to $5w_c$ and seeds~$1$ and~$4$ just above $w_c$"),
           (r"leaves it empty up to $5w_c$" if "main_conf" in os.environ.get("PAPER_A_TEX", "")
            else r"leaves the midpoint empty up to $5w_c$"),
           *((r"At $B=3$ one seed of five ends $0.21$ to" + "\n" + r"$0.24$ of its sources at the midpoint",
              r"but from $w=0$ to $5w_c$ alike (exact: $0$ to $0.22$)") if CONF else
             (r"At $B=3$ one seed of five ends $0.21$, $0.23$ and $0.24$ of its sources",
              r"at the midpoint at $w=0$, $2w_c$ and $5w_c$ (exact: $0$, $0.07$, $0.22$)")),
           "The mean stays\nbetween $0.047$ and $0.057$ at every stored strength up to $10w_c$, while the exact fraction grows from $0$ to $0.396$",
           r"within $0.018$ on the triangle except in one seed at $5w_c$",
           r"$24$ sources ($0.012$) of the exact count in every seed",
           r"which reproduces every learned entry of",
           r"stays within $59$",
           r"on the triangle within $35$ ($0.018$)",
           r"($112$ above, one below at $\eps=10^{-3}$;",
           r"At $B=3$ seeds $1$ to $4$ stay within $72$ ($0.036$)",
           r"and seed~$0$ leaves it empty up to $5w_c$"):
    in_tex(_s)

# The velocity networks at B = 3, whose mass at the midpoint does not respond to the guidance (Appendix F.2).
_b3v = [_lc_occ(_LC1, "cfm_v", 3.0)[r][0] for r in sorted(_lc_occ(_LC1, "cfm_v", 3.0))]
check("B=3: velocity mean at w=0", 0.048, round(_b3v[0], 3), 1e-9)
check("B=3: velocity mean at 2w_c", 0.049, round(_lc_occ(_LC1, "cfm_v", 3.0)[2.0][0], 3), 1e-9)
check("B=3: velocity means over the 11 stored strengths within 0.047 to 0.057", 1.0,
      float(len(_b3v) == 11 and min(_b3v) >= 0.047 and max(_b3v) <= 0.057), 0)
check("B=3: exact fraction at 10w_c", 0.396, round(_ex1[(3.0, 10.0)], 3), 1e-9)

# Table tab:learned-main, two blocks side by side: two atoms on the left, the triangle on the right. Every learned cell
# is recomputed from the counts of table2_per_seed.json ("0" stands for five zero counts), every exact cell from the
# exact runs, and the strengths of tab:learned-composition (checked above against the runs) must agree with that grid.
_lcrows = {"exact": "exact", "velocity": "velocity CFM", "velocity, oracle": r"\quad rescaled input",
           "data": "data, plain input", "data, oracle": "data, rescaled input"}
_full, _cfg = {}, None
_lcs = _src(r"\newcommand{\lctable}", tex)
_lc0 = _lcs.index(r"\newcommand{\lctable}")
_lctab = _lcs[_lc0:_lcs.index(r"{\lctable}", _lc0 + len(r"\newcommand{\lctable}"))]
for _line in _lctab.splitlines():
    _cells = [c.strip() for c in _line.rstrip("\\").split("&")]
    if len(_cells) != 8:
        continue
    _cfg = {"$B=1$": "B=1", "$B=2$": "B=2", "$B=3$": "B=3", "triangle": "tri"}.get(_cells[0], _cfg)
    for _r, _c in zip(("0", "1", "1.1", "2", "5", "10"), _cells[2:]):
        _full[(_cfg, _cells[1], _r)] = _c
_bm = json.loads(pathlib.Path("results/theory_basin_map_20261121/summary.json").read_text(encoding="utf-8"))
_exm = {(f"two atoms, B={b:g}: midpoint", r): p for (b, r), p in _ex1.items()}
for _r in _bm["check_exact_2d"]:
    _exm[("triangle, B=2: centre", _r["r"])] = _r["centre_fraction"]
    _exm[("triangle: edge midpoints", _r["r"])] = _r["edge_count"] / 4096
    check(f"exact triangle at {_r['r']:g}w_c: the two exact runs agree, none unresolved", 1.0,
          float(_r["centre_fraction"] == _r["reference_midpoint_fraction"] == _ex2[_r["r"]] and _r["unresolved"] == 0), 0)
_tcfg = {"two atoms, B=1: midpoint": "B=1", "two atoms, B=2: midpoint": "B=2", "two atoms, B=3: midpoint": "B=3",
         "triangle, B=2: centre": "tri"}


def _main_row(target, w, cells):
    """Compare one printed half-row (exact and four learned cells) with the stored runs; returns the cells checked."""
    global ok, fail
    p = _exm[(target, float(w))]
    want = ["$0$" if p == 0 else f"${p:.3f}$"]
    for col in _ps_cols:
        r = _psd.get((target, f"{w}w_c", col))
        x = r and np.array(r["counts"]) / 2048
        want.append("--" if r is None else "$0$" if not x.any() else f"${x.mean():.3f}{{\\pm}}{x.std():.3f}$")
    for col, c, v in zip(("exact",) + _ps_cols, cells, want):
        grid = _full.get((_tcfg.get(target), _lcrows[col], w))
        same = grid is None or [float(x) for x in re.findall(r"[\d.]+", grid)] == (
            [float(x) for x in re.findall(r"[\d.]+", c)] if c != "$0$" else [0.0] * len(re.findall(r"[\d.]+", grid)))
        good = c == v and same
        ok, fail = ok + good, fail + (not good)
        if not good:
            print(f"  BAD tab:learned-main {target} {w}w_c {col}: paper={c} runs={v} full grid={grid}")
    return len(cells)


_n2, _seen2, _left, _right = 0, set(), None, None
for _cells in _table_rows("tab:learned-main", tex):
    _left = f"two atoms, B={_cells[0].strip('$')}: midpoint" if _cells[0] else _left
    _n2 += _main_row(_left, _cells[1].strip("$"), _cells[2:7])
    _seen2.add((_left, _cells[1].strip("$") + "w_c"))
    if _cells[7].startswith(r"\multicolumn"):
        _right = {"centre": "triangle, B=2: centre", "edge midpoints": "triangle: edge midpoints"}[
            re.search(r"\\emph\{([^}]*)\}", _cells[7]).group(1)]
        continue
    _n2 += _main_row(_right, _cells[7].strip("$"), _cells[8:13])
    _seen2.add((_right, _cells[7].strip("$") + "w_c"))
check("tab:learned-main: rows printed", 20, len(_seen2), 0)
check("tab:learned-main: every row is in tab:learned-perseed", 1.0, float(_seen2 <= _printed), 0)
check("tab:learned-main: every target has rows at w = 0 and 0.9w_c", 1.0,
      float({(t, w) for t in _tgt.values() for w in ("0w_c", "0.9w_c")} <= _seen2), 0)
check("tab:learned-main: triangle w_c", 1.160, round(((math.exp(2) + 2) ** 2 - (math.exp(2) - 1) ** 2) / (math.exp(2) - 1) ** 2, 3), 1e-9)
for _s in (r"$0$: none in any seed. S.e.: s.d.$/2$ for the mean;",
           r"$\le0.011$ for one seed's fraction (binomial). Exact: probability under $\pi_0$; on the triangle, fractions of $4096$ sources (s.e.\ at most $0.008$)",
           "The standard error of a\nmean over the seeds is half the standard deviation shown",
           r"two atoms: midpoint, $w_c=1/\sinh^2B$", r"triangle, $\kappa=2$, $w_c=(1-m^2)/m^2=1.160$"):
    in_tex(_s)
print(f"  tab:learned-main cells checked: {_n2}")

# Triangle endpoints off every atom and the centre (Section 7 and App. app:learned-composition).
_off = _bm["learned_edge_counts"]["summary"]["cfm_v"]["off_atoms_and_centre_0.1_at_eps_1e-5_mean_sd"]
for _r, _m, _sd in (("2", 0.16, 0.06), ("5", 0.70, 0.26), ("10", 0.79, 0.38)):
    check(f"triangle standard net off atoms/centre {_r}w_c mean", _m, round(_off[_r][0], 2), 1e-9)
    check(f"triangle standard net off atoms/centre {_r}w_c sd", _sd, round(_off[_r][1], 2), 1e-9)
_offx = _bm["learned_edge_counts"]["summary"]["cfm_x_s"]["off_atoms_and_centre_0.1_at_eps_1e-5_mean_sd"]["2"]
check("triangle data-predicting net off atoms/centre 2w_c mean", 0.16, round(_offx[0], 2), 1e-9)
check("triangle data-predicting net off atoms/centre 2w_c sd", 0.16, round(_offx[1], 2), 1e-9)
# 2026-12-14: the conference version gives the triangle numbers only in the appendix.
for _s in ((() if "main_conf" in os.environ.get("PAPER_A_TEX", "") else (r"they end on average $0.70$ and $0.79$ of",))
           + (r"$0.16\pm0.06$, $0.70\pm0.26$ and $0.79\pm0.38$",)):
    in_tex(_s)

# The exact label-noise field at the networks' cutoff eps = 1e-4 (App. app:kernel-protocol): a sample
# t a_i + eps Z is off-support under the 1/3 criterion only if eps |Z - a_i| >= g/4, g the least
# distance between two training images of the draw; with |a_i| <= A that needs |Z| >= g/(4 eps) - A.
# g and A of each draw are in draw_geometry.json (scripts/theory/paperA_draw_geometry.py). The draws
# themselves are gitignored (25 MB each), so they are measured again only where they are present.
_E7 = pathlib.Path("results/paperA_e7_20261203/offsupport_sscd")
_dgj = json.loads((_E7 / "draw_geometry.json").read_text(encoding="utf-8"))
_dg = _dgj["draws"]
check("draw_geometry.json covers seeds 0, 1, 2", 1.0,
      float(all(type(r["seed"]) is int for r in _dg) and sorted(r["seed"] for r in _dg) == [0, 1, 2]), 0)
_gmin = [r["g_min"] for r in _dg]
_amax = [r["a_max"] for r in _dg]
check("draw_geometry.json: overall g and A are those of the draws", 1.0,
      float(bool(_dg) and _dgj["g_min"] == min(_gmin) and _dgj["a_max"] == max(_amax)), 0)
for _r in _dg:
    _p = _E7 / f"cifar2000_seed{_r['seed']}.npz"
    if not _p.exists():
        print(f"  --  {_p.name} absent (gitignored): g and A of seed {_r['seed']} as in draw_geometry.json")
        continue
    _z = np.load(_p)
    _X, _idx = _z["X"], _z["idx"]
    check(f"seed {_r['seed']} draw: the draw that draw_geometry.json describes", 1.0, float(
        hashlib.sha256(np.ascontiguousarray(_X, dtype=np.float32).tobytes()).hexdigest() == _r["x_sha256"]
        and hashlib.sha256(np.ascontiguousarray(_idx, dtype=np.int64).tobytes()).hexdigest() == _r["idx_sha256"]), 0)
    _X = _X.astype(np.float64)
    _nx = np.einsum("ij,ij->i", _X, _X)
    _D = _nx[:, None] + _nx[None, :] - 2 * _X @ _X.T
    np.fill_diagonal(_D, np.inf)
    check(f"seed {_r['seed']} draw: least image distance g", _r["g_min"], float(np.sqrt(max(_D.min(), 0))), 1e-9)
    check(f"seed {_r['seed']} draw: largest image norm A", _r["a_max"], float(np.sqrt(_nx.max())), 1e-9)
# all(), not min()/max(), so that a NaN fails
check("exact field at eps=1e-4: least image distance >= 7.24", 1.0, float(bool(_gmin) and all(g >= 7.24 for g in _gmin)), 0)
check("exact field at eps=1e-4: max |a_i| <= 52", 1.0, float(bool(_amax) and all(a <= 52 for a in _amax)), 0)
_u = 7.24 / (4 * 1e-4) - 52 - math.sqrt(3072)
check("exact field at eps=1e-4: |Z| needed > 1.8e4", 1.0, float(7.24 / (4 * 1e-4) - 52 > 1.8e4), 0)
check("exact field at eps=1e-4: Gaussian tail exp(-u^2/2) < exp(-1e8)", 1.0, float(_u ** 2 / 2 > 1e8), 0)
for _s in (r"which has probability below $e^{-10^8}$ for", r"$|Z|>1.8\times10^4$", r"$g\ge7.24$", r"$|a_i|\le52$"):
    in_tex(_s)

# Negative prompts on an unconditional base: Table tab:negprompt and the main-text numbers.
_np = json.loads((_R9 / "negative_prompt_region.json").read_text(encoding="utf-8"))
_npd = {(r["B_pos"], r["B_neg"], r["s"]): r["s_neg_intervals"] for r in _np["rows"]}
check("negprompt: every interval passed the pointwise check", 1.0,
      float(all(r["pointwise_check"] for r in _np["rows"]) and all(
          c["sink"] == (any(a < c["s_neg"] < b for a, b in _npd.get((c["B_pos"], c["B_neg"], c["s"]), [])))
          for c in _np["checks"] if (c["B_pos"], c["B_neg"], c["s"]) in _npd)), 0)
_np_cols = ((2.0, 0.25), (2.0, 1.0), (3.0, 0.5))
_n_np, _np_seen = 0, set()
for _cells in _table_rows("tab:negprompt"):
    _s = float(_cells[0].strip("$"))
    for (_bp, _bn), _c in zip(_np_cols, _cells[1:]):
        _np_seen.add((_bp, _bn, _s))
        _iv = _npd[(_bp, _bn, _s)]
        if _c == "none":
            _good = _iv == []
        else:
            _lo, _hi = (float(x) for x in _c.strip("$").strip("()").split(","))
            _good = len(_iv) == 1 and _sig3(_iv[0][0]) == _lo and _sig3(_iv[0][1]) == _hi
        ok, fail, _n_np = ok + _good, fail + (not _good), _n_np + 1
        if not _good:
            print(f"  BAD negprompt s={_s} B={_bp},{_bn}: paper={_c} file={_iv}")
print(f"  negprompt cells checked: {_n_np}")
check("negprompt: every row of the JSON is printed", 1.0,
      float(set(_npd) <= _np_seen), 0)
check("negprompt text: (3.41, 6.06) at s=0.91 (lo)", 3.41, _sig3(_npd[(2.0, 0.25, 0.91)][0][0]), 1e-9)
check("negprompt text: (3.41, 6.06) at s=0.91 (hi)", 6.06, _sig3(_npd[(2.0, 0.25, 0.91)][0][1]), 1e-9)
check("negprompt text: recipe s_neg=4 inside the s=0.91 interval", 1.0,
      float(_npd[(2.0, 0.25, 0.91)][0][0] < 4 < _npd[(2.0, 0.25, 0.91)][0][1]), 0)
check("negprompt text: (11.3, 88.3) at s=3 (lo)", 11.3, _sig3(_npd[(2.0, 0.25, 3.0)][0][0]), 1e-9)
check("negprompt text: (11.3, 88.3) at s=3 (hi)", 88.3, _sig3(_npd[(2.0, 0.25, 3.0)][0][1]), 1e-9)
_eq = {(r["B_pos"], r["B_neg"]): r["s_runs_where_s_neg_equal_s_blends"] for r in _np["equal_scales"]}
check("negprompt: equal scales never blend at (2, 1/4)", 0, len(_eq[(2.0, 0.25)]), 0)
check("negprompt: equal scales never blend at (3, 1/2)", 0, len(_eq[(3.0, 0.5)]), 0)
check("negprompt: equal scales at (2, 1) blend on [0.97, 1.06]", 1.0,
      float(_eq[(2.0, 1.0)] == [[0.97, 1.06]]), 0)
check("negprompt text: equal-scale grid [0.05, 10] step 0.01", 1.0,
      float(all(r["grid"] == "0.05:0.01:10" for r in _np["equal_scales"])), 0)


# Closed form of Proposition prop:negprompt: I_s = (g_s(x_2), g_s(x_1)) with x_1 < x_2 the positive
# zeros of the quartic Q_s, independent of the grid computation in negative_prompt_region.py.
def _np_closed(b_pos, b_neg, s):
    rp, rm = math.exp(2 * b_pos), math.exp(2 * b_neg)
    kappa = rp**2 + rm - 2 * s * (rp - 1) * (rp - rm)
    zs = np.roots([rm * rp**2, 2 * rm * rp, kappa, 2 * rp, 1])
    xs = sorted(z.real for z in zs if abs(z.imag) < 1e-9 * max(1.0, abs(z)) and z.real > 0)
    if len(xs) < 2 or xs[1] - xs[0] < 1e-12:
        return None

    def g(x):
        return (rp * x**2 + (2 * s - 1) * (rp - 1) * x - 1) * (1 + rm * x) / (2 * (rm - 1) * x * (1 + rp * x))
    return float(g(xs[1])), float(g(xs[0]))


def _np_sstar(b_pos, b_neg):
    rp, rm = math.exp(2 * b_pos), math.exp(2 * b_neg)
    return (rp**2 + rm) / (2 * (rp - 1) * (rp - rm))


_n_cf = 0
for _cells in _table_rows("tab:negprompt"):
    _s = float(_cells[0].strip("$"))
    for (_bp, _bn), _c in zip(_np_cols, _cells[1:]):
        _iv = _np_closed(_bp, _bn, _s)
        if _c == "none":
            _good = _iv is None
        else:
            _lo, _hi = (float(x) for x in _c.strip("$").strip("()").split(","))
            _good = _iv is not None and _sig3(_iv[0]) == _lo and _sig3(_iv[1]) == _hi
        ok, fail, _n_cf = ok + _good, fail + (not _good), _n_cf + 1
        if not _good:
            print(f"  BAD negprompt closed form s={_s} B={_bp},{_bn}: paper={_c} closed form={_iv}")
print(f"  negprompt cells checked against the closed form: {_n_cf}")
for (_bp, _bn), _want in zip(_np_cols, (0.525, 0.591, 0.505)):
    check(f"negprompt text: s_* at {_bp},{_bn}", _want, round(_np_sstar(_bp, _bn), 3), 1e-9)
check("negprompt: s_* > 0.5 for every column (first row 'none')", 1.0,
      float(all(_np_sstar(_bp, _bn) > 0.5 for _bp, _bn in _np_cols)), 0)
check("negprompt: (r_+ - 2)(r_- - 2) <= 3 at (2, 1/4)", 1.0,
      float((math.exp(4) - 2) * (math.exp(0.5) - 2) <= 3), 0)


def _np_equal_run(b_pos, b_neg, lo=0.01, hi=50.0, n=50001):
    """The run of s on which s_neg = s blends (closed form), ends refined by bisection."""
    def inside(s):
        iv = _np_closed(b_pos, b_neg, s)
        return iv is not None and iv[0] < s < iv[1]
    grid = np.linspace(lo, hi, n)
    flags = [inside(s) for s in grid]
    if not any(flags):
        return None
    i0, i1 = flags.index(True), n - 1 - flags[::-1].index(True)
    assert all(flags[i0:i1 + 1]), "more than one run"

    def edge(a, b):  # inside(a) != inside(b)
        fa = inside(a)
        for _ in range(60):
            m = 0.5 * (a + b)
            a, b = (m, b) if inside(m) == fa else (a, m)
        return 0.5 * (a + b)
    return edge(grid[i0 - 1], grid[i0]), edge(grid[i1], grid[i1 + 1])


_r32 = _np_equal_run(3.0, 2.0)
check("negprompt text: equal scales at (3, 2) blend from s=1.07", 1.07, round(_r32[0], 2), 1e-9)
check("negprompt text: equal scales at (3, 2) blend up to s=5.70", 5.70, round(_r32[1], 2), 1e-9)
check("negprompt: equal scales never blend at (2, 1/4), closed form, s in (0, 50]", 1.0,
      float(_np_equal_run(2.0, 0.25) is None), 0)
check("negprompt: equal scales never blend at (3, 1/2), closed form, s in (0, 50]", 1.0,
      float(_np_equal_run(3.0, 0.5) is None), 0)
for _s in (r"Every cell agrees with $g_s$ at the zeros of $Q_s$ to the",
           r"$0.525$, $0.591$ and $0.505$", r"$s\in(1.07,5.70)$ at $3,2$"):
    in_tex(_s)

# Finite-cutoff mass near the midpoint: Table tab:finite-cutoff, the Limitations numbers and
# the heuristic of the appendix paragraph.
_fc = json.loads((_R9 / "finite_cutoff_midpoint.json").read_text(encoding="utf-8"))["rows"]
_fcd = {(round(r["h"], 3), r["eps"]): r for r in _fc}
_n_fc, _h, _fc_seen = 0, None, set()
for _cells in _table_rows("tab:finite-cutoff"):
    _h = float(_cells[0].strip("$")) if _cells[0] else _h
    _e = 10.0 ** int(_cells[2].strip("$").replace("10^{", "").replace("}", ""))
    _fc_seen.add((_h, _e))
    _r = _fcd[(_h, _e)]
    _vals = [float(_cells[k].strip("$")) for k in (3, 4, 5)]
    _want = [_r["x_star"], _r["fraction_within_0.05"], _r["estimate_2Phi(B eps)-1"]]
    _good = all(abs(a - float(f"{b:.4g}")) <= 1e-12 * max(1.0, abs(b)) for a, b in zip(_vals, _want))
    ok, fail, _n_fc = ok + _good, fail + (not _good), _n_fc + 1
    if not _good:
        print(f"  BAD finite cutoff h={_h} eps={_e}: paper={_vals} file={_want}")
print(f"  finite-cutoff rows checked: {_n_fc}")
check("finite cutoff: every row of the JSON is printed", 1.0, float(set(_fcd) <= _fc_seen), 0)
for (_hh, _ee), _txt in {(0.05, 1e-3): 0.32, (0.05, 1e-4): 0.033, (0.05, 1e-5): 0.0033,
                         (0.2, 1e-3): 0.017, (0.2, 1e-4): 0.0015, (0.2, 1e-5): 0.00013}.items():
    _v = _fcd[(_hh, _ee)]["fraction_within_0.05"]
    check(f"finite cutoff text h={_hh} eps={_ee:g} (2 s.f.)", _txt, float(f"{_v:.2g}"), 1e-9)
check("finite cutoff heuristic within 1.4% of every x*", 1.0, float(max(
    abs((r["B"] - math.log(1 / r["eps"]) + 0.5 * math.log(r["B"])) * r["eps"] / 0.95 / r["x_star"] - 1)
    for r in _fc) <= 0.014), 0)
check("finite cutoff h=0.05: x* within 5% of B eps", 1.0, float(max(
    abs(r["x_star"] / (r["B"] * r["eps"]) - 1) for r in _fc if abs(r["h"] - 0.05) < 1e-12) <= 0.05), 0)
check("finite cutoff h=0.2: fraction below 2Phi(B eps)-1", 1.0, float(all(
    r["fraction_within_0.05"] < r["estimate_2Phi(B eps)-1"] for r in _fc if abs(r["h"] - 0.2) < 1e-12)), 0)
# 2026-12-26 (review 2026-12-25, item 8): how far the law 2Phi(eps B)-1 is off at the printed cutoffs.
_law = {k: 100 * (r["estimate_2Phi(B eps)-1"] / r["fraction_within_0.05"] - 1) for k, r in _fcd.items()}
check("cutoff law, B=400: 3 to 4% too low", 1.0, float(
    {round(_law[(0.05, e)]) for e in (1e-3, 1e-4, 1e-5)} == {-3, -4}), 0)
for _e, _v in ((1e-3, 21), (1e-4, 38), (1e-5, 59)):
    check(f"cutoff law, B=25, eps={_e:g}: too high by (%)", _v, round(_law[(0.2, _e)]), 0)
in_tex("$3$--$4\\%$ too low")
in_tex("$21\\%$, $38\\%$ and")
# 2026-12-26 (item 6): w_c for two one-hot class labels, B = |y1-y2|^2/(4h^2) = 1/(2h^2).
for _hh, _v in ((1.0, 3.68), (0.5, 0.076)):
    check(f"class-label threshold at h={_hh:g}", _v, float(f"{1 / math.sinh(1 / (2 * _hh ** 2)) ** 2:.{3 if _hh == 1 else 2}g}"), 1e-9)
in_tex("$w_c$ is $3.68$ at $h=1$ and $0.076$ at $h=0.5$")

# 2026-12-14 (panel 2026-12-13, items 31-34): near-threshold table, perturbation rows,
# the sampling of the signed combinations, and the edge-midpoint mass in the Table spectral caption.
print("\npanel 2026-12-13 items 31-34")
for _B in (1.0, 2.0, 3.0):
    _row = "%d & " % _B + " & ".join("%.4f" % _tsr[(_B, d)] for d in (0.3, 0.1, 0.03, 0.01, 0.003, 0.001, 0.0003))
    in_tex(_row)
_tc = {r["name"]: r for r in json.loads(pathlib.Path("results/theory_composition_20261019/summary.json").read_text())["rows"]}
for _n, _v in (("symmetric_B2_w1", 0.891), ("weights_0.6_0.4", 0.742), ("unequal_log_odds", 0.781),
               ("nonuniform_unconditional", 0.863), ("all_three", 0.711)):
    check(f"perturbation {_n} (3 d.p.)", _v, round(_tc[_n]["basin_probability"], 3), 1e-9)
check("all_three config", 1.0, float(_tc["all_three"]["lam"] == [0.55, 0.45] and _tc["all_three"]["B"] == [2.2, -1.8]
                                      and _tc["all_three"]["B_u"] == -0.2), 0)
in_tex(r"$\lambda=(0.55,0.45)$, $(B_1,B_2)=(2.2,-1.8)$ and $B_u=-0.2$ together give $0.711$")
import numpy as _np
_G = _np.linspace(-30.0, 30.0, 24001) + 0.5 * 60.0 / 24000
_rng = _np.random.default_rng(0); _cnt = [0, 0, 0, 0, 0]
for _ in range(4000):
    _K = int(_rng.integers(2, 6)); _Bs = _np.sort(_rng.uniform(-4, 4, _K))
    _c = _rng.normal(size=_K) * _rng.uniform(0.5, 6)
    if abs(_c.sum()) < 0.2:
        _cnt[4] += 1; continue
    _c = _c / _c.sum(); _cnt[0] += 1
    _F = (_c[:, None] * _np.tanh(_G[None] + _Bs[:, None])).sum(0)
    _h = bool(((_F[:-1] > 0) & (_F[1:] < 0)).any()); _neg = bool((_c[1:-1] < 0).any())
    _cnt[1] += _h; _cnt[2] += _neg; _cnt[3] += _neg and not _h
for _lab, _v, _i in (("tested", 3841, 0), ("with F'<0 profile", 143, 1), ("subtract an intermediate", 1583, 2),
                     ("intermediate, no profile", 1440, 3), ("discarded", 159, 4)):
    check(f"signed combinations: {_lab}", _v, _cnt[_i], 0)
_sg = json.loads(pathlib.Path("results/theory_signed_combinations_20261121/summary.json").read_text())["random_test"]
check("signed combinations: JSON tested/hits", 1.0, float(_sg["tested"] == 3841 and _sg["with_attracting_profile"] == 143), 0)
in_tex(r"take a further $0.409$ and $0.294$ of the mass at $2$ and $5\,w_c$ ($32768$ sources)")

print("Per-record exposure (App. A.1, items 41-42)")
_ex = json.loads(pathlib.Path("results/paperA_exposure_20261214/summary.json").read_text(encoding="utf-8"))
for _h, _vals in (("4", (0.194, 0.930, 1.000)), ("5", (0.057, 0.497, 0.998)), ("6", (0.024, 0.148, 0.934))):
    _a = _ex["h"][_h]["at_48"]
    for _k, _v in zip(("min", "median", "max"), _vals):
        check(f"h={_h} self-weight {_k} (48 conditions)", _v, round(_a["self_weight"][_k], 3), 1e-9)
    check(f"h={_h} largest weight = self-weight at all 48", 48, _a["self_is_max"], 0)
    check(f"h={_h} mean n_eff reproduces Table", {"4": 2.6, "5": 16.4, "6": 74.9}[_h], _a["n_eff"]["mean"], 2e-2)
for _h, _md, _mx in (("4", 1, 4), ("6", 5, 29)):
    _q = _ex["h"][_h]["at_48"]["queries_for_half_self"]
    check(f"h={_h} queries for 1/2: median", _md, _q["median"], 0)
    check(f"h={_h} queries for 1/2: max", _mx, _q["max"], 0)
check("all-label median self-weight h=4", 0.933, round(_ex["h"]["4"]["all_N"]["self_weight"]["median"], 3), 1e-9)
check("all-label median self-weight h=6", 0.151, round(_ex["h"]["6"]["all_N"]["self_weight"]["median"], 3), 1e-9)
check("hull vertices certified", 2000, _ex["hull_vertices"]["certified"], 0)
check("smallest vertex margin (x1e5)", 2.2, round(_ex["hull_vertices"]["smallest_certified_margin"] * 1e5, 1), 1e-9)
for _s in (r"$1.000$ at $h=4$, $0.057$, $0.497$ and $0.998$ at $h=5$, and $0.024$, $0.148$ and $0.934$",
           r"needs $1$ query at $h=4$ and $5$ at $h=6$, and the", r"worst $4$ and $29$",
           r"median probability $0.93$ at $h=4$ and $0.15$ at $h=6$", "median\nself-weight is $0.933$ at $h=4$ and $0.151$ at $h=6$",
           r"$2.2\times10^{-5}$ in double precision", r"as all $2000$ labels of our CIFAR-10 draw are"):
    in_tex(_s)

# --- Panel 2026-12-13, item 44: Carlini et al. (2023, Section 5.1) criterion (scripts/experiments/paperA_carlini_criterion.py) ---
print("Carlini et al. Section 5.1 criterion (App. F.1, item 44)")
_cc = json.loads(pathlib.Path("results/paperA_carlini_20261214/summary.json").read_text(encoding="utf-8"))
check("delta at 1% of test images", 1.273, round(_cc["delta"]["0.01"], 3), 1e-9)
check("delta at 0.1% of test images", 0.899, round(_cc["delta"]["0.001"], 3), 1e-9)
for _h, _all1, _off1, _all01, _off01, _lo, _hi in (("4", 0.973, 0.841, 0.930, 0.584, 274, 325), ("6", 0.963, 0.862, 0.883, 0.566, 422, 460)):
    _r = _cc["samples"][_h]
    check(f"h={_h} n samples", 2304, _r["n"], 0)
    check(f"h={_h} extracted of all at 1%", _all1, round(_r["delta_0.01"]["extracted_of_all"]["share"], 3), 1e-9)
    check(f"h={_h} extracted among failures at 1%", _off1, round(_r["delta_0.01"]["extracted_among_off"]["share"], 3), 1e-9)
    check(f"h={_h} extracted of all at 0.1%", _all01, round(_r["delta_0.001"]["extracted_of_all"]["share"], 3), 1e-9)
    check(f"h={_h} extracted among failures at 0.1%", _off01, round(_r["delta_0.001"]["extracted_among_off"]["share"], 3), 1e-9)
    for _q in ("0.01", "0.001"):
        check(f"h={_h} every passing sample extracted at {_q}", 1.0, _r[f"delta_{_q}"]["extracted_among_on"]["share"], 0)
    check(f"h={_h} passing samples below 100/147", 1.0, float(_r["max_l_on"] <= 100 / 147), 0)
    _u = [_r["per_seed"][f"seed{_s}"]["unique_images_0.01"] for _s in (0, 1, 2)]
    check(f"h={_h} distinct images min", _lo, min(_u), 0)
    check(f"h={_h} distinct images max", _hi, max(_u), 0)
def _wil(k, n, z=1.959964):
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; e = z * (p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5 / d
    return round(c - e, 3), round(c + e, 3)
for _h, _iv in (("4", (0.966, 0.979)), ("6", (0.954, 0.970))):
    for _b, _x in zip(("lower", "upper"), _wil(_cc["samples"][_h]["delta_0.01"]["extracted_of_all"]["k"], 2304)):
        check(f"h={_h} Wilson {_b} at 1%", _iv[_b == "upper"], _x, 1e-9)
for _s in (r"$\delta=1.273$ flags $1\%$ of them and $\delta=0.899$ flags", r"criterion value of at most $\tfrac13\cdot\tfrac{100}{49}<0.69$",
           r"At $\delta=1.273$, $0.973$ ($95\%$ Wilson interval" + "\n" + r"$[0.966,0.979]$; $h=4$) and $0.963$ ($[0.954,0.970]$; $h=6$) of all $2304$ samples are extractions,",
           r"including $0.841$ and $0.862$ of the ratio-test failures. At $\delta=0.899$ the shares are $0.930$",
           r"and $0.883$ of all samples and $0.584$ and $0.566$ of the failures.",
           r"reproduce $274$ to $325$ distinct training images at $h=4$ and $422$ to $460$ at",
           r"report $1280$ extracted images, $2.5\%$ of CIFAR-10, among", r"\label{tab:criteria}",
           r"not the canary exposure of" + "\n" + r"\citet{carlini2019secret}"):
    in_tex(_s)
# --- Panel 2026-12-22, letter items 3, 5-9 and 11: what the submission prints in Appendices C.7 and F ---
print("Panel 2026-12-22: ratio-test sources, radii and cutoffs, controls, certified sinks, protocols")


def _down(x, n):
    """x > 0 rounded down to n decimals."""
    return math.floor(x * 10 ** n) / 10 ** n


# tab:cifar-sources: failures of each network's 768 samples by step, cutoff and field.
_rows = _table_rows("tab:cifar-sources")
check("cifar-sources: rows", 5, len(_rows), 0)
for _r in _rows:
    for _e in re.findall(r"10\^\{(-\d)\}", _r[2]):
        _arm = {"$0.02$": "learned", "$0.04$": "learned_2dtau", "$0.005$": "exact"}[_r[1]]
        for _h, _kc, _fc in ((4.0, _r[3], _r[4]), (6.0, _r[5], _r[6])):
            _sel = [d for d in _s10runs if d["h"] == _h]
            _k = [round((1 - next(c for c in d["cutoffs"] if abs(c["eps"] * 10 ** -int(_e) - 1) < 1e-9)[_arm]["on_atom_run"])
                        * d["n_conditions"] * d["M"]) for d in _sel]
            check(f"cifar-sources: {_r[0]} step {_r[1]} eps 1e{_e} h={_h:g} counts", 1.0,
                  float([int(x) for x in _kc.split(",")] == _k and all(d["n_conditions"] * d["M"] == 768 for d in _sel)), 0)
            _p = [float(x) for x in re.findall(r"\d(?:\.\d+)?", _fc)]
            check(f"cifar-sources: {_r[0]} step {_r[1]} eps 1e{_e} h={_h:g} mean", _p[0], round(np.mean(_k) / 768, 3), 1e-9)
            if len(_p) > 1:
                check(f"cifar-sources: {_r[0]} step {_r[1]} eps 1e{_e} h={_h:g} sd", _p[1], round(np.std(_k) / 768, 3), 1e-9)
check("cifar-sources: sources", 20261022, _s10runs[0]["source_seed"], 0)
_ex48 = json.loads(pathlib.Path("results/paperA_exposure_20261214/summary.json").read_text(encoding="utf-8"))["conditions_48"]
check("48 conditions: round(1999 j/47)", 1.0, float(_ex48 == [round(1999 * j / 47) for j in range(48)]), 0)
_yc = yaml.safe_load(pathlib.Path("configs/exp3_cifar_ddpm_heff.yaml").read_text(encoding="utf-8"))
check("CIFAR-10 networks: configuration", 1.0, float(
    [_yc["model"][k] for k in ("base", "ch_mult", "num_res_blocks", "attn_resolutions")] == [128, [1, 2, 2, 2], 2, [16]]
    and [_yc["train"][k] for k in ("max_iters", "batch_size", "lr")] == [60000, 128, 2e-4] and _yc["data"]["N"] == 2000), 0)

# tab:radius-cutoff against table2_radius_cutoff.json; its first column of counts is tab:learned-perseed.
_rc = json.loads(pathlib.Path("results/paperA_rev_20261223/table2_radius_cutoff.json").read_text(encoding="utf-8"))
_rk = ("0.05,1e-05", "0.02,1e-05", "0.1,1e-05", "0.05,0.0001", "0.05,0.001")
_rt = {"$B=1$": "two atoms, B=1: midpoint", "$B=2$": "two atoms, B=2: midpoint", "$B=3$": "two atoms, B=3: midpoint",
       "triangle": "triangle, B=2: centre", "edge midpoints": "triangle: edge midpoints"}
_rcell = {(c["target"], c["w"], c["column"]): c["counts"] for c in _rc["cells"]}
_seen, _name = set(), ""
for _r in _table_rows("tab:radius-cutoff"):
    _name = _r[0] or _name
    _key = (_rt[_name.rsplit(", ", 1)[0]], _name.rsplit(", ", 1)[1].strip("$"), _r[1])
    _base = [int(x) for x in _r[2].split(",")]
    _paper = [_base] + [_base if c == "same" else [b if x == r"$\cdot$" else int(x) for x, b in zip(c.split(","), _base)]
                        for c in _r[3:]]
    check(f"radius-cutoff: {_key[0]} {_key[1]} {_key[2]}", 1.0, float(_paper == [_rcell[_key][k] for k in _rk]), 0)
    _seen.add(_key)
check("radius-cutoff: learned cells", 36, len(_rcell), 0)
check("radius-cutoff: rows printed", 18, len(_seen), 0)
check("radius-cutoff: the other cells keep all counts", 1.0,
      float(all(all(c[k] == c[_rk[0]] for k in _rk) for q, c in _rcell.items() if q not in _seen)), 0)
check("radius-cutoff: first column is tab:learned-perseed", 1.0,
      float(all(c[_rk[0]] == _psd[q]["counts"] for q, c in _rcell.items())), 0)
_rctl = {(c["target"], c["w"], c["column"]): c["counts"] for c in _rc["controls"]}
check("radius-cutoff: the controls and these cells are all of tab:learned-perseed", 1.0, float(
    len(_rctl) == 36 and {**_rcell, **_rctl}.keys() == _psd.keys()
    and all(c[_rk[0]] == _psd[q]["counts"] and q[1] in ("0w_c", "0.9w_c") for q, c in _rctl.items())), 0)
check("radius-cutoff: controls of data, oracle never change", 0, max(
    abs(a - b) for q, c in _rctl.items() if q[2] == "data, oracle" for k in _rk[1:] for a, b in zip(c[k], c[_rk[0]])), 0)
_big = max((abs(c[k][i] - c[_rk[0]][i]), q, i, k) for q, c in _rctl.items() for k in _rk[1:] for i in range(5))
check("radius-cutoff: largest change of a control, velocity at B=3 and 0.9w_c from 0.05 to 0.1", 1.0, float(
    _big[1:] == (("two atoms, B=3: midpoint", "0.9w_c", "velocity"), 1, _rk[2])
    and [_rctl[_big[1]][k][1] for k in (_rk[0], _rk[2])] == [450, 537]), 0)
in_tex("one velocity network at $B=3$ and $0.9w_c$, from $450$ sources within $0.05$ to $537$ within $0.1$")
check("radius-cutoff: exact two-atom probabilities move by < 1e-7", 1.0, float(_rc["quoted"]["exact_two_atom_max_change"] < 1e-7), 0)
_do = {q: c for q, c in _rcell.items() if q[2] == "data, oracle"}
_moves = [(q[0], q[1], i, c[_rk[0]][i] - c[k][i]) for q, c in _do.items() for k in _rk[1:] for i in range(5)
          if abs(c[_rk[0]][i] - c[k][i]) > 1]
check("radius-cutoff: data, oracle moves by > 1 source only in triangle seed 0 (113 and 36)", 1.0, float(sorted(_moves) == [
    ("triangle, B=2: centre", "10w_c", 0, 36), ("triangle, B=2: centre", "5w_c", 0, 113)]), 0)
_vo = _rcell[("triangle, B=2: centre", "10w_c", "velocity, oracle")]
check("radius-cutoff: velocity, oracle seed 1 at 10w_c: 26 and 1975", 1.0, float((_vo[_rk[0]][1], _vo[_rk[2]][1]) == (26, 1975)), 0)
_w1 = {(r["target"], r["column"], r["seed"]): r["counts_by_r"] for r in _rc["without_input_delta_0.1"]}
_v0 = _w1[("two atoms, B=1", "velocity", 0)]
check("radius 0.1: velocity seed 0, B=1, 2w_c", 281, _v0["2"], 0)
check("radius 0.1: as a fraction", 0.137, round(_v0["2"] / 2048, 3), 1e-9)
check("radius 0.1: 4 sources at 0.5w_c, none at 0, 5 and 10w_c", 1.0, float((_v0["0.5"], _v0["0"], _v0["5"], _v0["10"]) == (4, 0, 0, 0)), 0)
check("radius 0.1: none at B=1 in velocity seeds 1-4", 0, max(max(_w1[("two atoms, B=1", "velocity", s)].values()) for s in range(1, 5)), 0)
check("radius 0.1: at most 2 at the triangle's centre", 2, max(max(_w1[("triangle", "velocity", s)].values()) for s in range(5)), 0)
_of = _rc["quoted"]["velocity_seed0_B1_2wc_within_0.1"]
check("radius 0.1: largest offset", -0.067, round(max(_of["min"], _of["max"]), 3), 1e-9)
check("radius 0.1: smallest offset", -0.099, round(min(_of["min"], _of["max"]), 3), 1e-9)
check("w=0, B=3: velocity counts", 1.0, float(_rc["quoted"]["velocity_B3_w0_counts"] == [40, 437, 0, 13, 0]), 0)
_vb3 = "two atoms, B=3: midpoint"  # the seed that holds the mass at every guidance strength (Section 5)
check("B=3 velocity, one seed at w=0", 0.21, round(max(_rc["quoted"]["velocity_B3_w0_counts"]) / 2048, 2), 1e-9)
for _w, _v, _e in (("2w_c", 0.23, 0.07), ("5w_c", 0.24, 0.22)):
    _r = _psd[(_vb3, _w, "velocity")]
    check(f"B=3 velocity, one seed at {_w}", _v, round(max(_r["counts"]) / 2048, 2), 1e-9)
    check(f"B=3 velocity, exact at {_w}", _e, round(_r["exact"] / 2048, 2), 1e-9)
_nd8 = [r for r in json.loads(pathlib.Path("results/paperA_e7_20261203/learned_composition_nd_summary.json")
                              .read_text())["rows"]]
check("d=8, 32 grid: finished runs", 10, sum(len(s) for s in {(r["variant"], r["dim"]): r["seeds"] for r in _nd8}.values()), 0)
_far = [_f.parent.name for _f in sorted(pathlib.Path("results/learned_composition_nd_20261125").glob("*/summary.json"))
        if max(_e["max_norm"] for _a in json.loads(_f.read_text(encoding="utf-8"))["arms"] for _e in _a["by_eps"] if _e["eps"] == 1e-5) > 100]
check("d=8, 32 grid: runs with trajectories far outside the unit ball at eps=1e-5", 5, len(_far), 0)
check("d=8, 32 grid: of them, velocity runs in d=8 and data-predicting runs in d=8 and d=32", 1.0,
      float([sum(_n.startswith(_p) for _n in _far) for _p in ("d8_cfm_v", "d8_cfm_x_a", "d32_cfm_x_a")] == [3, 1, 1]), 0)
check("d=8, 32 grid: largest occupancy from 2w_c", 0.002, round(max(r["occ_max"] for r in _nd8 if r["r"] >= 2), 3), 1e-9)
check("d=8, 32 grid: least exact fraction from 2w_c", 0.400, round(min(r["exact"] for r in _nd8 if r["r"] >= 2), 3), 1e-9)
check("d=8, 32 grid: largest exact fraction", 0.997, round(max(r["exact"] for r in _nd8), 3), 1e-9)
if CONF:
    in_tex("Of $27$ planned runs in $d=8$, $32$ and $128$ at $B=1$, $10$ finished")
    in_tex("$1024$ sources within $0.05$ of the midpoint, where the exact field ends $0.400$ to $0.997$")
check("w=0, B=3: velocity mean", 0.048, round(sum(_rc["quoted"]["velocity_B3_w0_counts"]) / 5 / 2048, 3), 1e-9)
_da = _rcell[("two atoms, B=1: midpoint", "2w_c", "data")], _rcell[("two atoms, B=1: midpoint", "5w_c", "data")]
check("radius-cutoff: data seed 3 at 0.02, 0.05 and 0.1", 1.0, float(
    [(c[_rk[1]][3], c[_rk[0]][3], c[_rk[2]][3]) for c in _da] == [(0, 849, 849), (0, 0, 1803)]), 0)
_many = {(k, q[2]): {i for r, c in _rcell.items() if r[2] == q[2] and (r[0].startswith("triangle") or "B=1" in r[0])
                     for i in range(5) if c[k][i] > 0.01 * 2048} for k in _rk for q in _rcell if q[2] in ("velocity", "data")}
check("radius-cutoff: > 1% without the input in at most one seed (B=1, triangle)", 1, max(len(s) for s in _many.values()), 0)

# The fixed-step positive control: counts, steps and both codings.
_pc = json.loads(pathlib.Path("results/stress_positive_control_20261125/summary.json").read_text(encoding="utf-8"))
check("control: sources", 4096, _pc["M"], 0)
check("control: steps 0.0180 and 0.0090", 1.0, float({round(r["dtau"], 4) for r in _pc["rows"]} == {0.018, 0.009}
                                                     and {round(math.log(100) / n, 4) for n in (256, 512)} == {0.018, 0.009}), 0)
for _wr, _n, _f, _pr in ((0.9, 0, 0.0, 0.0), (1.1, 201, 0.049, 0.050), (2.0, 1681, 0.410, 0.406), (10.0, 4046, 0.988, 0.991)):
    _lg = [r for r in _pc["rows"] if r["coding"] == "logits" and r["w_over_wc"] == _wr]
    check(f"control: logits at {_wr}w_c, six settings, all the exact basin", 1.0, float(len(_lg) == 6 and all(
        r["midpoint_count"] == r["exact_basin_count"] == _n and r["disagree"] == 0 for r in _lg)), 0)
    check(f"control: fraction at {_wr}w_c", _f, round(_n / 4096, 3), 1e-9)
    check(f"control: probability at {_wr}w_c", _pr, round(_lg[0]["exact_midpoint_probability"], 3), 1e-9)
check("control: blow-up coding", 1.0, float({(r["w_over_wc"], r["steps_per_segment"], r["gap"], r["midpoint_count"])
                                             for r in _pc["rows"] if r["coding"] != "logits" and r["midpoint_count"]}
                                            == {(1.1, 512, 0.01, 201)}), 0)

# The CIFAR-10 pairs one by one.
for _group, _ratio, _lo, _hi in (("selected", "2.0", 0.035, 0.354), ("random", "1.1", 0.0, 0.016),
                                 ("random", "2.0", 0.006, 0.102), ("random", "5.0", 0.057, 0.330)):
    _f = [rows[_ratio]["classes"].count("mid") / 512 for rows in _datasets[_group].values()]
    check(f"CIFAR {_group} at {_ratio}: least fraction", _lo, round(min(_f), 3), 1e-9)
    check(f"CIFAR {_group} at {_ratio}: largest fraction", _hi, round(max(_f), 3), 1e-9)

# The certified sinks: the printed bounds, recomputed from the certified lambda_1 and rho, and the worked example.
_ct = {(r["config"], r["w"]): r for r in json.loads(pathlib.Path(
    "results/paperA_proofs_20261203/certified_sink/certificates_v2.json").read_text(encoding="utf-8"))}


def _chi2_cdf(d, u):
    """Pr(chi^2_d < u) for even d and small u, by the series of the regularised gamma function."""
    _x, _a = u / 2, d // 2
    _t = _x ** _a / math.factorial(_a)
    return _t * math.fsum((-_x) ** k * _a / ((_a + k) * math.factorial(k)) for k in range(12))


_cb = _src(r"\label{prop:certbasin}", _texA)
_disp = _cb[_cb.index("\\Pr(X_1=z)\\ \\ge\\\n\\begin{cases}", _cb.index(r"\label{prop:certbasin}")):]
_printed = [float(f"{a}e{b}") for a, b in re.findall(r"(\d\.\d+)\\times10\^\{(-\d+)\}", _disp[:_disp.index(r"\end{cases}")])]
_order = [("tri2", "1.1 w_c", "boxes"), ("tri2", "2 w_c", "boxes"), ("tri2", "5 w_c", "boxes"),
          ("simplex8", "1.1 w_c", "analytic"), ("simplex8", "2 w_c", "analytic"), ("simplex8", "5 w_c", "analytic")]
_order += [(c, next(w for k, w in _ct if k == c), r) for c, r in (("rect2", "boxes"), ("cube8", "analytic"))]
check("certified sinks: bounds printed", 8, len(_printed), 0)
check("certified sinks: all M(0) and Gamma(0) certified", 1.0,
      float(len(_ct) == 8 and all(r["M0_encloses_0"] and r["Gamma0_negdef_certified"] for r in _ct.values())), 0)
for (_c, _w, _route), _b in zip(_order, _printed):
    _z = _ct[(_c, _w)]
    _u = math.e * _z["certificates"][_route]["lam1"] * _z["certificates"][_route]["rho"] ** 2
    check(f"certified sink {_c} {_w}: printed over stored bound", 1.0, _b / _z["P_lower_bound"][_route], 1e-9)
    check(f"certified sink {_c} {_w}: rounded down, within 0.1% of its formula", 1.0,
          float(0.999 < _b / _chi2_cdf(_z["d"], _u) <= 1), 0)
_z = _ct[("tri2", "2 w_c")]
_m = (math.exp(2) - 1) / (math.exp(2) + 2)
_an, _bx, _C = _z["certificates"]["analytic"], _z["certificates"]["boxes"], 2 * (1 + 2 * 2 * (1 - _m ** 2) / _m ** 2)
_u = math.e * _bx["lam1"] * _bx["rho"] ** 2
for _lab, _v, _x in (("lambda_t", 0.26847, _down(_z["lam_t"], 5)), ("C", 11.28, round(_C, 2)),
                     ("analytic rho", 0.015871, _down(_an["rho"], 6)), ("rho = 2 lambda_t/3C", 0.015871, _down(2 * _z["lam_t"] / 3 / _C, 6)),
                     ("analytic lambda_1", 0.089491, _down(_an["lam1"], 6)), ("box lambda_1", 0.13423, _down(_bx["lam1"], 5)),
                     ("box rho", 0.12697, _down(_bx["rho"], 5)), ("radius ratio", 8.0, round(_bx["rho"] / _an["rho"], 3)),
                     ("e lambda_1 rho^2 (x1e3)", 5.883, _down(1e3 * _u, 3)), ("bound (x1e3)", 2.937, _down(1e3 * (1 - math.exp(-_u / 2)), 3)),
                     ("source radius", 0.0767, _down(math.sqrt(_u), 4)), ("analytic bound (x1e5)", 3.064, 1e5 * _z["P_lower_bound"]["analytic"])):
    check(f"worked certificate: {_lab}", _v, _x, 1e-9)

# tab:learned-protocol: the settings stored with the four networks of tab:learned-main (five seeds, both problems).
_dirs = [d for f, v in (("learned_composition_20261021", "cfm_v"), ("composition_ablation_20261105", "cfm_v_s"),
                        ("composition_ablation_20261105", "cfm_x"), ("learned_composition_20261021", "cfm_x_s"),
                        ("learned_composition_2d_20261021", "cfm_v"), ("composition_ablation_2d_20261105", "cfm_v_s"),
                        ("composition_ablation_2d_20261105", "cfm_x"), ("learned_composition_2d_20261021", "cfm_x_s"))
         for d in sorted(pathlib.Path("results", f).glob(f"{v}_seed[0-9]"))]
_cfgs = [json.loads((d / "summary.json").read_text(encoding="utf-8")) for d in _dirs]
check("protocol: networks", 40, len(_cfgs), 0)
for _k, _v in (("steps", 200000), ("batch", 2048), ("lr", 0.003), ("p_drop", 0.1), ("h", 1.0),
               ("n_sources", 2048), ("source_seed", 20261021), ("rtol", [1e-05, 1e-07]), ("eps_out", [0.01, 0.001, 0.0001, 1e-05])):
    check(f"protocol: {_k} in every network", 1.0, float(all(c[_k] == _v for c in _cfgs)), 0)
_lc = [pathlib.Path("scripts/theory", f).read_text(encoding="utf-8") for f in ("learned_composition.py", "learned_composition_2d.py")]
check("protocol: optimiser, warm-up, decay to 1% and clipping in both scripts", 1.0, float(all(x in c for c in _lc for x in (
    "torch.optim.AdamW(field.parameters(), lr=lr, weight_decay=0.0)", "warm = min(1000, steps // 10)",
    "(0.01 + 0.99 * 0.5 * (1 + math.cos(math.pi * k / steps)))", "clip_grad_norm_(field.parameters(), 1.0)"))), 0)
check("protocol: training draws (x1e8)", 4.1, round(2048 * 200000 / 1e8, 1), 1e-9)

# tab:exact-checks: each value is recomputed from the stored results, formatted as printed and looked up in its row.
_rows = _table_rows("tab:exact-checks")
_xr = {r[0].split(": ")[1]: " & ".join(r) for r in _rows if r[0] != "statement"}
if CONF:                    # the row of the remark that only the extended version states
    _xr.update({r[0].split(": ")[1]: " & ".join(r) for r in _table_rows("tab:exact-checks", _ext_only)
                if r[0].endswith(": reduction to the line")})
check("exact checks: rows", 18, len(_xr), 0)
check("exact checks: rows of the last block", 4, len(_rows) - 1 - [r[0] for r in _rows].index("statement"), 0)


def _row_has(row, *vals):
    """Every string of vals stands in the row of tab:exact-checks whose first cell ends in `row`."""
    for v in vals:
        check(f"exact checks, {row}: {v[:44]}", 1.0, float(v in _xr[row]), 0)


def _tj(p):
    return json.loads(pathlib.Path("results", p).read_text(encoding="utf-8"))


def _sci(x, n):
    """x as a LaTeX number with n digits after the point, e.g. 1.6\\times10^{-7}."""
    m, e = f"{x:.{n}e}".split("e")
    return rf"{m}\times10^{{{int(e)}}}"


# Label noise: no failure of the ratio test in any stored exact arm.
check("exact checks: ratio-test failures of the exact field", 0.0,
      max(1 - c["exact"]["on_atom_run"] for d in _s10runs for c in d["cutoffs"]), 0)
check("exact checks: cutoffs of the exact arm", 1.0, float(all(
    np.allclose(sorted(c["eps"] for c in d["cutoffs"]), [1e-4, 1e-3, 1e-2], rtol=1e-9) for d in _s10runs)), 0)
_row_has("label noise", f"${_s10runs[0]['n_conditions'] * _s10runs[0]['M']}$ samples", "none of them fails")
# Ties of an average: every offset ends near an atom at 1e-18; the adaptive solver stops early.
_tie = _tj("novelty_interventions_20261016/tie-cutoff-refinement-recorded/results.json")
_tl = [r for r in _tie["rows"] if r["x0"] != 0 and r["eps"] == min(q["eps"] for q in _tie["rows"])]
check("exact checks: tie offsets, largest distance to an atom at the last cutoff (x1e4)", 4,
      math.ceil(1e4 * max(abs(abs(r["endpoint"]) - 1) for r in _tl)), 0)
check("exact checks: tie offsets and bandwidths", 1.0, float(
    sorted({(r["h"], r["x0"]) for r in _tl}) == [(h, x) for h in (0.05, 0.2, 1.0) for x in (1e-12, 1e-8, 1e-4)]
    and abs(_tl[0]["eps"] * 1e18 - 1) < 1e-9), 0)
check("exact checks: adaptive runs that stop early", 4, sum(not r["success"] for r in _tie["adaptive"]), 0)
check("exact checks: adaptive runs", 6, len(_tie["adaptive"]), 0)
_row_has("ties", r"$\eps=10^{-18}$", r"within $4\times10^{-4}$ of an atom", "in four of six runs")
# Two atoms: zero below w_c, positive above it, and the ratio to the formal law.
_sym = [r for n, r in _tc.items() if n.startswith("symmetric")]
check("exact checks: two atoms, zero below w_c", 0.0, max(r["basin_probability"] for r in _sym if r["w_over_wc"] < 1), 0)
check("exact checks: two atoms, positive above w_c", 1.0, float(
    min(r["basin_probability"] for r in _sym if r["w_over_wc"] > 1) > 0 and min(r["ratio_P"] for r in _ts["rows"]) > 0), 0)
_r13 = [_tsr[(b, 0.3)] for b in (1.0, 2.0, 3.0)]
_row_has("two atoms", f"${min(_r13):.3f}$ to ${max(_r13):.3f}$ at $1.3w_c$",
         f"${min(_tsr[(b, 0.0003)] for b in (1.0, 2.0, 3.0)):.4f}$ at $1.0003w_c$")
_row_has("perturbed priors", *(f"${_tc[n]['basin_probability']:.3f}$" for n in (
    "weights_0.6_0.4", "unequal_log_odds", "nonuniform_unconditional", "all_three", "symmetric_B2_w1")))
# The reduction to the line.
_red = [v for i in _tj("paperA_proofs_20261203/two_atom_reduction_check.json")["instances"] for v in i.values() if isinstance(v, dict)]
check("exact checks: reduction, pairs times strengths", 8, len(_red), 0)
_row_has("reduction to the line", "$" + _sci(max(v["field_identity_max_rel_err"] for v in _red), 1) + "$",
         "$" + _sci(max(v[k] for v in _red for k in ("max_|P_perp u - eps P_perp x0|", "max_|q/r - qt_1d|")), 1) + "$")
_row_has("$w=w_c$", "$" + _sci(_cw[(True, 1.0, 0.0, 1.0, 3)]["width"], 1) + "$", "$" + _sci(_cw[(True, 1.0, 0.0, 1.0, 8)]["width"], 1) + "$",
         f"${_cw[(True, 1.5, 0.0, 1.0, 8)]['width']:.3f}$")
_row_has("sinks", *(f"${a}\\times10^{{{b}}}$" for a, b in (f"{v:.3e}".replace("e-0", "e-").split("e") for v in (min(_printed), max(_printed)))))
# Three fields on the grid of coefficients: basins found, and the cells without one next to the boundary.
_sp1 = _tj("theory_signed_probability_20261121/summary.json")["B1"]
check("exact checks: three fields, cells with and without a basin", _sp1["sink_cells"], _sp1["positive_cells"] + _sp1["missed_sinks"], 0)
_row_has("three fields", f"${_sp1['sink_cells']}$ points", f"a basin at ${_sp1['positive_cells']}$", f"at the other ${_sp1['missed_sinks']}$")
# Edge midpoints: none below their threshold, a positive fraction above, no unresolved source.
_em = {r: _bm["fields"][f"conj_r{r}"]["mc"] for r in ("1.1", "2", "5", "10")}
check("exact checks: edge midpoints, none unresolved, none at 1.1w_c", 0, sum(m["unresolved"]["count"] for m in _em.values()) + _em["1.1"]["edges"]["count"], 0)
# One field and guidance on the same triangle: atoms only, and the law of Theorem thm:endpoint(a) for one field.
_one = [_bm["fields"]["one_r0"]["mc"][f"atom{k}"]["p"] for k in range(3)]
_law = [math.exp(_bm["B"] * (k == 0)) / (math.exp(_bm["B"]) + 2) for k in range(3)]
check("exact checks: one field and guidance, sources that end off the atoms", 0, sum(
    _bm["fields"][f]["mc"][c]["count"] for f in ("one_r0", "cfg_r2") for c in ("centre", "edges", "unresolved")), 0)
check("exact checks: one field, frequencies within one standard error of the law", 1.0, float(all(
    abs(a - b) <= math.sqrt(b * (1 - b) / _bm["n_mc"]) for a, b in zip(_one, _law))), 0)
_row_has("one field, guidance", f"${_bm['n_mc']}$ sources", f"$w={_bm['fields']['cfg_r2']['w']:.2f}$",
         "$%.3f$, $%.3f$ and $%.3f$, against $%.3f$, $%.3f$ and $%.3f$" % (*_one, *_law))
# The grid of the phase diagram: a basin in every cell above w_c.
_pd = np.load("results/paperA_figs_20261203/phase_diagram.npz")
_pa = 10.0 ** _pd["logw"][None, :] > 1 / np.sinh(_pd["B"][:, None]) ** 2
check("exact checks: phase diagram, integrated cells", int(_pa.sum()), _tj("paperA_figs_20261203/summary.json")["integrated_cells"], 0)
_row_has("two atoms", f"${_pa.sum()}$ points above $w_c$", f"at least ${_pd['P'][_pa].min():.4f}$ on the grid")
_row_has("edge midpoints", f"${_bm['n_mc']}$ sources", f"${_bm['r_edge']:.3f}w_c$", "$%.3f$, $%.3f$ and $%.3f$" % tuple(_em[r]["edges"]["p"] for r in ("2", "5", "10")))
_row_has("signed combinations", f"${_cnt[0]}$ random", f"none in the ${_cnt[0] - _cnt[2]}$ combinations", f"in ${_cnt[1]}$ of the other ${_cnt[2]}$")
check("exact checks: signed combinations, a profile without a subtracted intermediate prior", 0, _cnt[1] - (_cnt[2] - _cnt[3]), 0)
# Negative prompts: one interval or none for every (s, pair).
_iv = [len(v) for v in _npd.values()]
check("exact checks: negative prompts, cases with one interval", 24, _iv.count(1), 0)
check("exact checks: negative prompts, cases with none", 3, _iv.count(0), 0)
check("exact checks: negative prompts, strengths and pairs", 1.0, float(len({k[2] for k in _npd}) == 9 and len({k[:2] for k in _npd}) == 3 and len(_iv) == 27), 0)
_row_has("negative prompts", "for nine $s$ and three pairs", "one interval in $24$ cases, none in three", "$0.316$ for the milder one")
# Hard conditioning.
_hc = _tj("paperA_proofs_20261203/hard_conjunction_check.json")
_h1 = [r for i in _hc["H1_random"] for r in i["rows"]]
check("exact checks: hard conditioning, instances and strengths", 1.0, float(len(_hc["H1_random"]) == 16 and {len(i["rows"]) for i in _hc["H1_random"]} == {5}), 0)
check("exact checks: hard conditioning, endpoint distance <= 2.6e-4", 1.0, float(2.5e-4 < max(r["max_endpoint_dist"] for r in _h1) <= 2.6e-4), 0)
check("exact checks: hard conditioning, squared error over bound <= 0.2501", 1.0, float(0.25 < max(r["max_sq_err_over_bound"] for r in _h1) <= 0.2501), 0)
check("exact checks: hard conditioning, shared labels split 25 and 56", 1.0, float(all(sorted(r["endpoints"].values()) == [25, 56] for r in _hc["H2_examples"])), 0)
_row_has("hard conditioning", r"$2.6\times10^{-4}$", "$0.2501$", "$81$ sources split $25$ and $56$")
# The handoff bound.
_hb = _tj("paperA_proofs_20261203/handoff_bound_check.json")
check("exact checks: handoff bound violations", 0, _hb["total_violations"], 0)
check("exact checks: handoff tolerances", 1.0, float({r["tol"] for r in _hb["rows"]} == {1e-2, 1e-4}), 0)
_row_has("after the two-atom handoff", f"after ${_hb['cases']}$ handoffs", f"${_hb['max_err_over_Delta']:.3f}$ of the bound", "$" + f"{_pair_n:,}".replace(",", "{,}") + "$ stored handoffs")
# The rows that could not contradict their statements.
_ni = _tj("novelty_interventions_20261016/summary.json")
check("exact checks: atoms only, largest fraction beyond 1% of the separation", 0.0, _ni["exact_final_max_fraction_outside_threshold"], 0)
_row_has("atoms only", f"${_ni['exact_final_cells']}$ cells")
_spc = _tj("theory_spectral_20261206/summary.json")["configs"]
_fb = {k: [round(c["result"]["checkpoints"][-1]["frac_bounded"], 4) for c in _spc if (c["prediction"]["class"] == "sink") == k] for k in (True, False)}
check("exact checks: sampled basins, none at the sources and saddles", 1.0, float(_fb[False] == [0.0] * 6 and len(_fb[True]) == 8 and _fb[True].count(0) == 2), 0)
check("exact checks: sampled basins, the empty sinks are the simplex at 1.1 and 2w_c", 1.0, float({(c["name"], c["w_over_wc"]) for c in _spc if c["prediction"]["class"] == "sink"
      and c["result"]["checkpoints"][-1]["frac_bounded"] == 0} == {("simplex8", 1.1), ("simplex8", 2.0)}), 0)
_row_has("sampled basins", f"${min(x for x in _fb[True] if x):.4f}$ to ${max(_fb[True]):.4f}$ at six sinks")
_mid2 = {g: [r["2.0"]["classes"].count("mid") for r in _datasets[g].values()] for g in ("selected", "random")}
_mid2["near-duplicate"] = [round(512 * next(r["midpoint"] for r in p["runs"]["main"]["rows"] if r["ratio"] == 2.0)) for p in _nd["pairs"]]
check("exact checks: CIFAR-10 pairs, the midpoint is reached at 2w_c by every pair", 1.0, float(min(map(min, _mid2.values())) > 0), 0)
_row_has("CIFAR-10 pairs", "all $%d$ of $%d$, $%d$ of $%d$ and $%d$ of $%d$" % tuple(x for v in _mid2.values() for x in (sum(v), 512 * len(v))))
_row_has("finite cutoff", *("$%.4f$, $%.4f$ and $%.4f$ at $h=%g$" % (*(_fcd[(h, e)]["fraction_within_0.05"] for e in (1e-3, 1e-4, 1e-5)), h) for h in (0.05, 0.2)))

for _s in (r"$0,43,85,\dots,1999$", r"$\operatorname{round}(1999j/47)$", "sources at $5w_c$ and $36$ at $10w_c$ between $\\eps=10^{-3}$ and $10^{-5}$",
           "The velocity network of seed~$0$ ends $281$ of the $2048$ sources\n($0.137$) within $0.1$ of the midpoint at $B=1$, $2w_c$, where the exact field ends $834$",
           r"offsets between $-0.067$ and $-0.099$", r"seed~$1$ ends $26$ sources within $0.05$ of the centre and $1975$ within $0.1$",
           "the velocity networks end $40$,\n$437$, $0$, $13$ and $0$ of the $2048$ sources within $0.05$ of it, a mean fraction of $0.048$",
           r"$0.035$ to $0.354$ on a single pair",
           "from $0$ to $0.016$ at $1.1w_c$, from $0.006$ to $0.102$\nat $2w_c$ and from $0.057$ to $0.330$ at $5w_c$",
           ("leave the blend all but empty at every\nguidance strength (radius $0.05$;" if CONF
            else "leave the blend all but empty at every guidance strength (radius $0.05$;"),
           *(() if CONF else ("$1583$ subtract an intermediate prior, among them all\n$143$ with a profile with $F'<0$",)),
           r"certifies $\lambda_t=0.26847$", r"$C=2(1+2w)\approx11.28$", r"$\rho=0.015871$ and $\lambda_1=0.089491$ and gives the bound $3.064\times10^{-5}$",
           r"certifies $\lambda_1=0.13423$ on the eight times larger radius $\rho=0.12697$", r"$e\lambda_1\rho^2=5.883\times10^{-3}$",
           r"$2.937\times10^{-3}$: every source with $|x_0|<\rho\sqrt{e\lambda_1}=0.0767$", "sampled fraction is $0.141$",
           "there is no fixed training-sample size: $4.1\\times10^8$ draws", r"AdamW without weight decay, gradient norm clipped at $1$"):
    in_tex(_s)
if CONF:  # wording of the submission's shorter protocols
    check("signed combinations: without a subtracted intermediate", 2258, _cnt[0] - _cnt[2], 0)
    for _s in (r"none in the $2258$ combinations that subtract no such prior; one in $143$ of the other $1583$",
               r"$4096$ sources are integrated in $\tau$ with step $0.018$ or $0.009$",
               r"$0.410$ of them end at the midpoint at $2w_c$, as under the exact field ($0.406$)",
               "the minimum, median and maximum of this probability are $0.194$, $0.930$\nand $1.000$ at $h=4$ and $0.024$, $0.148$ and $0.934$ at $h=6$",
               r"$w_c=1.160$ and $4.802$", r"with $\upsilon=(2,1)$ and" "\n" r"$b=(2,\tfrac12)$",
               "Over all $2000$ labels the medians are $0.933$ and\n$0.151$", r"$917$ of $4096$ ($0.224$)", r"$309$ of $6144$ ($0.050$)",
               r"with learning rate $2\times10^{-4}$ and batch", r"moves no fraction by more than $0.008$", r"(seed $20261105$)", r"(seed $20261108$,"):
        in_tex(_s)

print("\nExact flows drawn in the figures (results/exact_flow_paths_20261224)")
_fl = json.loads(pathlib.Path("results/exact_flow_paths_20261224/summary.json").read_text(encoding="utf-8"))
_law = _fl["line"]["law"]
for _n, _v in (("exact", 0.5), ("noise", 0.881), ("guidance", 0.995), ("two", 0.026)):
    check(f"two atoms, {_n}: probability of a_1", _v, _law[_n]["+1"], 6e-4)
check("two atoms, three fields at 2w_c: midpoint", 0.406, _law["three"]["0"], 6e-4)
check("two atoms, three fields at 2w_c: each atom", 0.297, _law["three"]["-1"], 6e-4)
check("two atoms: the midpoint probability is the one of Table tab:composition", next(
    r["basin_probability"] for r in json.loads(pathlib.Path("results/theory_composition_20261019/summary.json").read_text(
        encoding="utf-8"))["rows"] if r["name"] == "symmetric_B1_w2wc"), _law["three"]["0"], 1e-9)
check("two atoms: w_c at B=1", 0.724, _fl["line"]["w_c"], 5e-4)
check("two atoms: w = 2w_c, c = -1/2, B = 1", 1.0, float(_fl["line"]["w"] == 2 * _fl["line"]["w_c"] and _fl["line"]["c_two"] == -0.5 and _fl["line"]["B"] == 1), 0)
for _n, _c in _fl["plane"]["classes"].items():                   # atoms, centre, three edge midpoints, unresolved
    check(f"triangle, {_n}: 400 sources, blends only above w_c, none unresolved", 1.0,
          float(sum(_c) == 400 and _c[7] == 0 and (sum(_c[3:7]) > 0) == (_n == "above")), 0)
_fc = _fl["cifar"]["fields"]
check("CIFAR-10 paths: the endpoints at w_c/2 and 2w_c are the stored classes", 1024, _fc["below"]["agree_with_stored"] + _fc["above"]["agree_with_stored"], 0)
check("CIFAR-10 paths: midpoint reached at 2w_c only, none unresolved", 1.0,
      float([v["blend"] > 0 for v in _fc.values()] == [False, False, False, True] and not any(v["unresolved"] for v in _fc.values())), 0)
check("CIFAR-10 paths: sources, sources drawn, first image, second image", 1.0,
      float((_fl["cifar"]["sources"], _fl["cifar"]["drawn"], *_fl["cifar"]["pair"]) == (512, 128, 1578, 1677)), 0)
for _s in ("$0.5$, $0.881$, $0.995$ and\n$0.026$ in (a)--(d), and in (e) $0.406$ to the midpoint", "$0.297$ to\neach atom",
           "the same $400$ sources from $\\N(0,I_2)$ (seed\n$20261224$)", "the pair of training images $1578$\nand $1677$",
           "every one of the $512$ endpoints is the one found there", "Top: paths of $128$\nsources"):
    in_tex(_s)
print("\nOptional items of the 2026-12-22 review")
_mp = json.loads(pathlib.Path("results/cifar_midpoint_pairs_20261225/summary.json").read_text(encoding="utf-8"))
for _k, _v in (("images", 2000), ("pairs", 1999000), ("pairs_only_two_nearest", 565381), ("cross_class_pairs", 1799514),
               ("cross_class_pairs_only_two_nearest", 494279)):
    check(f"CIFAR-10 midpoints: {_k}", _v, _mp[_k], 0)
check("CIFAR-10 midpoints: cross-class share (%)", 27, round(100 * _mp["cross_class_pairs_only_two_nearest"] / _mp["cross_class_pairs"]), 0)
check("CIFAR-10 midpoints: share of all pairs (%)", 28, round(100 * _mp["pairs_only_two_nearest"] / _mp["pairs"]), 0)
check("CIFAR-10 midpoints: least number of cross-class partners", 17, _mp["cross_class_partners_per_image"]["min"], 0)
for _h, _k, _v in (("4", 2, 0.995), ("6", 10, 0.80)):
    check(f"exposure h={_h}: record returned within {_k} queries, at the median", _v,
          1 - (1 - _ex["h"][_h]["at_48"]["self_weight"]["median"]) ** _k, 5e-3)
check("mass near a tie at eps*B = r", 0.68, math.erf(1 / math.sqrt(2)), 5e-3)
_sb = {b["name"]: b for b in json.loads(pathlib.Path("results/theory_signed_combinations_20261121/summary.json").read_text(
    encoding="utf-8"))["basins"]}
for _n, _c, _b, _p in (("conjunction_unequal_B2", [1.2, -1.0, 0.8], [2.0, 0.0, -2.0], 0.742),
                       ("negative_prompt_milder", [0.91, -4.0, 4.09], [2.0, 0.25, 0.0], 0.316)):
    check(f"fig:signed, {_n}: coefficients and log-odds", 1.0, float(_sb[_n]["c"] == _c and _sb[_n]["B"] == _b), 0)
    check(f"fig:signed, {_n}: midpoint probability", _p, round(_sb[_n]["midpoint_probability"], 3), 1e-9)
_mc = next(f["mc"] for f in _bm["fields"].values() if f["r"] == 2.0 and f["kind"] not in ("one", "cfg"))
check("tab:learned-main caption: centre at 2w_c, 32768 sources", 0.131, round(_mc["centre"]["p"], 3), 1e-9)
check("tab:learned-main caption: edge midpoints at 2w_c, 32768 sources", 0.409, round(_mc["edges"]["p"], 3), 1e-9)
check("tab:learned-main caption: largest standard error, 4096 sources", 0.008, round(0.5 / math.sqrt(4096), 3), 1e-9)
for _s in (r"It holds for $494{,}279$ of the $1{,}799{,}514$ pairs from different classes ($27\%$)",
           r"every image being in at least $17$ of them, and for $565{,}381$ of all $1{,}999{,}000$ pairs ($28\%$)",
           r"$0.995$ after two queries at $h=4$ and $0.80$ after ten at $h=6$",
           "is about $2\\Phi(\\eps B/r)-1$,\nthat is, $0.68$ at $\\eps B=r$",
           r"Among $2000$ CIFAR-10 images, $27\%$ of the cross-class pairs meet the condition on $z$",
           r"has coefficients $1.2$ and $0.8$ at $B=\pm2$ and $-1$",
           r"$-4$ at $B(p_{\mathrm{neg}})=\tfrac14$ and $4.09$ on the unconditional field",
           r"which give $0.131$ for the centre and $0.409$ for the",
           r"with $s_{\mathrm{neg}}=s$ at $B(p_{\mathrm{pos}}),B(p_{\mathrm{neg}})=3,2$ for $s\in(1.07,5.70)$",
           *((r"leaves $389$ ($h=4$) and $622$ ($h=6$) failures of $2304$; $0.715$ and $0.752$",) if CONF else ())):
    in_tex(_s)
print("\nFigure fig:network-samples: copies by at least one of the two tests, per network of the second integration")
_nets = {}
with np.load("results/paperA_e7_20261203/offsupport_sscd/per_sample.npz") as _s:
    for _h, _seed in ((4, 0), (4, 1), (4, 2), (6, 0), (6, 1), (6, 2)):
        _off, _cos = _s[f"h{_h}_s{_seed}_off"], _s[f"h{_h}_s{_seed}_nn_sim"]
        _nets[_h, _seed] = np.stack([~_off & (_cos > 0.5), _off & (_cos > 0.5), _off & (_cos <= 0.5), ~_off & (_cos <= 0.5)])
_union = {_k: int(_v[:2].sum() + _v[3].sum()) for _k, _v in _nets.items()}
check("network samples: size of each network's set", 768, len(_nets[4, 0][0]), 0)
for _what, _k, _v in zip(("both tests", "SSCD only", "neither test", "ratio only"), (649, 91, 28, 0), _nets[4, 0]):
    check(f"network samples: copies by {_what} (h=4, seed 0)", _k, int(_v.sum()), 0)
check("network samples: copies by at least one test (h=4, seed 0)", 740, _union[4, 0], 0)
_rest = sorted(_v / 768 for _k, _v in _union.items() if _k != (4, 0))
for _what, _want, _got in (("its share", 0.964, 740 / 768), ("smallest of the other five", 0.917, _rest[0]),
                           ("largest of the other five", 0.953, _rest[-1])):
    check(f"network samples: {_what}", _want, round(_got, 3), 1e-9)
with np.load("results/cifar_offatom_midpoints_20261125/exp3_cifar_heff_h4_s0_ckpt_60000.npz") as _s:
    for _what, _k, _v in zip(("both", "SSCD only", "neither"), (48, 32, 17), _nets[4, 0]):
        check(f"network samples: conditions with a sample in panel {_what!r}", _k, len(set(_s["rows"][_v].tolist())), 0)
for _s in (r"$740$ of its $768$ samples ($0.964$)", r"against $0.917$ to $0.953$ for the other five",
           r"($6$ of $48$, $4$ of $32$ and $4$ of $17$)"):
    in_tex(_s)

print("\nWording items of the 2026-12-25 review")
for _h, _n, _pc in (("4", 1678, 84), ("5", 990, 50), ("6", 349, 17)):  # labels whose own record comes back with probability >= 1/2
    _a = _ex["h"][_h]["all_N"]
    check(f"exposure h={_h}: labels with self-weight at least one half", _n, _a["self_weight_ge_0.5"], 0)
    check(f"exposure h={_h}: their share (%)", _pc, round(100 * _a["self_weight_ge_0.5"] / _ex["N"]), 0)
check("exposure h=6: largest self-weight over all labels", 0.996, round(_ex["h"]["6"]["all_N"]["self_weight"]["max"], 3), 1e-9)
check("exposure: label dimension", 1536, _ex["k"], 0)
_nmc = json.loads(pathlib.Path("results/nonmember_controls_20261210/summary.json").read_text())
for _h, _v in (("4", 0.952), ("6", 0.933)):
    check(f"copies by the ratio test or SSCD at 0.5, h={_h}", _v, _r3(1 - _nmc["samples"][_h]["c=0.5"]["off_and_not_copy_of_all"]["share"]), 1e-9)
check("product form, K=2: w=1 exceeds w_c from B", 0.88, round(math.asinh(1), 2), 1e-9)
_bd = [math.floor(float(f"{v:.6e}".split("e")[0]) * 1000) / 1000 for v in (min(_printed), max(_printed))]
check("Section 5: least certified bound (mantissa, e-39)", 1.257, _bd[0], 1e-9)
check("Section 5: largest certified bound (mantissa, e-2)", 1.868, _bd[1], 1e-9)
check("d=8, 32 grid: strengths from 2w_c", 1.0, float({r["r"] for r in _nd8 if r["exact"] > 0} == {2.0, 5.0, 10.0}), 0)
for _s in ((r"the probability is at least $1.257\times10^{-39}$ (simplex, $1.1w_c$) to $1.868\times10^{-2}$ (triangle, $5w_c$)" if CONF
            else r"interval arithmetic adds lower bounds from $1.257\times10^{-39}$ to" + "\n" + r"$1.868\times10^{-2}$"),
           r"least one half for $84\%$ and $17\%$ of all $2000$ images",
           r"above $w_c$ once $\sinh B>1$ ($B>0.88$)",
           r"$0.952$ and $0.933$ of all samples are", r"($84\%$) at $h=4$", r"$349$ ($17\%$) at",
           *((r"about $0.95$ and $0.93$ of all their samples are copies",
              r"$10$ finished; from $2w_c$ on they" + "\n" + r"end at most $0.002$ of their sources at the blend (exact: $0.400$ to $0.997$)") if CONF else
             (r"by the ratio test or SSCD about $0.95$ and" + "\n" + r"$0.93$ of all samples are copies", r"$990$ ($50\%$) at $h=5$",
              r"where the largest is $0.996$",
              r"from $2w_c$ on they end at most $0.002$ of their sources at the blend (exact: $0.400$ to $0.997$)"))):
    in_tex(_s)
print("\nCIFAR-10 classes: where the exact conjunction ends (item 10 of the 2026-12-25 review)")
_cc = json.loads(pathlib.Path("results/cifar_class_conjunction_20261226/summary.json").read_text(encoding="utf-8"))
check("two classes: images, pairs of classes, sources per pair, seed", 1.0,
      float((_cc["images"], _cc["class_pairs"], _cc["per_class_pair"], _cc["seed"]) == (2000, 45, 24, 20261226)), 0)
_cw = _cc["by_w"]
check("two classes: guidance strengths", 1.0, float(sorted(_cw, key=float) == ["0", "1", "2", "6.5"]), 0)
for _w, _n, _pc in (("0", 1080, 100), ("1", 1011, 94), ("2", 994, 92), ("6.5", 998, 92)):
    _c = _cw[_w]
    check(f"two classes, w={_w}: sources", 1080, _c["sources"], 0)
    check(f"two classes, w={_w}: at the midpoint of one image of each class", _n, _c["midpoint_of_one_image_of_each_class"], 0)
    check(f"two classes, w={_w}: their share (%)", _pc, round(100 * _c["midpoint_of_one_image_of_each_class"] / _c["sources"]), 0)
    check(f"two classes, w={_w}: undecided sources", 0, _c["undecided"], 0)
    check(f"two classes, w={_w}: same endpoint at relative tolerance 1e-10", 1080, _c["same_endpoint_at_rtol_1e-10"], 0)
    check(f"two classes, w={_w}: a and b among the nearest images of every other endpoint", _c["elsewhere"],
          _c["elsewhere_both_images_among_the_nearest"], 0)
_c0 = json.loads(pathlib.Path("results/cifar_class_conjunction_20261226/endpoints_w0.json").read_text(encoding="utf-8"))["table"]
for _p in ([0, 1], [8, 9]):  # the endpoints that fig:composition(c) draws: the first source of the first and of the last pair of classes
    _row = min((r for r in _c0 if r[1:3] == _p), key=lambda r: r[0])
    check(f"two classes {_p}, w=0: the drawn source ends at a midpoint with no other image as near", 1.0, float(_row[5] == 1 and _row[-1] > 0), 0)
check("two classes: least number of midpoints for one pair of classes", 19, min(c["midpoints_per_class_pair"][0] for c in _cw.values()), 0)
check("two classes: images in the other endpoints", 1.0,
      float({m for c in _cw.values() for m in c["elsewhere_number_of_images"]} == {"3", "4", "5", "6"}), 0)
check("two classes: largest distance of an endpoint from its midpoint, over r (rounded up)", 0.38,
      math.ceil(100 * max(c["elsewhere_largest_distance_to_the_midpoint_over_r"] or 0 for c in _cw.values())) / 100, 1e-9)
check("two classes: least distance of an endpoint to a training image (rounded down)", 6.5,
      math.floor(10 * min(c["least_distance_to_a_training_image"] for c in _cw.values())) / 10, 1e-9)
check("two classes: no endpoint passes the ratio test as a copy", 1.0,
      float(min(c["least_ratio_of_the_two_nearest_distances"] for c in _cw.values()) > 1 / 3), 0)
for _s in ((r"at least $92\%$ of $1080$" + "\n" + r"sources end at a midpoint of one image of each and none at an image" if CONF
            else r"the conjunction sends at least $92\%$ of" + "\n" + r"$1080$ sources to a midpoint $(a+b)/2$ and none to an image"),
           r"At $w=0$ all $1080$ sources end at the midpoint of one image of each",
           r"$1011$, $994$ and $998$ of them do" + "\n" + r"($94\%$, $92\%$ and $92\%$), and at least $19$ of the $24$ for each pair of classes",
           r"The others end within $0.38\,r$ of", r"every endpoint is at distance at least $6.5$ from all of them",
           r"at relative tolerance $10^{-10}$ instead of $10^{-8}$" + "\n" + "every source keeps its endpoint"):
    in_tex(_s)
print("\nCopy filters on typical CIFAR-10 blends: appendix F.2 (2026-12-26)")
_bf = json.loads(pathlib.Path("results/cifar_blend_filters_20261226/summary.json").read_text())
_bq = ("0.5", "1% of held-out", "0.1% of held-out")
for _q, _c in zip(_bq, (0.5, 0.608, 0.874)):
    check(f"blend filters: threshold {_q}", _c, round(_bf["thresholds"][_q], 3), 1e-9)
_share = lambda v: f"${v:g}\\%$"
for _g, _name, _n, _med, _fl in (
        ("selected", "midpoints, eight selected pairs", 8, 0.73, (8, 8, 1)),
        ("random", "midpoints, twelve random pairs", 12, 0.62, (12, 7, 0)),
        ("classes", "midpoints, random pairs from different classes", 2000, 0.57, (84, 30, 0)),
        ("flow_w0", "endpoints for two classes, $w=0$", 1080, 0.59, (90, 39, 0.1)),
        ("flow_w1", "endpoints for two classes, $w=1$", 1080, 0.57, (87, 33, 0)),
        ("flow_w2", "endpoints for two classes, $w=2$", 1080, 0.57, (87, 32, 0.1)),
        ("flow_w6.5", "endpoints for two classes, $w=6.5$", 1080, 0.57, (87, 34, 0))):
    _r = _bf["groups"][_g]
    check(f"blend filters, {_g}: blends", _n, _r["blends"], 0)
    check(f"blend filters, {_g}: median of the largest cosine", _med, round(_r["largest_cosine"]["median"], 2), 1e-9)
    check(f"blend filters, {_g}: flagged by the ratio test", 0, _r["ratio_test"]["flagged"], 0)
    for _q, _v in zip(_bq, _fl):
        _k = _r["sscd"][_q]["flagged"]
        check(f"blend filters, {_g}: flagged at {_q}", _v, _k if _n < 20 else round(100 * _k / _n, 1 if _v < 1 else 0), 1e-9)
    in_tex(f"{_name} & ${_n}$ & ${_med:.2f}$ & "
           + " & ".join(f"${v}$ of ${_n}$" if _n < 20 else _share(v) for v in _fl) + r"\\")
check("blend filters: held-out images", 10000, _bf["held_out"]["images"], 0)
check("blend filters: median of the held-out cosines", 0.41, round(_bf["held_out"]["median_cosine"], 2), 1e-9)
for _q, _v in zip(_bq, (5.6, 1.1, 0.1)):
    check(f"blend filters: held-out images flagged at {_q} (%)", _v, round(100 * _bf["held_out"]["sscd"][_q]["share"], 1), 1e-9)
in_tex(r"held-out images & $10000$ & $0.41$ & $5.6\%$ & $1.1\%$ & $0.1\%$\\")
_ty = [_bf["groups"][g] for g in ("classes", "flow_w0", "flow_w1", "flow_w2", "flow_w6.5")]
check("blend filters: typical blends", 6320, sum(r["blends"] for r in _ty), 0)
check("blend filters: typical blends flagged at the 0.1% threshold", 2, sum(r["sscd"][_bq[2]]["flagged"] for r in _ty), 0)
_miss = [100 - 100 * r["sscd"][_bq[1]]["flagged"] / r["blends"] for r in _ty]
check("blend filters: midpoints of the drawn pairs missed at the 1% threshold (%)", 70, round(_miss[0]), 0)
check("blend filters: endpoints missed at the 1% threshold, least (%)", 61, round(min(_miss[1:])), 0)
check("blend filters: endpoints missed at the 1% threshold, most (%)", 68, round(max(_miss[1:])), 0)
check("blend filters: least share flagged at cosine 0.5 (%)", 84, round(min(100 * r["sscd"]["0.5"]["share"] for r in _ty)), 0)
check("blend filters: largest share flagged at cosine 0.5 (%)", 90, round(max(100 * r["sscd"]["0.5"]["share"] for r in _ty)), 0)
for _s in (r"The threshold that flags $1\%$ of held-out images misses $70\%$ of the midpoints of the $2000$ pairs",
           r"and $61\%$ to $68\%$ of the endpoints, though it misses none of the eight selected midpoints",
           r"$0.1\%$ misses all but two of these $6320$ blends. The cosine $0.5$ used for the networks flags $84\%$ to $90\%$ of",
           r"descriptor set to flag $1\%$ of held-out images misses $61\%$ to $68\%$ of the blends at which the exact conjunction"):
    in_tex(_s)
print(f"\n{ok} checks passed, {fail} failed"
      + (f" ({ext} text checks read from the extended version's cut appendices)" if ext else ""))
raise SystemExit(1 if fail else 0)
