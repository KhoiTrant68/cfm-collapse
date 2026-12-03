"""Post-handoff error bound for the CIFAR-10 guided label averages (paper A, item S6 / R1-Q3).

For every archived pair handoff (the six groups replayed by replay_cifar_composition.py) this
script integrates, from the stored handoff state (tau_h, q_h), the reduced profile variable
s_hat (= zeta of the paper, s = r beta q) together with two comparison quantities of
Proposition S6 in docs/proofs/paperA_open_items_2026-12-03.md:

    Delta(tau)  >= |s(tau) - s_hat(tau)|      (shift of the full-field zeta from the reduced one)
    Rbar(tau)   >= sum_{l off pair} w_l/(w_i+w_j)  (off-pair odds of the unconditional posterior)

    dDelta/dtau = (1/t + r^2 beta [F'(s_hat) + F2 Delta]) Delta + D,   D = r^2 beta K_c (alpha_max+1) Rbar
    dlog Rbar/dtau = - r^2 beta kappa_hat,   Rbar(tau_h) = theta = tol/(1-tol)

with K_c = (1+w) e^{2B} + w and kappa_hat a lower bound of min_l kappa_l / r^2 over the
interval [s_hat - Delta, s_hat + Delta]. A source is CERTIFIED for the full field when the
robust barrier tests of Corollary S6 hold at some time for the whole interval s_hat +- Delta:

  midpoint:  a = |s_hat| + Delta < s_u,  a/t + r^2 beta F(a) + D < 0,  kappa_hat > 0 on [-a, a];
  atom:      sigma0 = |s_hat| - Delta > s_u (or > 0 below threshold), inf_{s >= sigma0} F(s) >
             K_c (alpha_max+1) Rbar, and kappa_hat > 0 on [sigma0, inf)  (sign of s_hat).

Sources that are decided by neither test by tau_max are "within the shift of the boundary".
The single-atom retention rule is checked with Proposition S6' (one inequality per atom).

All integrations are floating point (scipy LSODA); see the GAP list in the proof file.
Outputs: results/paperA_proofs_20261203/handoff_bound/ (new directory; nothing is overwritten).

    /mnt/data/khoitm8/envs/bench/bin/python -m scripts.theory.paperA_handoff_bound [--limit N]
"""
from __future__ import annotations

import argparse
import glob
import json
import math
import multiprocessing as mp
import pathlib
import time
from collections import Counter, defaultdict

import numpy as np
from scipy.integrate import solve_ivp

from scripts.theory.paperA_cifar_instance import load

OUT = pathlib.Path("results/paperA_proofs_20261203/handoff_bound")
SEL = pathlib.Path("results/cifar_composition_exact_20261105")
RND = pathlib.Path("results/cifar_composition_random_20261108")
GROUPS = {"selected": SEL / "main", "random": RND / "random",
          "handoff": SEL / "handoff1e-9", "rtol": SEL / "rtol1e-8",
          "handoff_large": RND / "handoff1e-9_large", "rtol_large": RND / "rtol1e-8_large"}
REPLAY = pathlib.Path("results/cifar_composition_replay")
SMAX, HS = 40.0, 2e-3          # s-grid for the cell tables
F2C = 4 / (3 * math.sqrt(3))   # sup |d/ds sech^2|
THETA_SCALE = [1.0]            # robustness study: pretend the off-pair odds at handoff were larger
EPS0 = [0.0]                   # envelope start (Delta, Rbar) = (eps0, theta + eps0), Proposition S6 after the audit


def F(s, w, B):
    return (1 + w) / 2 * (np.tanh(s + B) + np.tanh(s - B)) - w * np.tanh(s)


def Fp(s, w, B):
    c = lambda u: 1 / np.cosh(np.minimum(np.abs(u), 350)) ** 2
    return (1 + w) / 2 * (c(s + B) + c(s - B)) - w * c(s)


