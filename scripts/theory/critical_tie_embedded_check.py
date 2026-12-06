"""Critical guidance at a two-atom tie embedded in a larger training set.

Numerical checks for the note docs/proofs/wc_case_2026-12-04.md.

(1) Monotonicity: at w = w_c = 1/sinh(B)^2 the tie profile function
    F(s) = (1+w)/2 [tanh(s+B) + tanh(s-B)] - w tanh(s)
    has F' >= 0 on R, and F(s) >= kappa*min(s^3, 1) on s >= 0 for w <= w_c.
(2) Width of the undecided set: on a segment of states x = c_perp*e_perp + lam*e at time
    tau_s, the set {lam : |s(tau_f)| < 1} (s = r*beta*<x - t z, e>) is located by bisection
    for increasing tau_f.  At w = w_c it must shrink to a point (zero probability), above
    w_c it must keep a positive width (open basin).  Compared with the isolated two-atom set.
(3) Separatrix slope: the centre lam0(c_perp) of the undecided set, as a function of the
    normal offset, is a Lipschitz graph with small constant once tau_s is large.

Exact field: dx/dtau = mbar(x,t) - x, t = 1 - exp(-tau), beta = t/eps^2.
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import json, sys, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import logsumexp
from multiprocessing import Pool

OUT = "/mnt/data/khoitm8/cfm-collapse/results/paperA_proofs_20261203/wc_case"


def Fw(s, B, w):
    return 0.5 * (1 + w) * (np.tanh(s + B) + np.tanh(s - B)) - w * np.tanh(s)


def dFw(s, B, w):
    sech2 = lambda u: 1.0 / np.cosh(u) ** 2
    return 0.5 * (1 + w) * (sech2(s + B) + sech2(s - B)) - w * sech2(s)


def check_monotone():
    out = {}
    s = np.linspace(-12, 12, 480001)
    for B in [0.25, 0.5, 1.0, 2.0, 3.0]:
        wc = 1 / np.sinh(B) ** 2
        d = dFw(s, B, wc)
        sp = s[s >= 0]
        kap = 1 / (np.cosh(2) + np.cosh(2 * B))
        rec = {"w_c": wc, "min_dF": float(d.min()),
               "min_dF_over_s2_small": float((d[np.abs(s) < 0.05] / np.maximum(s[np.abs(s) < 0.05] ** 2, 1e-300))[np.abs(s[np.abs(s) < 0.05]) > 1e-3].min()),
               "predicted_dF_over_s2_at0": 3 / np.cosh(B) ** 2}
        for g in [0.0, -0.5]:
            w = (1 + g) * wc
            r = Fw(sp, B, w) - kap * np.minimum(sp ** 3, 1)
            rec[f"min_F_minus_cubic_w={1+g:.1f}wc"] = float(r.min())
        out[f"B={B}"] = rec
    return out


class Field:
    def __init__(self, A, P, c):
        self.A = np.asarray(A, float)
        self.logP = np.log(np.asarray(P, float))
        self.c = np.asarray(c, float)
        self.half_a2 = 0.5 * (self.A ** 2).sum(1)

    def post(self, x, tau):
        eps = np.exp(-tau); t = 1 - eps; beta = t / eps ** 2
        lg = self.logP + beta * (self.A @ x - t * self.half_a2)[None, :]
        q = np.exp(lg - logsumexp(lg, axis=1, keepdims=True))
        return q, beta

    def rhs(self, tau, x):
        q, _ = self.post(x, tau)
        return self.c @ (q @ self.A) - x

    def jac(self, tau, x):
        q, beta = self.post(x, tau)
        J = -np.eye(len(x))
        for k in range(len(self.c)):
            m = q[k] @ self.A
            C = (self.A * q[k][:, None]).T @ self.A - np.outer(m, m)
            J += beta * self.c[k] * C
        return J


def make_config(full, B, w):
    # pair a_i=(1,0), a_j=(-1,0): z=0, r=1, e=(1,0); labels y_i=1, y_j=-1, kernel h with B=1/h^2
    pair = [[1.0, 0.0], [-1.0, 0.0]]
    others = [[0.3, 2.1], [1.6, 1.9], [-2.4, -1.1], [2.3, -1.7], [-0.8, -2.0]]
    ylab = [1.0, -1.0, 0.3, 2.0, -0.7, 0.9, -1.6]
    A = pair + (others if full else [])
    y = np.array(ylab[:len(A)])
    h2 = 1.0 / B
    Pp = np.exp(-(y - 1.0) ** 2 / (2 * h2)); Pm = np.exp(-(y + 1.0) ** 2 / (2 * h2))
    Pu = np.ones(len(A))
    P = np.stack([Pp / Pp.sum(), Pu / Pu.sum(), Pm / Pm.sum()])
    c = [(1 + w) / 2, -w, (1 + w) / 2]
    return Field(A, P, c)


def s_at(field, x0, tau_s, tau_f):
    sol = solve_ivp(field.rhs, (tau_s, tau_f), x0, method="Radau", jac=field.jac,
                    rtol=1e-12, atol=1e-14)
    x = sol.y[:, -1]
    eps = np.exp(-tau_f); t = 1 - eps; beta = t / eps ** 2
    return beta * x[0]  # r = 1, z = 0, e = (1,0)


def bisect(pred, lo, hi, n=60):
    # pred(lo)=False, pred(hi)=True
    for _ in range(n):
        mid = 0.5 * (lo + hi)
        if pred(mid):
            hi = mid
        else:
            lo = mid
        if hi - lo < 1e-13:
            break
    return 0.5 * (lo + hi)


def undecided_interval(args):
    full, B, wfac, cperp, tau_s, tau_f = args
    w = wfac / np.sinh(B) ** 2
    f = make_config(full, B, w)
    ts = 1 - np.exp(-tau_s)
    x0 = lambda lam: np.array([lam, cperp])  # z = 0 so t_s z = 0
    S = lambda lam: s_at(f, x0(lam), tau_s, tau_f)
    lo, hi = -0.25, 0.25
    slo, shi = S(lo), S(hi)
    if not (slo < -1 and shi > 1):
        return dict(args=list(args), error=f"bad bracket {slo} {shi}")
    lam0 = bisect(lambda l: S(l) > 0, lo, hi)
    lp = bisect(lambda l: S(l) >= 1, lam0, hi)
    lm = bisect(lambda l: S(l) > -1, lo, lam0)
    return dict(full=full, B=B, wfac=wfac, cperp=cperp, tau_s=tau_s, tau_f=tau_f,
                lam0=lam0, lam_minus=lm, lam_plus=lp, width=lp - lm)


def main():
    t0 = time.time()
    res = {"monotone": check_monotone()}
    print(json.dumps(res["monotone"], indent=1), flush=True)
    jobs = []
    B = 1.0
    for full in [True, False]:
        for wfac in [1.0, 1.5, 0.8]:
            for tf in [3, 4, 5, 6, 7, 8]:
                jobs.append((full, B, wfac, 0.0, 1.0, tf))
                if full:
                    jobs.append((full, B, wfac, 0.4, 1.0, tf))
    # separatrix slope at several tau_s (w = w_c, full data), tau_f = 8
    for tau_s in [1.0, 2.0, 3.0]:
        for cp in np.linspace(-0.6, 0.6, 7) * np.exp(-(tau_s - 1.0)):
            jobs.append((True, B, 1.0, float(cp), tau_s, 8))
    rows = []
    with Pool(min(48, len(jobs))) as pool:
        for r in pool.imap_unordered(undecided_interval, jobs):
            rows.append(r)
            print(r, flush=True)
    res["intervals"] = rows
    res["runtime_s"] = time.time() - t0
    with open(os.path.join(OUT, "critical_tie_embedded_check.json"), "w") as fh:
        json.dump(res, fh, indent=1)


if __name__ == "__main__":
    main()
