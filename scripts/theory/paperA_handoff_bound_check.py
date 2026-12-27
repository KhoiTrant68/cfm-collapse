"""Sanity check of the post-handoff error bound on small synthetic datasets.

The bound is Proposition S6 in docs/proofs/paperA_open_items_2026-12-03.md.

A pair a_i = (r,0,..), a_j = -a_i plus off-pair atoms at distance >= rho_min r from z = 0,
scalar labels y_i = +l, y_j = -l, other labels random; label priors at y_i and y_j with
bandwidth h such that B = l^2/h^2, and the uniform prior; field (1+w)/2 (m_1 + m_2) - w m_u.
The full field is integrated with DOP853 (rtol 1e-13). At the first time the three posteriors
give the pair mass > 1 - tol (tol LARGE, 1e-2 .. 1e-4, so that the effect is visible), the
reduced variable s_hat and the comparison quantities (Delta, Rbar) of Proposition S6 are started
from the full state. The check: |s_full - s_hat| <= Delta and R^u <= Rbar at every output time
until the decision time of the full trajectory (or tau = tau_end).

    /mnt/data/khoitm8/envs/bench/bin/python -m scripts.theory.paperA_handoff_bound_check
"""
from __future__ import annotations

import json
import math
import pathlib

import numpy as np
from scipy.integrate import solve_ivp

from scripts.theory.paperA_handoff_bound import F, Fp, PairW

OUT = pathlib.Path("results/paperA_proofs_20261203/handoff_bound_check.json")


def make(seed, d=4, N=7, r=1.0, rho_min=1.7, ell=1.0, B=1.0):
    rng = np.random.default_rng(seed)
    A = [np.r_[r, np.zeros(d - 1)], np.r_[-r, np.zeros(d - 1)]]
    while len(A) < N:
        v = rng.standard_normal(d) * 1.5 * r
        if np.linalg.norm(v) >= rho_min * r:
            A.append(v)
    A = np.array(A)
    y = np.r_[ell, -ell, rng.uniform(-2 * ell, 2 * ell, N - 2)]
    h = ell / math.sqrt(B)
    logp = np.stack([-(y - y[0]) ** 2 / (2 * h * h), -(y - y[1]) ** 2 / (2 * h * h), np.zeros(N)])
    return A, logp


def post(A, logp, x, t):
    eps = 1 - t
    lg = logp + (t * (A @ x) - 0.5 * t * t * (A ** 2).sum(1))[None] / eps ** 2
    lg -= lg.max(1, keepdims=True)
    q = np.exp(lg)
    return q / q.sum(1, keepdims=True)


