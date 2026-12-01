"""Paper B, review items R8, R10 and R13: robustness re-analyses of the stored denoiser-swap outputs.

    PYTHONPATH=. python scripts/mechanism/paperB_robustness_20261130.py

Inputs are the three swap_per_sample.npz files of scripts/mechanism/paperB_swap.py (same MODELS list). Every
definition is imported from scripts/mechanism/paperB_swap.py and reused unchanged:
  =L        net->exact endpoint's nearest training image == that of the learned (all-network) endpoint;
  off-atom  d1/d2 >= RATIO (1/3 in the paper); landing = 1 - off for exact->net;
  clocks    `crossing` (first crossing as s decreases, linear in log s between swap levels);
  axes      nominal (switch at s) and effective (geometric mean of the two schedule levels between
            which the switch happens, `effective_levels`);
  intervals Wilson 95% for shares; paired bootstrap over samples, 4000 resamples, percentile 95%,
            censored replicates as +inf / 0 (`boot_levels`). The resampling indices are drawn from
            np.random.default_rng(SEED) in MODELS order, one (B, n) draw per model, exactly as
            paperB_swap.main() does, so the 1/3 clocks and their intervals reproduce swap_clocks.json.

R8   =L per model and s with Wilson intervals; the level where =L first reaches 0.9 on the nominal and
     the geometric-mean axis; =L interpolated at sigma = 1 on both axes; =L restricted to samples whose
     learned endpoint has d1/d2 < 0.9. Top-2 and non-pixel variants are not computable from the npz
     files (they store only d1, d2 and the index of the nearest image, in pixel space).
R10  exact->net off-atom shares and landing clocks at d1/d2 thresholds 0.2, 1/3, 0.5 and at an absolute
     cutoff d1 < D_ABS; quartiles (and an ECDF at fixed points) of d1/d2 per swap level and direction.
R13  the swap levels on the time axis t = 1/(1+sigma) that the paper uses for Bertrand et al. (2025) and
     Liu et al. (2026), next to the switch times the paper attributes to them.

Outputs in results/paperB_20261130/robustness/: summary.json, tables.tex.
"""
from __future__ import annotations

import json
import math
import re
from pathlib import Path

import numpy as np

from scripts.mechanism.paperB_swap import (B_BOOT, MODELS, RATIO, SEED, _jsonable, boot_levels, crossing,
                                 effective_levels, wilson)

OUT = Path("results") / "paperB_20261130" / "robustness"
TEX = Path("paper_mechanism") / "main.tex"
OLD = Path("results") / "paperB_20261121" / "swap" / "swap_clocks.json"
MARGIN = 0.9                    # R8: learned endpoint "not near-tied" when d1/d2 < MARGIN
THRESHOLDS = {"0.2": 0.2, "1/3": RATIO, "0.5": 0.5}
ABS_FACTOR = 2.0                # R10: D_ABS = ABS_FACTOR x median d1 of the memorising model's own copies
SEED_FILT = SEED + 1130         # bootstrap seed for the margin-filtered subsets (not in paperB_swap)
ECDF_AT = [0.05, 0.1, 0.2, 1 / 3, 0.5, 0.7, 0.9]
SHORT = {"public": "public", "sub1000": "1000 img.", "sub500": "500 img."}


class _FixedIdx:
    """Stand-in for a Generator whose .integers returns pre-drawn indices (paired across variants)."""

    def __init__(self, idx):
        self.idx = idx

    def integers(self, lo, hi, size):
        assert size == self.idx.shape and hi == self.idx.shape[1]
        return self.idx


def interp_at(s, f, x):
    """f at level x, linear in log s between the bracketing levels (s decreasing); nan outside."""
    s = np.asarray(s, float)
    f = np.asarray(f, float)
    if x > s[0] or x < s[-1]:
        return float("nan")
    i = int(np.nonzero(s >= x)[0].max())
    if i == len(s) - 1 or s[i] == x:
        return float(f[i])
    w = (math.log(s[i]) - math.log(x)) / (math.log(s[i]) - math.log(s[i + 1]))
    return float(f[i] + w * (f[i + 1] - f[i]))


def boot_interp(idx, ind, s, x):
    """Bootstrap interval of interp_at; at a swap level itself (no interpolation) the Wilson interval."""
    s = np.asarray(s, float)
    if np.any(np.isclose(s, x, rtol=0, atol=1e-12)):
        i = int(np.nonzero(np.isclose(s, x, rtol=0, atol=1e-12))[0][0])
        w = wilson(int(ind[i].sum()), ind.shape[1])
        return {"lo": w["lo"], "hi": w["hi"], "interval": "Wilson 95% (swap level, no interpolation)"}
    means = ind[:, idx].mean(axis=2)                    # (levels, B)
    v = np.array([interp_at(s, means[:, b], x) for b in range(means.shape[1])])
    q = np.quantile(v, [0.025, 0.975], method="inverted_cdf")
    return {"lo": float(q[0]), "hi": float(q[1]), "interval": "paired bootstrap 95%"}