class PairW:
    """Tables for one pair and one guidance strength."""

    def __init__(self, geo, w, B, tol):
        self.w, self.B, self.r = w, B, geo["r"]
        A, al = geo["A"], geo["alpha"]
        self.amax, self.rmax = geo["alpha_max"], geo["rho_max"]
        self.Kc = (1 + w) * math.exp(2 * B) + w
        self.theta = THETA_SCALE[0] * tol / (1 - tol)
        self.Fpmax = 1 + 2 * w                    # sup|F'| (sech^2 <= 1)
        self.F2 = F2C * (1 + 2 * w)               # sup|F''|
        self.su = math.acosh(math.sqrt(w * math.sinh(B) ** 2)) if w * math.sinh(B) ** 2 > 1 else 0.0
        # h(Fv) = min_l (A_l - Fv alpha_l): concave in Fv; tabulate on a grid that covers range(F)
        ext = (1 + 2 * w) * 1.02 + 0.01
        self.Fg = np.linspace(-ext, ext, 8001)
        hg = np.empty_like(self.Fg)
        for k in range(0, len(self.Fg), 500):
            hg[k:k + 500] = (A[None, :] - self.Fg[k:k + 500, None] * al[None, :]).min(1)
        self.hg = hg
        self.hcell = np.minimum(hg[:-1], hg[1:])  # concavity: lower bound of h on each F-cell
        # s-cells on [-SMAX, SMAX]
        sg = np.arange(-SMAX, SMAX + HS / 2, HS)
        Fs = F(sg, w, B)
        pad = self.Fpmax * HS / 2
        Flo = np.minimum(Fs[:-1], Fs[1:]) - pad
        Fhi = np.maximum(Fs[:-1], Fs[1:]) + pad
        th = np.tanh(sg)
        tlo, thi = th[:-1], th[1:]
        prod = np.minimum.reduce([Flo * tlo, Flo * thi, Fhi * tlo, Fhi * thi])
        self.sg = sg
        self.gcell = np.minimum(self.h_lb(Flo), self.h_lb(Fhi)) + prod   # lower bound of g on cell
        self.Fcell = Flo
        # tails |s| >= SMAX: F in [F(SMAX), 1], tanh in [tanh SMAX, 1] (F increasing there, checked)
        # analytically F' > 0 and 1 - F = O(e^{-2 SMAX}) on [SMAX, inf); in floats F(SMAX) rounds to 1
        f40, t40 = min(float(F(SMAX, w, B)), 1.0) - 1e-12, math.tanh(SMAX) - 1e-15
        self.g_tail_pos = min(self.h_lb(np.array([f40]))[0], self.h_lb(np.array([1.0]))[0]) + min(f40 * t40, 1.0)
        self.g_tail_neg = min(self.h_lb(np.array([-f40]))[0], self.h_lb(np.array([-1.0]))[0]) + min(f40 * t40, 1.0)
        self.F_tail = f40
        self.Lg = (self.amax + 1) * (1 + 2 * w) + (1 + 2 * w)

    def h_lb(self, Fv):
        Fv = np.asarray(Fv, dtype=float)
        k = np.clip(np.searchsorted(self.Fg, Fv) - 1, 0, len(self.hcell) - 1)
        out = self.hcell[k].copy()
        out[(Fv < self.Fg[0]) | (Fv > self.Fg[-1])] = -np.inf   # outside the table: no bound
        return out

    def kappa_hat(self, s, Delta, Rbar):
        """Lower bound of min_l kappa_l / r^2 for s' in [s - Delta, s + Delta]."""
        f = float(F(s, self.w, self.B))
        df = self.Fpmax * Delta
        th = math.tanh(s)
        flo, fhi = f - df, f + df
        tlo, thi = th - Delta, th + Delta
        prod = min(flo * tlo, flo * thi, fhi * tlo, fhi * thi)
        return float(min(self.h_lb([flo])[0], self.h_lb([fhi])[0]) + prod) - self.Kc * (self.rmax + 1) ** 2 * Rbar

    def cells(self, lo, hi):
        """Index range of s-cells meeting [lo, hi] (clipped to the grid)."""
        a = int(np.clip(math.floor((lo + SMAX) / HS), 0, len(self.gcell) - 1))
        b = int(np.clip(math.floor((hi + SMAX) / HS), 0, len(self.gcell) - 1))
        return a, b + 1

    def g_min(self, lo, hi):
        a, b = self.cells(lo, hi)
        m = float(self.gcell[a:b].min())
        if hi > SMAX:
            m = min(m, self.g_tail_pos)
        if lo < -SMAX:
            m = min(m, self.g_tail_neg)
        return m

    def F_min_from(self, sigma0):
        """Lower bound of inf_{s >= sigma0} F(s) (sigma0 >= 0)."""
        a, _ = self.cells(sigma0, SMAX)
        return float(min(self.Fcell[a:].min(), self.F_tail))


class _Abort(Exception):
    pass


