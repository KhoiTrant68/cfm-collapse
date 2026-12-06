"""Completes the critical-tie check of critical_tie_embedded_check.py by backward integration.

The forward check (results/paperA_proofs_20261203/wc_case/critical_tie_embedded_check_partial.json)
locates the undecided set {lam : |s(tau_f)| < 1} on the segment x(tau_s) = lam e + c_perp e_perp by
bisection on forward Radau solves. At tau_f >= 7 the set is narrower than the forward solves resolve
(c_perp = 0.6, tau_f = 8 gave the bisection floor 5.9e-14), so that run was stopped and archived as
partial (panel item S8 of 2026-12-05).

Here the two ends lam_- and lam_+ are found directly: start at tau_f on the line s = -1 or s = +1,
i.e. x_e = -+1/beta(tau_f), with an unknown normal coordinate y, integrate the exact field backward to
tau_s (LSODA with the analytic Jacobian, rtol 1e-12, atol 1e-15; the
explicit DOP853 of the isolated-pair check is too slow here, the backward problem being stiff along the
directions that expand forward), and solve for the y at which the normal coordinate at tau_s is
c_perp (secant iteration; the normal direction contracts forward, so it expands backward at rate about
1 and the root is well conditioned). The along-tie coordinate at tau_s is then lam_+-. Backward the
unstable along-tie direction contracts, so no precision is lost however thin the set is. The isolated
pair (no further atoms) is the closed-form control: its widths are the archived backward widths.

Same field, data, labels and grid as critical_tie_embedded_check.py (B = 1; w/w_c = 0.8, 1, 1.5;
tau_f = 3..8; c_perp = 0 and 0.4; separatrix slope at tau_s = 1, 2, 3 with tau_f = 8). Every row is
also checked forward where a forward solve can resolve it (width > 1e-9, tau_f <= 6): a forward Radau
solve from lam_+- must end with |s(tau_f)| within 5% of 1 (the forward solve amplifies its own error by
beta(tau_f), which is why the forward check stalled; the backward widths of the isolated pair agree with
the archived DOP853 ones to 1e-6 relative).

    PYTHONPATH=. /mnt/data/khoitm8/envs/bench/bin/python scripts/theory/critical_tie_embedded_backward.py
Output: results/paperA_proofs_20261203/wc_case/critical_tie_embedded_check_backward.json
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import json
import sys
import time
from multiprocessing import Pool

import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from critical_tie_embedded_check import OUT, check_monotone, make_config, s_at  # noqa: E402

RTOL, ATOL = 1e-12, 1e-15
FWD_TOL = 0.05     # the forward solve amplifies its error by beta; at tau_f = 6 it misses |s| = 1 by about 3%


def beta_of(tau):
    eps = np.exp(-tau)
    return (1 - eps) / eps ** 2


def back(field, tau_f, tau_s, x_f):
    sol = solve_ivp(field.rhs, (tau_f, tau_s), x_f, method="LSODA", jac=field.jac, rtol=RTOL, atol=ATOL)
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.y[:, -1], sol.nfev


def end_point(field, sign, cperp, tau_s, tau_f):
    """lam at tau_s of the point that reaches s = sign at tau_f with normal coordinate cperp at tau_s."""
    xe = sign / beta_of(tau_f)
    g = lambda y: back(field, tau_f, tau_s, np.array([xe, y]))
    y0 = cperp * np.exp(-(tau_f - tau_s))
    y1 = y0 + 1e-3 * np.exp(-(tau_f - tau_s)) + 1e-12
    (p0, n0), (p1, n1) = g(y0), g(y1)
    f0, f1 = p0[1] - cperp, p1[1] - cperp
    nfev = n0 + n1
    # the map y -> normal coordinate at tau_s is affine to rounding (slope about e^(tau_f - tau_s)), so the
    # secant step converges in one or two iterations; stop at a residual of 1e-10 or when the step is at
    # rounding level (asking for less than rounding sent the earlier version into runaway steps)
    for it in range(8):
        if f1 == f0 or abs(f1) < 1e-10:
            break
        y2 = y1 - f1 * (y1 - y0) / (f1 - f0)
        p2, n2 = g(y2)
        nfev += n2
        step = abs(y2 - y1)
        y0, f0, y1, f1, p1 = y1, f1, y2, p2[1] - cperp, p2
        if step <= 1e-15 * (1 + abs(y1)):
            break
    return float(p1[0]), float(abs(f1)), it + 1, nfev


def interval(args):
    full, B, wfac, cperp, tau_s, tau_f = args
    w = wfac / np.sinh(B) ** 2
    f = make_config(full, B, w)
    lm, rm, im, nm = end_point(f, -1.0, cperp, tau_s, tau_f)
    lp, rp, ip, n_p = end_point(f, +1.0, cperp, tau_s, tau_f)
    row = dict(full=full, B=B, wfac=wfac, cperp=cperp, tau_s=tau_s, tau_f=tau_f,
               lam_minus=lm, lam_plus=lp, width=lp - lm, lam0=0.5 * (lp + lm),
               normal_residual=max(rm, rp), secant_iters=[im, ip], nfev=nm + n_p)
    if row["width"] > 1e-9 and tau_f <= 6:   # forward cross-check: s(tau_f) from lam_-+ should be -+1
        sm = s_at(f, np.array([lm, cperp]), tau_s, tau_f)
        sp = s_at(f, np.array([lp, cperp]), tau_s, tau_f)
        row["forward_s_at_ends"] = [float(sm), float(sp)]
        row["forward_ok"] = bool(abs(sm + 1) < FWD_TOL and abs(sp - 1) < FWD_TOL)
    else:
        row["forward_ok"] = None     # too thin or too late for a forward Radau solve to resolve
    return row


def main():
    t0 = time.time()
    res = {"script": "scripts/theory/critical_tie_embedded_backward.py",
           "method": "backward LSODA from s(tau_f) = -+1 with a secant solve for the normal coordinate",
           "rtol": RTOL, "atol": ATOL, "monotone": check_monotone()}
    jobs = []
    B = 1.0
    for full in (True, False):
        for wfac in (1.0, 1.5, 0.8):
            for tf in (3, 4, 5, 6, 7, 8):
                jobs.append((full, B, wfac, 0.0, 1.0, tf))
                if full:
                    jobs.append((full, B, wfac, 0.4, 1.0, tf))
    for tau_s in (1.0, 2.0, 3.0):
        for cp in np.linspace(-0.6, 0.6, 7) * np.exp(-(tau_s - 1.0)):
            jobs.append((True, B, 1.0, float(cp), tau_s, 8))
    with Pool(min(48, len(jobs))) as pool:
        rows = list(pool.imap(interval, jobs))
    for r in rows:
        print({k: r[k] for k in ("full", "wfac", "cperp", "tau_s", "tau_f", "width", "forward_ok")}, flush=True)
    res["intervals"] = rows
    # the archived isolated-pair backward widths, for comparison with the full rows
    arch = json.load(open(os.path.join(OUT, "critical_tie_embedded_check_partial.json")))
    res["archived_isolated_pair_backward_widths"] = arch["isolated_pair_backward_widths"]
    res["runtime_s"] = time.time() - t0
    with open(os.path.join(OUT, "critical_tie_embedded_check_backward.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    print("wrote", os.path.join(OUT, "critical_tie_embedded_check_backward.json"))


if __name__ == "__main__":
    main()