def clock(curves, axes, spec, idx):
    """Point value and bootstrap interval of one clock on every axis, via paperB_swap.boot_levels."""
    name, curve, thr, rising = spec
    bt = boot_levels(_FixedIdx(idx), curves, axes, [spec], idx.shape[1], B=idx.shape[0])
    out = {"curve": curve, "threshold": thr}
    for ax, s in axes.items():
        v, st = crossing(s, curves[curve].mean(axis=1), thr, rising)
        out[ax] = {"value": v, "status": st, "boot95": bt["intervals"][name][ax]}
    return out


def quant(x):
    q = np.quantile(x, [0.25, 0.5, 0.75])
    return {"q1": float(q[0]), "median": float(q[1]), "q3": float(q[2]), "min": float(np.min(x)),
            "max": float(np.max(x)), "ecdf": {f"{a:.4g}": float(np.mean(x < a)) for a in ECDF_AT}}


# --------------------------------------------------------------------------- per-model analysis
def analyse(m, idx, d_abs, rng_f):
    z = np.load(m["path"])
    swaps = np.asarray(z["swap_sigmas"], float)
    sigma = np.asarray(z["sigma"], float)
    br = effective_levels(sigma, swaps)
    axes = {"nominal": swaps, "effective": np.array([b["s_eff"] for b in br]),
            "last_network_level": np.array([b["last_old_level"] for b in br])}
    nnL = z["learned:nn"]
    n = len(nnL)
    rL = z["learned:d1"] / z["learned:d2"]
    keep = rL < MARGIN
    res = {"n": n, "swap_levels": swaps.tolist(), "handover_brackets": br,
           "learned_ratio": quant(rL), "exact_ratio": quant(z["exact:d1"] / z["exact:d2"]),
           "margin_filter": {"rule": f"learned d1/d2 < {MARGIN}", "n_kept": int(keep.sum())}}

    # ---- R8: choice
    eqL = np.stack([z[f"net2exact@{s:g}:nn"] == nnL for s in swaps])
    res["eqL"] = [dict(s=float(s), **wilson(int(eqL[i].sum()), n)) for i, s in enumerate(swaps)]
    res["eqL_filtered"] = [dict(s=float(s), **wilson(int(eqL[i][keep].sum()), int(keep.sum())))
                           for i, s in enumerate(swaps)]
    cur = {"n2e_eqL": eqL}
    res["s_sel90"] = clock(cur, axes, ("s_sel", "n2e_eqL", 0.9, True), idx)
    res["eqL_at_sigma1"] = {}
    for ax, s in axes.items():
        res["eqL_at_sigma1"][ax] = {"value": interp_at(s, eqL.mean(axis=1), 1.0), **boot_interp(idx, eqL, s, 1.0)}
    nk = int(keep.sum())
    if nk >= 10:
        idx_f = rng_f.integers(0, nk, size=(B_BOOT, nk))
        res["s_sel90_filtered"] = clock({"n2e_eqL": eqL[:, keep]}, axes, ("s_sel", "n2e_eqL", 0.9, True), idx_f)
        res["eqL_filtered_at_sigma1"] = {
            ax: {"value": interp_at(s, eqL[:, keep].mean(axis=1), 1.0), **boot_interp(idx_f, eqL[:, keep], s, 1.0)}
            for ax, s in axes.items()}

    # ---- R10: landing under four criteria
    crit = {k: (lambda d1, d2, t=t: d1 / d2 >= t) for k, t in THRESHOLDS.items()}
    crit["abs"] = lambda d1, d2: d1 >= d_abs
    res["landing"] = {}
    for ck, f in crit.items():
        e2n_off = np.stack([f(z[f"exact2net@{s:g}:d1"], z[f"exact2net@{s:g}:d2"]) for s in swaps])
        n2e_off = np.stack([f(z[f"net2exact@{s:g}:d1"], z[f"net2exact@{s:g}:d2"]) for s in swaps])
        cv = {"e2n_off": e2n_off, "e2n_on": ~e2n_off}
        L = {"learned_off": wilson(int(f(z["learned:d1"], z["learned:d2"]).sum()), n),
             "exact_off": wilson(int(f(z["exact:d1"], z["exact:d2"]).sum()), n),
             "e2n_off": [dict(s=float(s), **wilson(int(e2n_off[i].sum()), n)) for i, s in enumerate(swaps)],
             "n2e_off_k": [int(v) for v in n2e_off.sum(axis=1)]}
        for spec in (("s_land", "e2n_off", 0.5, False), ("s_land90", "e2n_on", 0.9, True),
                     ("s_land10", "e2n_on", 0.1, True)):
            L[spec[0]] = clock(cv, axes, spec, idx)
        res["landing"][ck] = L

    # ---- d1/d2 distribution per level and direction
    res["ratio_quartiles"] = {
        "exact2net": [dict(s=float(s), **quant(z[f"exact2net@{s:g}:d1"] / z[f"exact2net@{s:g}:d2"])) for s in swaps],
        "net2exact": [dict(s=float(s), **quant(z[f"net2exact@{s:g}:d1"] / z[f"net2exact@{s:g}:d2"])) for s in swaps]}
    res["_e2n_on"] = {ck: [1 - v["p"] for v in res["landing"][ck]["e2n_off"]] for ck in res["landing"]}
    res["_eqL"] = eqL.mean(axis=1).tolist()
    return res