def run_case(seed, w_ratio, tol, B=1.0, tau_end=4.0, x0_scale=0.3):
    A, logp = make(seed, B=B)
    w = w_ratio / math.sinh(B) ** 2
    c = np.array([(1 + w) / 2, (1 + w) / 2, -w])
    r = float(np.linalg.norm(A[0] - A[1]) / 2)
    e = (A[0] - A[1]) / (2 * r)
    rng = np.random.default_rng(1000 + seed)
    x0 = rng.standard_normal(A.shape[1]) * x0_scale

    def rhs(tau, x):
        t = -math.expm1(-tau)
        q = post(A, logp, x, t)
        return c @ (q @ A) - x

    def handoff(tau, x):
        t = -math.expm1(-tau)
        q = post(A, logp, x, t)
        return (1 - (q[:, 0] + q[:, 1]).min()) - tol
    handoff.terminal, handoff.direction = True, -1
    s1 = solve_ivp(rhs, (1e-4, tau_end), x0, method="Radau", rtol=1e-12, atol=1e-14, events=handoff)
    if not s1.t_events[0].size:
        return None
    tau_h, xh = s1.t_events[0][0], s1.y_events[0][0]
    t_h = -math.expm1(-tau_h)
    q_h = float((xh - t_h * 0) @ e)        # z = 0
    Q = post(A, logp, xh, t_h)
    mu = 1 - (Q[:, 0] + Q[:, 1])
    o = np.arange(len(A)) >= 2
    Dm = A[o]
    geo = {"r": r, "A": ((np.linalg.norm(Dm, axis=1) / r) ** 2 - 1) / 2, "alpha": Dm @ e / r,
           "alpha_max": float(np.abs(Dm @ e / r).max()), "rho_max": float((np.linalg.norm(Dm, axis=1) / r).max())}
    pw = PairW(geo, w, B, float(mu[2]))   # theta from the actual unconditional off-pair mass
    r2, th = r * r, pw.theta

    def rhs_cmp(tau, y):
        s, Dt, ell = y
        t = -math.expm1(-tau)
        beta = t * math.exp(2 * tau)
        Delta, Rbar = th * max(Dt, 0), th * math.exp(ell)
        slope = float(Fp(s, w, B)) + pw.F2 * Delta
        return [s / t + r2 * beta * float(F(s, w, B)),
                (1 / t + r2 * beta * slope) * Dt + r2 * beta * pw.Kc * (pw.amax + 1) * math.exp(ell),
                -r2 * beta * max(pw.kappa_hat(s, Delta, Rbar), -1e3)]   # clipping only enlarges Rbar

    def stop(tau, y):                     # stop once the bound is no longer informative
        return min(0.5 - th * max(y[1], 0), 0.5 - th * math.exp(min(y[2], 700)))
    stop.terminal = True
    beta_h = t_h * math.exp(2 * tau_h)
    ts = np.linspace(tau_h, min(tau_end, tau_h + 2.5), 400)[1:]
    s2 = solve_ivp(rhs_cmp, (tau_h, ts[-1]), [r * beta_h * q_h, 0.0, 0.0], method="LSODA",
                   rtol=1e-11, atol=[1e-12, 1e-12, 1e-12], t_eval=ts, events=stop)
    if len(s2.t) == 0:
        return None
    s3 = solve_ivp(rhs, (tau_h, s2.t[-1]), xh, method="Radau", rtol=1e-12, atol=1e-14, t_eval=s2.t)
    worst_s, worst_R, viol = 0.0, 0.0, 0
    rows = []
    for k, tau in enumerate(s2.t):
        t = -math.expm1(-tau)
        beta = t * math.exp(2 * tau)
        x = s3.y[:, k]
        s_full = r * beta * float(x @ e)
        Qk = post(A, logp, x, t)
        Ru = float(Qk[2, 2:].sum() / (Qk[2, 0] + Qk[2, 1]))
        shat, Delta, Rbar = s2.y[0, k], th * s2.y[1, k], th * math.exp(s2.y[2, k])
        if abs(s_full) > 1e6 or beta * 1e-12 * np.abs(x).max() * r > 1e-3 * max(Delta, 1e-300):
            break                                 # full-field s no longer resolved by the solver
        err = abs(s_full - shat)
        if err > Delta * (1 + 1e-6) + 1e-9 or Ru > Rbar * (1 + 1e-6):
            viol += 1
        worst_s = max(worst_s, err / max(Delta, 1e-300))
        if Rbar < 1e-280:                     # both odds underflow: nothing left to compare
            break
        worst_R = max(worst_R, Ru / Rbar)
        rows.append([float(tau), s_full, float(shat), float(Delta), Ru, float(Rbar)])
    return {"seed": seed, "w_ratio": w_ratio, "tol": tol, "tau_h": float(tau_h), "s_h": r * beta_h * q_h,
            "theta": th, "checked_times": len(rows), "violations": viol,
            "max_err_over_Delta": worst_s, "max_Ru_over_Rbar": worst_R,
            "final": rows[-1] if rows else None}


def main():
    out = []
    for seed in range(10):
        for ratio in (0.5, 2.0, 5.0):
            for tol in (1e-2, 1e-4):
                res = run_case(seed, ratio, tol)
                if res is None:
                    continue
                out.append(res)
                print(json.dumps({k: res[k] for k in ("seed", "w_ratio", "tol", "s_h", "checked_times",
                                                      "violations", "max_err_over_Delta", "max_Ru_over_Rbar")}), flush=True)
    tot = sum(o["violations"] for o in out)
    summary = {"cases": len(out), "total_violations": tot,
               "max_err_over_Delta": max(o["max_err_over_Delta"] for o in out),
               "max_Ru_over_Rbar": max(o["max_Ru_over_Rbar"] for o in out), "rows": out}
    OUT.write_text(json.dumps(summary, indent=1))
    print("cases", len(out), "violations", tot, "max err/Delta", summary["max_err_over_Delta"],
          "max Ru/Rbar", summary["max_Ru_over_Rbar"])


if __name__ == "__main__":
    main()