def certify(pw: PairW, tau_h, q, tau_max=12.0):
    """Return dict with certified class ('mid', '+', '-', or 'undecided') and diagnostics."""
    r, w, B = pw.r, pw.w, pw.B
    r2 = r * r
    th = pw.theta
    beta_h = -math.expm1(-tau_h) * math.exp(2 * tau_h)
    s0 = r * beta_h * q
    sup = pw.su > 0

    def rhs(tau, y):
        s, Dt, ell = y
        t = -math.expm1(-tau)
        beta = t * math.exp(2 * tau)
        Delta = th * max(Dt, 0.0)
        Rbar = th * math.exp(ell)
        slope = float(Fp(s, w, B)) + pw.F2 * Delta
        ds = s / t + r2 * beta * float(F(s, w, B))
        dDt = (1 / t + r2 * beta * slope) * Dt + r2 * beta * pw.Kc * (pw.amax + 1) * math.exp(ell)
        kh = pw.kappa_hat(s, Delta, Rbar)
        if not math.isfinite(kh) or Delta > 1.0 or Rbar > 0.5:
            raise _Abort()                # the comparison bound is no longer informative
        dell = -r2 * beta * kh
        return [ds, dDt, dell]

    def decide(tau, y):
        s, Dt, ell = y
        t = -math.expm1(-tau)
        beta = t * math.exp(2 * tau)
        Delta = th * max(Dt, 0.0)
        Rbar = th * math.exp(ell)
        if Rbar > 0.5:
            return "fail", Delta, Rbar
        thrK = pw.Kc * (pw.rmax + 1) ** 2 * Rbar
        D = r2 * beta * pw.Kc * (pw.amax + 1) * Rbar
        a = abs(s) + Delta
        if sup and a < pw.su:
            if a / t + r2 * beta * float(F(a, w, B)) + D < 0 and pw.g_min(-a, a) > thrK:
                return "mid", Delta, Rbar
        sig0 = abs(s) - Delta
        lim = pw.su if sup else 0.0
        if sig0 > lim:
            sgn = 1.0 if s > 0 else -1.0
            fmin = pw.F_min_from(sig0)
            gm = pw.g_min(sig0, 1e9) if sgn > 0 else pw.g_min(-1e9, -sig0)
            if fmin > pw.Kc * (pw.amax + 1) * Rbar and gm > thrK:
                return ("+" if sgn > 0 else "-"), Delta, Rbar
        return None, Delta, Rbar

    y = [s0, EPS0[0] / th, math.log1p(EPS0[0] / th)]   # Delta = th*Dt, Rbar = th*exp(ell)
    tau = tau_h
    res = decide(tau, y)
    nseg = 0
    while res[0] is None and tau < tau_max and nseg < 4000:
        t = -math.expm1(-tau)
        beta = t * math.exp(2 * tau)
        dtau = min(0.05, 0.25 / (r2 * beta * (1 + 2 * w)) + 1e-4)
        try:
            sol = solve_ivp(rhs, (tau, tau + dtau), y, method="LSODA", rtol=1e-10,
                            atol=[1e-12 * max(1.0, abs(y[0])), 1e-9, 1e-10])
        except _Abort:
            return {"cls": "undecided", "s_h": s0, "tau_dec": tau, "Delta_dec": th * max(y[1], 0),
                    "Rbar_dec": th * math.exp(y[2]), "s_dec": y[0], "segments": nseg, "abort": True}
        if not sol.success:
            return {"cls": "solver_fail", "s_h": s0}
        tau, y = sol.t[-1], list(sol.y[:, -1])
        nseg += 1
        res = decide(tau, y)
    cls = res[0] if res[0] in ("mid", "+", "-") else "undecided"
    return {"cls": cls, "s_h": s0, "tau_dec": tau, "Delta_dec": res[1], "Rbar_dec": res[2],
            "s_dec": y[0], "segments": nseg}


def pair_geometry(X, i, j):
    z = (X[i] + X[j]) / 2
    r = float(np.linalg.norm(X[i] - X[j]) / 2)
    e = (X[i] - X[j]) / (2 * r)
    o = np.ones(len(X), bool); o[[i, j]] = False
    Dm = X[o] - z
    rho = np.linalg.norm(Dm, axis=1) / r
    al = Dm @ e / r
    return {"r": r, "A": (rho ** 2 - 1) / 2, "alpha": al, "alpha_max": float(np.abs(al).max()),
            "rho_max": float(rho.max()), "rho_min": float(rho.min())}


_G = {}


def _work(task):
    tid, g, key, ratio, w, B, tol, rows = task
    pw = PairW(_G[key], w, B, tol)
    out = []
    for (idx, tau_h, q, replay_cls) in rows:
        c = certify(pw, tau_h, q)
        c.update({"idx": idx, "tau_h": tau_h, "q": q, "replay": replay_cls,
                  "group": g, "pair": key, "ratio": ratio})
        out.append(c)
    return tid, pw.su, out