# --------------------------------------------------------------------------- reproduction check
def parse_tex():
    """Table 1 (tab:swap) rows and Table 2 (tab:window-main) exact->net rows and clock rows."""
    tex = TEX.read_text(encoding="utf-8")
    t1 = tex[tex.index(r"\begin{tabular}{@{}rr ccc ccc ccc@{}}"):tex.index(r"\label{tab:swap}")]
    rows1 = {}
    for ln in t1.splitlines():
        mm = re.match(r"^\$([\d.]+)\$\s*&\s*\$([\d.]+)\$\s*&(.*)\\\\", ln.strip())
        if mm:
            rows1[float(mm.group(1))] = [float(x) for x in re.findall(r"\$([\d.]+)\$", mm.group(3))]
    t2 = tex[tex.index(r"\label{tab:swap}"):tex.index(r"\label{tab:window-main}")]
    rows2 = {}
    for ln in t2.splitlines():
        mm = re.match(r"^&\s*\$([\d.]+)\$\s*&\s*\$\\infty\$\s*&(.*)\\\\", ln.strip())
        if mm:
            cells = [c.strip() for c in mm.group(2).split("&")]
            rows2[float(mm.group(1))] = {"public_off_pct": cells[0], "sub1000_off_pct": cells[4],
                                         "sub500_off_pct": cells[6]}
    half = re.search(r"half land from \$s=\$.*?\$([\d.]+)\$ \$\[([\d.]+),([\d.]+)\]\$.*?\$([\d.]+)\$ \$\[([\d.]+),([\d.]+)\]\$.*?every \$s\$", t2)
    l90 = re.search(r"\$90\\%\$ land / chosen.*?\$([\d.]+)\$ / \$([\d.]+)\$.*?\$([\d.]+)\$ / \$([\d.]+)\$", t2)
    return rows1, rows2, [float(x) for x in half.groups()], [float(x) for x in l90.groups()]


def num(cell):
    v = re.findall(r"[\d.]+", cell)
    return float(v[0])


def reproduction_check(res):
    rows1, rows2, half, l90 = parse_tex()
    mism, n_checked = [], 0

    def chk(where, printed, mine, tol):
        nonlocal n_checked
        n_checked += 1
        if abs(printed - mine) > tol:
            mism.append({"where": where, "printed": printed, "recomputed": mine})

    keys = ["public", "sub1000", "sub500"]
    for s, cells in rows1.items():
        i = res["public"]["swap_levels"].index(s)
        for j, mk in enumerate(keys):
            eqL, off, eqE = cells[3 * j:3 * j + 3]
            chk(f"Table 1, {mk}, s={s:g}, =L", eqL, res[mk]["eqL"][i]["p"], 5.01e-4)
            chk(f"Table 1, {mk}, s={s:g}, exact->net off (1/3)", off, res[mk]["landing"]["1/3"]["e2n_off"][i]["p"], 5.01e-4)
    for s, c in rows2.items():
        i = res["public"]["swap_levels"].index(s)
        for mk in keys:
            p = num(c[f"{mk}_off_pct"])
            dec = len(c[f"{mk}_off_pct"].split(".")[1].rstrip("$ ")) if "." in c[f"{mk}_off_pct"] else 0
            chk(f"Table 2, {mk}, sigma_lo={s:g}, off-atom %", p,
                round(100 * res[mk]["landing"]["1/3"]["e2n_off"][i]["p"], dec), 1e-9)
    hp = res["public"]["landing"]["1/3"]["s_land"]["nominal"]
    h1 = res["sub1000"]["landing"]["1/3"]["s_land"]["nominal"]
    for lab, pr, mine in (("public half land", half[0], hp["value"]), ("public half land lo", half[1], hp["boot95"]["lo"]),
                          ("public half land hi", half[2], hp["boot95"]["hi"]), ("sub1000 half land", half[3], h1["value"]),
                          ("sub1000 half land lo", half[4], h1["boot95"]["lo"]), ("sub1000 half land hi", half[5], h1["boot95"]["hi"]),
                          ("public 90% land", l90[0], res["public"]["landing"]["1/3"]["s_land90"]["nominal"]["value"]),
                          ("public 90% chosen", l90[1], res["public"]["s_sel90"]["nominal"]["value"]),
                          ("sub1000 90% land", l90[2], res["sub1000"]["landing"]["1/3"]["s_land90"]["nominal"]["value"]),
                          ("sub1000 90% chosen", l90[3], res["sub1000"]["s_sel90"]["nominal"]["value"])):
        chk(f"Table 2, {lab}", pr, round(mine, 2), 1e-9)
    s5 = res["sub500"]["landing"]["1/3"]["s_land"]["nominal"]["status"]
    n_checked += 1
    if s5 != "reached_at_max_s":
        mism.append({"where": "Table 2, sub500 half land 'every s'", "printed": "every s", "recomputed": s5})
    # text of Section 5.3 / App. D: 90% chosen intervals and geometric-mean levels
    for where, pr, mine in (
            ("Sec 5.3 public 90% chosen CI lo", 0.74, res["public"]["s_sel90"]["nominal"]["boot95"]["lo"]),
            ("Sec 5.3 public 90% chosen CI hi", 1.05, res["public"]["s_sel90"]["nominal"]["boot95"]["hi"]),
            ("App D public 90% chosen, geometric mean", 0.76, res["public"]["s_sel90"]["effective"]["value"]),
            ("App D sub1000 90% chosen CI lo", 0.65, res["sub1000"]["s_sel90"]["nominal"]["boot95"]["lo"]),
            ("App D sub1000 90% chosen CI hi", 1.02, res["sub1000"]["s_sel90"]["nominal"]["boot95"]["hi"])):
        chk(where, pr, round(mine, 2), 1e-9)
    # and against the stored swap_clocks.json, to machine precision
    old = json.loads(OLD.read_text(encoding="utf-8"))["models"]
    pairs = []
    for mk in keys:
        for name, mine in (("s_sel", res[mk]["s_sel90"]), ("s_land", res[mk]["landing"]["1/3"]["s_land"]),
                           ("s_land90", res[mk]["landing"]["1/3"]["s_land90"]),
                           ("s_land10", res[mk]["landing"]["1/3"]["s_land10"])):
            for ax in ("nominal", "effective"):
                o = old[mk]["clocks"][name][ax]
                for a, b in ((o["value"], mine[ax]["value"]), (o["boot95"]["lo"], mine[ax]["boot95"]["lo"]),
                             (o["boot95"]["hi"], mine[ax]["boot95"]["hi"])):
                    a = float("inf") if a == "inf" else (float("nan") if a is None else float(a))
                    same = (math.isnan(a) and math.isnan(b)) or a == b or abs(a - b) < 1e-12
                    pairs.append(same)
                    if not same:
                        mism.append({"where": f"swap_clocks.json {mk} {name} {ax}", "printed": a, "recomputed": b})
    return {"entries_checked_against_main_tex": n_checked, "clock_entries_checked_against_swap_clocks_json": len(pairs),
            "mismatches": mism}


