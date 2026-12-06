"""Numerical sanity check of the reduction of a two-atom training set in R^d to one dimension.

    python -m scripts.theory.two_atom_reduction_check

Claim checked (remark after Theorem thm:composition in the appendix). Two distinct atoms a_1, a_2 in
R^d, labels y^1, y^2 in R^k, Gaussian label kernel of bandwidth h, query at the label midpoint
ybar = (y^1 + y^2)/2 averaged over ybar +- u_0, uniform unconditional prior, guidance w >= 0. With
z = (a_1 + a_2)/2, r = |a_1 - a_2|/2, e = (a_1 - a_2)/(2r), u = x - t z and q = <u, e>:

  (i)   the two averaged priors have log-odds +-2B for a_1 against a_2, B = <u_0, y^1 - y^2>/(2h^2);
  (ii)  the composite field in the time tau = -log(1-t) is du/dtau = -u + r F_w(r beta q) e, with
        beta = t/eps^2 and F_w of eq. (composition-mean) (the profile is zeta = r beta q); hence
  (iii) P_perp u(tau) = eps P_perp x_0 exactly, and q/r solves the one-dimensional equation
        d qt/dtau = F_w(r^2 beta qt) - qt (the equation of Theorem thm:composition with beta
        replaced by r^2 beta; literally that equation when r = 1).

Checks: (a) the log-odds of the averaged priors computed from the kernels against +-2B; (b) the
field identity (ii) at random points (x, t), t up to 1 - 1e-4, in log-sum-exp form; (c) full
d-dimensional trajectories (LSODA) against the one-dimensional equation and against
P_perp u = eps P_perp x_0, up to tau = 6, for random instances in d = 8 (k = 3) with r != 1 and
with r = 1. Nothing here proves anything; it checks the algebra of the remark.

Output: results/paperA_proofs_20261203/two_atom_reduction_check.json
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

OUT = Path("results/paperA_proofs_20261203/two_atom_reduction_check.json")
TAUS = (0.5, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0)


def log_kernel(y, yi, h):
    return -np.sum((y - yi) ** 2) / (2 * h * h)


def make_instance(rng, d, k, r_target=None):
    a1, a2 = rng.normal(size=d), rng.normal(size=d)
    if r_target is not None:  # rescale the pair about its midpoint to half-distance r_target
        zc = (a1 + a2) / 2
        v = (a1 - a2) / 2
        v *= r_target / np.linalg.norm(v)
        a1, a2 = zc + v, zc - v
    y1, y2 = rng.normal(size=k), rng.normal(size=k)
    h = 0.7
    u0 = rng.normal(size=k)
    ybar = (y1 + y2) / 2
    B = float(np.dot(u0, y1 - y2) / (2 * h * h))
    if B < 0:  # orient u_0 so that the "+" query favours a_1
        u0, B = -u0, -B
    # priors of the queries ybar + u0, ybar - u0 (label kernel at each training label) and uniform
    logp = []
    for yq in (ybar + u0, ybar - u0):
        lk = np.array([log_kernel(yq, y1, h), log_kernel(yq, y2, h)])
        logp.append(lk - np.logaddexp(lk[0], lk[1]))
    logp.append(np.log([0.5, 0.5]))
    return dict(A=np.stack([a1, a2]), logp=np.array(logp), B=B, y=(y1, y2), h=h, u0=u0)


def Fw(zeta, w, B):
    return (1 + w) / 2 * (np.tanh(zeta + B) + np.tanh(zeta - B)) - w * np.tanh(zeta)


def full_mbar(x, t, A, logp, coefs):
    """Combined posterior mean sum_k c_k m_{p_k}(x, t) in log-sum-exp form."""
    eps = 1.0 - t
    logits0 = -np.sum((x[None, :] - t * A) ** 2, axis=1) / (2 * eps * eps)
    m = np.zeros_like(x)
    for c, lp in zip(coefs, logp):
        lg = lp + logits0
        q = np.exp(lg - np.logaddexp.reduce(lg))
        m += c * (q @ A)
    return m


def main():
    rng = np.random.default_rng(20261204)
    d, k = 8, 3
    report = {"instances": []}
    for case, r_target in (("random_r", None), ("r_equals_1", 1.0)):
        inst = make_instance(rng, d, k, r_target)
        A, logp, B = inst["A"], inst["logp"], inst["B"]
        z = A.mean(0)
        r = float(np.linalg.norm(A[0] - A[1]) / 2)
        e = (A[0] - A[1]) / (2 * r)
        P = np.eye(d) - np.outer(e, e)
        wc = 1 / math.sinh(B) ** 2
        rec = {"case": case, "d": d, "k": k, "r": r, "B": B, "w_c": wc,
               "|z|": float(np.linalg.norm(z))}
        # (a) prior log-odds
        rec["prior_logodds_error"] = float(max(abs((logp[0][0] - logp[0][1]) - 2 * B),
                                               abs((logp[1][0] - logp[1][1]) + 2 * B)))
        for wfac in (0.5, 1.1, 2.0, 5.0):
            w = wfac * wc
            coefs = ((1 + w) / 2, (1 + w) / 2, -w)
            # (b) field identity at random points
            worst = 0.0
            for _ in range(400):
                # t up to 1 - 1e-4: closer to 1, x itself (|x| ~ 4) no longer resolves the
                # displacement q ~ 1/beta in float64, and both sides are rounding noise.
                t = float(rng.choice([rng.uniform(0, 0.99), 1 - 10 ** rng.uniform(-4, -2)]))
                beta = t / (1 - t) ** 2
                x = t * z + rng.normal(size=d) * rng.choice([1.0, 1e-3 / beta, 1.0 / beta])
                u = x - t * z
                q = float(u @ e)
                lhs = full_mbar(x, t, A, logp, coefs) - x - (1 - t) * z  # du/dtau
                rhs = -u + r * Fw(r * beta * q, w, B) * e  # zeta = r beta q = r^2 beta (q/r)
                worst = max(worst, float(np.linalg.norm(lhs - rhs) / (1 + np.linalg.norm(rhs))))
            # (c) trajectories
            X0 = rng.normal(size=(12, d))
            dev_perp = dev_q = 0.0
            for x0 in X0:
                def f_full(tau, x):
                    t = -math.expm1(-tau)
                    return full_mbar(x, t, A, logp, coefs) - x

                def f_1d(tau, s):
                    t = -math.expm1(-tau)
                    beta = t * math.exp(2 * tau)
                    return Fw(r * r * beta * s, w, B) - s

                sf = solve_ivp(f_full, (0, TAUS[-1]), x0, method="LSODA", t_eval=TAUS,
                               rtol=1e-11, atol=1e-13)
                s1 = solve_ivp(f_1d, (0, TAUS[-1]), [float(x0 @ e) / r], method="LSODA",
                               t_eval=TAUS, rtol=1e-11, atol=1e-13)
                for j, tau in enumerate(TAUS):
                    t = -math.expm1(-tau)
                    eps = math.exp(-tau)
                    u = sf.y[:, j] - t * z
                    dev_perp = max(dev_perp, float(np.linalg.norm(P @ u - eps * (P @ x0))))
                    dev_q = max(dev_q, abs(float(u @ e) / r - s1.y[0, j]))
            rec[f"w={wfac}w_c"] = {"field_identity_max_rel_err": worst,
                                   "max_|P_perp u - eps P_perp x0|": dev_perp,
                                   "max_|q/r - qt_1d|": dev_q}
        report["instances"].append(rec)
        print(json.dumps(rec, indent=1))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=1))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