def single_atom_margins(X, ws, tol):
    """Proposition S6': (1+2w) theta Dmax(l) < dmin(l)/2 for every atom l."""
    G = X @ X.T
    n2 = np.diag(G)
    D2 = np.maximum(n2[:, None] + n2[None, :] - 2 * G, 0)
    np.fill_diagonal(D2, np.inf)
    dmin = np.sqrt(D2.min(1))
    np.fill_diagonal(D2, 0)
    dmax = np.sqrt(D2.max(1))
    th = tol / (1 - tol)
    return {f"{w:.6g}": float(((1 + 2 * w) * th * dmax / (dmin / 2)).max()) for w in ws}, \
        float(dmin.min()), float(dmax.max())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0, help="max handoffs per (pair, ratio) for a smoke test")
    ap.add_argument("--groups", nargs="+", default=list(GROUPS))
    ap.add_argument("--procs", type=int, default=48)
    ap.add_argument("--theta-scale", type=float, default=1.0)
    ap.add_argument("--eps0", type=float, default=0.0,
                    help="start the comparison envelope at (eps0, theta + eps0) instead of (0, theta)")
    args = ap.parse_args()
    global OUT
    THETA_SCALE[0] = args.theta_scale
    EPS0[0] = args.eps0
    if args.theta_scale != 1.0:
        OUT = OUT.parent / f"handoff_bound_thetax{args.theta_scale:g}"
    if args.eps0 > 0:
        OUT = OUT.parent / f"{OUT.name}_eps0_{args.eps0:g}"
    OUT.mkdir(parents=True, exist_ok=True)
    X, _ = load()
    tasks = []
    allw = set()
    for g in args.groups:
        replay = json.loads((REPLAY / f"{g}.json").read_text())
        for f in sorted(glob.glob(str(GROUPS[g] / "pair_*.json"))):
            d = json.loads(pathlib.Path(f).read_text())
            i, j = d["pair"]
            key = f"{i}/{j}"
            if key not in _G:
                _G[key] = pair_geometry(X, i, j)
                assert abs(_G[key]["r"] - d["r"]) < 1e-9
            for row in d["rows"]:
                rows = []
                rc = replay[key][str(float(row["ratio"]))]["classes"]
                for idx, h in enumerate(row["handoff"]):
                    if h is None:
                        continue
                    lab = rc[idx]
                    rcls = "mid" if lab == "mid" else ("+" if lab == f"atom:{i}" else ("-" if lab == f"atom:{j}" else lab))
                    rows.append((idx, h["tau_handoff"], h["q"], rcls))
                if args.limit:
                    rows = rows[:args.limit]
                allw.add(row["w"])
                tasks.append((len(tasks), g, key, row["ratio"], row["w"], d["B"], d["handoff"], rows))
    print(f"{len(tasks)} (group, pair, ratio) tasks, {sum(len(t[7]) for t in tasks)} handoffs", flush=True)
    start = time.time()
    done = {}
    with mp.get_context("fork").Pool(args.procs) as pool:
        for n, (tid, su, out) in enumerate(pool.imap_unordered(_work, tasks, chunksize=1)):
            done[tid] = (su, out)
            if n % 20 == 0:
                print(f"  {n}/{len(tasks)} done, {time.time() - start:.0f}s", flush=True)
    summary, per_source = {}, []
    for t in tasks:
        tid, g, key, ratio = t[:4]
        su, out = done[tid]
        cnt = Counter()
        dmax = 0.0
        for o in out:
            per_source.append(o)
            cnt[o["cls"]] += 1
            if o["cls"] in ("mid", "+", "-"):
                cnt["certified"] += 1
                cnt["certified_agree" if o["cls"] == o["replay"] else "certified_DISAGREE"] += 1
                dmax = max(dmax, o["Delta_dec"])
        summary.setdefault(g, {}).setdefault(key, {})[str(ratio)] = {
            "handoffs": len(out), **dict(cnt), "max_Delta_at_decision": dmax, "s_u": su}
    tot = Counter()
    for g in summary:
        for key in summary[g]:
            for ratio, v in summary[g][key].items():
                for k_, v_ in v.items():
                    if isinstance(v_, int):
                        tot[(g, k_)] += v_
    single, dmin_all, dmax_all = single_atom_margins(X, sorted(allw), 1e-9)
    report = {"totals": {f"{g}:{k}": v for (g, k), v in sorted(tot.items())},
              "max_Delta_at_decision_overall": max((o["Delta_dec"] for o in per_source if o["cls"] in ("mid", "+", "-")), default=0.0),
              "single_atom_retention_worst_ratio_tol1e-9": single,
              "single_atom_note": "ratio (1+2w) theta Dmax(l)/(dmin(l)/2) maximised over atoms l; < 1 proves the rule (Prop. S6')",
              "per_pair": summary, "seconds": time.time() - start}
    (OUT / "summary.json").write_text(json.dumps(report, indent=1))
    keys = ["group", "pair", "ratio", "idx", "tau_h", "q", "s_h", "replay", "cls", "tau_dec", "Delta_dec", "Rbar_dec", "s_dec", "segments"]
    with open(OUT / "per_source.csv", "w") as f:
        f.write(",".join(keys) + "\n")
        for o in per_source:
            f.write(",".join(str(o.get(k, "")) for k in keys) + "\n")
    print(json.dumps(report["totals"], indent=1))
    print("max Delta at decision", report["max_Delta_at_decision_overall"])
    print("single-atom ratios", single)


if __name__ == "__main__":
    main()