# --------------------------------------------------------------------------- R13
CITED = [  # (work, what the paper says, t on the paper's axis)
    ("Bertrand et al. (2025)", r"closed-form velocity up to $\tau$; no longer generalises once $\tau\ge0.3$", 0.3),
    ("Bertrand et al. (2025)", r"network fails to fit the closed form around $t\approx0.15$", 0.15),
    ("Liu et al. (2026)", r"switch after $t=0.2$ gives images that closely resemble training samples", 0.2),
]


def time_axes(res):
    keys = ["public", "sub1000", "sub500"]
    sw = res["public"]["swap_levels"]
    rows = []
    for i, s in enumerate(sw):
        b = res["public"]["handover_brackets"][i]
        rows.append({"s": s, "sigma": s, "t": 1 / (1 + s), "s_eff": b["s_eff"], "t_eff": 1 / (1 + b["s_eff"]),
                     "landing": {mk: {ck: res[mk]["_e2n_on"][ck][i] for ck in ("1/3", "0.5")} for mk in keys},
                     "eqL": {mk: res[mk]["_eqL"][i] for mk in keys}})
    cited = []
    for work, what, t in CITED:
        sig = (1 - t) / t
        cited.append({"work": work, "statement": what, "t": t, "sigma": sig,
                      "landing_interp": {mk: {ck: interp_at(sw, res[mk]["_e2n_on"][ck], sig) for ck in ("1/3", "0.5")}
                                         for mk in keys},
                      "eqL_interp": {mk: interp_at(sw, res[mk]["_eqL"], sig) for mk in keys}})
    own = {}
    for mk in keys:
        for ck in ("1/3", "0.5", "0.2", "abs"):
            v = res[mk]["landing"][ck]["s_land"]["nominal"]
            own[f"{mk}:{ck}"] = {"s_half_land": v["value"], "status": v["status"],
                                 "t_half_land": 1 / (1 + v["value"]) if v["status"] == "interp" else None}
    return {"mapping": "t = 1/(1+sigma), sigma = (1-t)/t (paper Sec. 5.3: 't=1/(1+s)'; flow-matching interpolant "
                       "x_t=(1-t)x_0+t x_1 with t=0 at the prior; EDM state x = Z/t)", "rows": rows, "cited": cited,
            "paper_half_land": own}


# --------------------------------------------------------------------------- LaTeX
def f3(x):
    return "--" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:.3f}"


def fclock(c, ax="nominal"):
    v = c[ax]
    if v["status"] == "reached_at_max_s":
        return r"$\ge5$"
    if v["status"] == "not_reached":
        return r"$<0.02$"
    b = v["boot95"]
    lo = r"<\!0.02" if b["lo"] == 0 else f"{b['lo']:.3f}"
    hi = r"\infty" if not np.isfinite(b["hi"]) else f"{b['hi']:.3f}"
    return f"${v['value']:.3f}$ $[{lo},{hi}]$"


def fwil(w, ci=True):
    if w["n"] == 0:
        return "--"
    return f"${w['p']:.3f}$" + (f" $[{w['lo']:.3f},{w['hi']:.3f}]$" if ci else "")


def tables_tex(res, ta, d_abs, conc):
    keys = ["public", "sub1000", "sub500"]
    sw = res["public"]["swap_levels"]
    L = []
    # ---- Table: choice
    L += [r"% Generated by scripts/mechanism/paperB_robustness_20261130.py; do not edit by hand.",
          r"\begin{table}[t]", r"\centering\small", r"\resizebox{\textwidth}{!}{%",
          r"\begin{tabular}{@{}rr cc cc cc@{}}", r"\toprule",
          r"& & \multicolumn{2}{c}{public ($50000$ images)} & \multicolumn{2}{c}{$1000$ images, $0.5$\,Mimg} & \multicolumn{2}{c}{$500$ images}\\",
          r"\cmidrule(lr){3-4}\cmidrule(lr){5-6}\cmidrule(l){7-8}",
          r"$s$ & $\bar s$ & $=$L & $=$L, $d_1/d_2<0.9$ & $=$L & $=$L, $d_1/d_2<0.9$ & $=$L & $=$L, $d_1/d_2<0.9$\\",
          r"\midrule"]
    for i, s in enumerate(sw):
        cells = [f"${s:g}$", f"${res['public']['handover_brackets'][i]['s_eff']:.3f}$"]
        for mk in keys:
            cells += [fwil(res[mk]["eqL"][i]), fwil(res[mk]["eqL_filtered"][i])]
        L.append(" & ".join(cells) + r"\\")
    L.append(r"\midrule")
    L.append(r"\multicolumn{2}{@{}l}{samples kept} & " + " & ".join(
        f"${res[mk]['n']}$ & ${res[mk]['margin_filter']['n_kept']}$" for mk in keys) + r"\\")
    for lab, ax in ((r"$=$L at $\sigma=1$, nominal", "nominal"), (r"$=$L at $\sigma=1$, geom.\ mean", "effective")):
        cells = []
        for mk in keys:
            v = res[mk]["eqL_at_sigma1"][ax]
            cells.append(f"${v['value']:.3f}$ $[{v['lo']:.3f},{v['hi']:.3f}]$")
            vf = res[mk].get("eqL_filtered_at_sigma1", {}).get(ax)
            cells.append(f"${vf['value']:.3f}$ $[{vf['lo']:.3f},{vf['hi']:.3f}]$" if vf else "--")
        L.append(r"\multicolumn{2}{@{}l}{" + lab + "} & " + " & ".join(cells) + r"\\")
    for lab, ax in ((r"$=$L reaches $0.9$, nominal $s$", "nominal"), (r"$=$L reaches $0.9$, geom.\ mean $\bar s$", "effective")):
        cells = []
        for mk in keys:
            cells.append(fclock(res[mk]["s_sel90"], ax))
            cells.append(fclock(res[mk]["s_sel90_filtered"], ax) if "s_sel90_filtered" in res[mk] else "--")
        L.append(r"\multicolumn{2}{@{}l}{" + lab + "} & " + " & ".join(cells) + r"\\")
    L += [r"\bottomrule", r"\end{tabular}}",
          r"\caption{" + conc["choice"] + r" Net$\to$exact at swap level $s$, $500$ samples per model. $=$L: share whose "
          r"nearest training image is that of the network's own endpoint, with Wilson $95\%$ intervals; the second column of "
          r"each model keeps only samples whose learned endpoint has $d_1/d_2<0.9$ (not near-tied). $\bar s$: geometric mean of "
          r"the two schedule levels between which the switch happens. $=$L at $\sigma=1$ is interpolated linearly in $\log s$ on "
          r"the nominal axis ($s$) or on the geometric-mean axis ($\bar s$); the level at which $=$L reaches $0.9$ uses the same "
          r"interpolation. Brackets for these rows: $95\%$ paired bootstrap over samples ($4000$ resamples; Wilson at nominal $\sigma=1$, a swap level); $\ge5$: already "
          r"reached at the largest swap level. Top-2 and non-pixel variants cannot be computed from the stored outputs, which "
          r"keep only the pixel distances $d_1$, $d_2$ and the index of the nearest image.}",
          r"\label{tab:robust-choice}", r"\end{table}", ""]

    # ---- Table: landing
    crit = [("0.2", r"$0.2$"), ("1/3", r"$1/3$"), ("0.5", r"$0.5$"), ("abs", r"$d_1$")]
    L += [r"\begin{table}[t]", r"\centering\small", r"\resizebox{\textwidth}{!}{%",
          r"\begin{tabular}{@{}r cccc cccc cccc@{}}", r"\toprule",
          r"& \multicolumn{4}{c}{public ($50000$ images)} & \multicolumn{4}{c}{$1000$ images, $0.5$\,Mimg} & \multicolumn{4}{c}{$500$ images}\\",
          r"\cmidrule(lr){2-5}\cmidrule(lr){6-9}\cmidrule(l){10-13}",
          r"$s$ & " + " & ".join([" & ".join(c[1] for c in crit)] * 3) + r"\\", r"\midrule"]
    for i, s in enumerate(sw):
        cells = [f"${s:g}$"]
        for mk in keys:
            cells += [f"${res[mk]['landing'][ck]['e2n_off'][i]['p']:.3f}$" for ck, _ in crit]
        L.append(" & ".join(cells) + r"\\")
    L.append(r"\midrule")
    L.append(r"no swap: learned & " + " & ".join(
        f"${res[mk]['landing'][ck]['learned_off']['p']:.3f}$" for mk in keys for ck, _ in crit) + r"\\")
    L += [r"\bottomrule", r"\end{tabular}}", r"\par\medskip", r"\begin{tabular}{@{}l ccc ccc@{}}", r"\toprule",
          r"& \multicolumn{3}{c}{half land from $s=$} & \multicolumn{3}{c}{$90\%$ land from $s=$}\\",
          r"\cmidrule(lr){2-4}\cmidrule(l){5-7}",
          r"criterion & public & $1000$ img. & $500$ img. & public & $1000$ img. & $500$ img.\\", r"\midrule"]
    names = {"0.2": r"$d_1/d_2<0.2$", "1/3": r"$d_1/d_2<1/3$ (paper)", "0.5": r"$d_1/d_2<0.5$",
             "abs": f"$d_1<{d_abs:.3f}$"}
    for ck, _ in crit:
        cells = [names[ck]] + [fclock(res[mk]["landing"][ck]["s_land"]) for mk in keys] + \
                [fclock(res[mk]["landing"][ck]["s_land90"]) for mk in keys]
        L.append(" & ".join(cells) + r"\\")
    L += [r"\bottomrule", r"\end{tabular}",
          r"\caption{" + conc["landing"] + r" Top: share of exact$\to$net endpoints off the training set at swap level $s$ under "
          r"four criteria, on-atom meaning $d_1/d_2<0.2$, $<1/3$ (the paper's), $<0.5$, or $d_1<" + f"{d_abs:.3f}" + r"$ "
          r"(twice the median $d_1$ of the $500$-image model's own on-atom samples; pixels in $[-1,1]$, $3072$ dimensions); "
          r"$500$ samples per model. Net$\to$exact is on-atom for every sample under all four criteria. Bottom: swap level, "
          r"interpolated in $\log s$, from which half and $90\%$ of the exact$\to$net samples land, with $95\%$ paired bootstrap "
          r"intervals over samples ($4000$ resamples, the resamples of Table~\ref{tab:window-main}); $\ge5$: already landed at "
          r"the largest swap level.}",
          r"\label{tab:robust-landing}", r"\end{table}", ""]

    # ---- Table: d1/d2 quartiles
    L += [r"\begin{table}[t]", r"\centering\small", r"\begin{tabular}{@{}r ccc ccc ccc@{}}", r"\toprule",
          r"& \multicolumn{3}{c}{public ($50000$ images)} & \multicolumn{3}{c}{$1000$ images, $0.5$\,Mimg} & \multicolumn{3}{c}{$500$ images}\\",
          r"\cmidrule(lr){2-4}\cmidrule(lr){5-7}\cmidrule(l){8-10}",
          r"$s$ & " + " & ".join(["$Q_1$ & median & $Q_3$"] * 3) + r"\\", r"\midrule"]
    for i, s in enumerate(sw):
        cells = [f"${s:g}$"]
        for mk in keys:
            q = res[mk]["ratio_quartiles"]["exact2net"][i]
            cells += [f"${q['q1']:.3f}$", f"${q['median']:.3f}$", f"${q['q3']:.3f}$"]
        L.append(" & ".join(cells) + r"\\")
    L.append(r"\midrule")
    L.append(r"learned & " + " & ".join(f"${res[mk]['learned_ratio'][k]:.3f}$" for mk in keys for k in ("q1", "median", "q3")) + r"\\")
    n2e_max = max(q["max"] for mk in keys for q in res[mk]["ratio_quartiles"]["net2exact"])
    L += [r"\bottomrule", r"\end{tabular}",
          r"\caption{" + conc["ratio"] + r" Quartiles of $d_1/d_2$ of the exact$\to$net endpoints at each swap level $s$, and of "
          r"the network's own endpoints (learned), $500$ samples per model. Net$\to$exact endpoints have $d_1/d_2\le"
          + f"{n2e_max:.1e}".replace("e-0", r"\times10^{-").replace("e-", r"\times10^{-") + r"}$ at every $s$ on every model, and "
          r"the exact field's own endpoints $d_1/d_2=0$ (to $10^{-5}$).}",
          r"\label{tab:robust-ratio}", r"\end{table}", ""]

    # ---- Table: time axes
    L += [r"\begin{table}[t]", r"\centering\small", r"\begin{tabular}{@{}l rrrr ccc c@{}}", r"\toprule",
          r"& & & & & \multicolumn{3}{c}{landing, $d_1/d_2<1/3$} & public, \\",
          r"\cmidrule(lr){6-8}",
          r"level & $\sigma$ & $t$ & $\bar s$ & $\bar t$ & public & $1000$ img. & $500$ img. & $d_1/d_2<0.5$\\",
          r"\midrule"]
    for r in ta["rows"]:
        L.append(f"$s={r['s']:g}$ & ${r['sigma']:.3f}$ & ${r['t']:.3f}$ & ${r['s_eff']:.3f}$ & ${r['t_eff']:.3f}$ & "
                 + " & ".join(f"${r['landing'][mk]['1/3']:.3f}$" for mk in keys)
                 + f" & ${r['landing']['public']['0.5']:.3f}$" + r"\\")
    L.append(r"\midrule")
    lab = {0: r"Bertrand, $\tau=0.3$", 1: r"Bertrand, $t\approx0.15$", 2: r"Liu, $t=0.2$"}
    for j, c in enumerate(ta["cited"]):
        li = c["landing_interp"]
        L.append(f"{lab[j]} & ${c['sigma']:.3f}$ & ${c['t']:.3f}$ & & & "
                 + " & ".join(f"${li[mk]['1/3']:.3f}$" if not math.isnan(li[mk]["1/3"]) else r"$s>5$" for mk in keys)
                 + " & " + (f"${li['public']['0.5']:.3f}$" if not math.isnan(li["public"]["0.5"]) else r"$s>5$") + r"\\")
    L.append(r"\midrule")
    ph = ta["paper_half_land"]
    for mk, lab2 in (("public", "public"), ("sub1000", r"$1000$ img.")):
        v, v5 = ph[f"{mk}:1/3"], ph[f"{mk}:0.5"]
        L.append(f"half land, {lab2} & ${v['s_half_land']:.3f}$ & ${v['t_half_land']:.3f}$ & & & "
                 + r"\multicolumn{3}{c}{$0.500$ by definition} & "
                 + (f"$s={v5['s_half_land']:.3f}$, $t={v5['t_half_land']:.3f}$" if mk == "public" else "") + r"\\")
    L += [r"\bottomrule", r"\end{tabular}",
          r"\caption{" + conc["time"] + r" Swap levels on the time axis $t=1/(1+\sigma)$ of the flow-matching interpolant "
          r"$x_t=(1-t)x_0+tx_1$ ($t=0$ at the prior), the axis on which Section~\ref{sec:related} places the switch times of "
          r"\citet{bertrand2025closed} and \citet{liu2025navigation}; both use $t=0$ at the prior, so one column serves both. "
          r"$\bar s$, $\bar t$: the switch placed at the geometric mean of the two schedule levels around it. Landing: share "
          r"of exact$\to$net endpoints on a training image. Middle rows: the switch times attributed to the two works, with "
          r"landing interpolated in $\log s$ between swap levels ($s>5$: outside the swept range). Bottom: the level from which "
          r"half of the samples land. Their criteria differ from ours (generalisation metrics or visual resemblance, not "
          r"$d_1/d_2$), and Liu et al.\ work in a latent space, so equal $t$ is not equal signal-to-noise ratio.}",
          r"\label{tab:time-axes}", r"\end{table}", ""]
    return "\n".join(L)


# --------------------------------------------------------------------------- main
def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED)
    idxs = {}
    for m in MODELS:
        n = len(np.load(m["path"])["learned:nn"])
        idxs[m["key"]] = rng.integers(0, n, size=(B_BOOT, n))      # same draws as paperB_swap.main()
    zm = np.load(MODELS[2]["path"])
    rL = zm["learned:d1"] / zm["learned:d2"]
    med_copy = float(np.median(zm["learned:d1"][rL < RATIO]))
    d_abs = ABS_FACTOR * med_copy
    rng_f = np.random.default_rng(SEED_FILT)
    res = {m["key"]: analyse(m, idxs[m["key"]], d_abs, rng_f) for m in MODELS}
    check = reproduction_check(res)
    ta = time_axes(res)

    # headline (abstract/contributions: "by sigma ~ 1 ... at least 88% of samples on every model")
    keys = [m["key"] for m in MODELS]
    head = {
        "nominal_s1_min_over_models": min(res[k]["eqL"][2]["p"] for k in keys),
        "nominal_s1_per_model": {k: res[k]["eqL"][2] for k in keys},
        "geometric_mean_sigma1_per_model": {k: res[k]["eqL_at_sigma1"]["effective"] for k in keys},
        "last_network_level_sigma1_per_model": {k: res[k]["eqL_at_sigma1"]["last_network_level"] for k in keys},
        "filtered_s1_per_model": {k: res[k]["eqL_filtered"][2] for k in keys},
        "filtered_geometric_sigma1_per_model": {k: res[k].get("eqL_filtered_at_sigma1", {}).get("effective") for k in keys},
    }
    assert res["public"]["swap_levels"][2] == 1.0
    gm = {k: res[k]["eqL_at_sigma1"]["effective"]["value"] for k in keys}
    conc = {
        "choice": (r"The share of samples whose image is fixed by $\sigma\approx1$ is at least $0.880$ at the nominal "
                   r"level but about $" + f"{min(gm.values()):.2f}" + r"$ when each switch is placed at the geometric mean "
                   r"of its schedule levels; on samples whose own endpoint is not near-tied ($d_1/d_2<0.9$; $23$, $133$ and "
                   r"$488$ samples) it is at least $0.97$ on both axes."),
        "landing": (r"The landing level moves with the criterion, but under every criterion the public and the "
                    r"$1000$-image model land half of their samples only after half of their images are chosen ($s=2.48$ "
                    r"and $4.74$), while the "
                    r"$500$-image model lands from every swap level."),
        "ratio": (r"The exact$\to$net endpoints of the non-memorising models move from near-tied to clearly on one "
                  r"image as $s$ decreases, with no gap in $d_1/d_2$ near the $1/3$ threshold."),
        "time": (r"On the common axis $t=1/(1+\sigma)$, the switch times of the two prior works ($t=0.15$ to $0.3$, "
                 r"$\sigma\approx2.3$ to $5.7$) fall where none of the public model's samples land under our criterion, "
                 r"and only $10\%$ of the $1000$-image model's at $\tau=0.3$ ($47\%$ under $d_1/d_2<0.5$); the public model "
                 r"lands half of its samples only from $t\approx0.66$ ($t\approx0.47$ under the looser $d_1/d_2<0.5$)."),
    }
    tex = tables_tex(res, ta, d_abs, conc)
    (OUT / "tables.tex").write_text(tex, encoding="utf-8")
    for k in keys:
        res[k].pop("_e2n_on"), res[k].pop("_eqL")
    out = {"script": "scripts/mechanism/paperB_robustness_20261130.py",
           "definitions_from": "scripts/mechanism/paperB_swap.py (wilson, crossing, effective_levels, boot_levels, RATIO, SEED, B_BOOT)",
           "bootstrap": {"resamples": B_BOOT, "seed": SEED, "note": "same index draws as paperB_swap.main(); paired across "
                         "thresholds; margin-filtered subsets resampled within the subset with seed " + str(SEED_FILT)},
           "margin": MARGIN, "thresholds": {**{k: v for k, v in THRESHOLDS.items()}, "abs_d1": d_abs},
           "abs_cutoff_rule": f"{ABS_FACTOR} x median d1 of the sub500 model's own on-atom (d1/d2<1/3) learned endpoints "
                              f"({med_copy:.4f}); pixels in [-1,1], d=3072, so RMS per coordinate {d_abs / math.sqrt(3072):.4f}",
           "not_computable": "top-2 =L and non-pixel (e.g. feature-space) =L: the npz files store only pixel d1, d2 and "
                             "the index of the nearest training image",
           "headline_88": head, "models": res, "time_axes": ta, "reproduction_check": check, "conclusions_in_captions": conc}
    (OUT / "summary.json").write_text(json.dumps(_jsonable(out), indent=1), encoding="utf-8")

    # console summary
    print(f"D_ABS = {d_abs:.4f}")
    print("reproduction:", check["entries_checked_against_main_tex"], "tex entries,",
          check["clock_entries_checked_against_swap_clocks_json"], "json entries; mismatches:", check["mismatches"])
    for k in keys:
        r = res[k]
        print(f"\n== {k}: kept {r['margin_filter']['n_kept']}")
        print("  =L      ", [f"{v['p']:.3f}[{v['lo']:.3f},{v['hi']:.3f}]" for v in r["eqL"]])
        print("  =L filt ", [f"{v['p']:.3f}" for v in r["eqL_filtered"]])
        print("  =L@sigma1", {a: (round(v['value'], 3), round(v['lo'], 3), round(v['hi'], 3)) for a, v in r["eqL_at_sigma1"].items()})
        if "eqL_filtered_at_sigma1" in r:
            print("  filt=L@sigma1", {a: (round(v['value'], 3), round(v['lo'], 3), round(v['hi'], 3)) for a, v in r["eqL_filtered_at_sigma1"].items()})
        print("  s_sel90 ", {a: fclock(r["s_sel90"], a) for a in ("nominal", "effective")},
              "filtered", {a: fclock(r["s_sel90_filtered"], a) for a in ("nominal", "effective")} if "s_sel90_filtered" in r else None)
        for ck, L in r["landing"].items():
            print(f"  [{ck}] off", [f"{v['p']:.3f}" for v in L["e2n_off"]], "learned", f"{L['learned_off']['p']:.3f}",
                  "n2e off k", sum(L["n2e_off_k"]), "| half", fclock(L["s_land"]), "geom", fclock(L["s_land"], "effective"),
                  "| 90%", fclock(L["s_land90"]))
    for c in ta["cited"]:
        print(c["work"], c["t"], round(c["sigma"], 3), {k: {a: round(b, 3) for a, b in v.items()} for k, v in c["landing_interp"].items()},
              {k: round(v, 3) for k, v in c["eqL_interp"].items()})
    print(ta["paper_half_land"])
    print(f"wrote {OUT / 'summary.json'} and {OUT / 'tables.tex'}")


if __name__ == "__main__":
    main()
