"""Side check for the note docs/proofs/wc_case_2026-12-04.md (Remark on folds).

Two atoms {-1,1} on the line, two conditional priors (log-odds 2B1, 2B2, weights lam, 1-lam),
unconditional log-odds 2Bu, guidance w:  F(z) = (1+w)[lam tanh(z+B1) + (1-lam) tanh(z+B2)]
- w tanh(z+Bu), and in the time tau the flow is dx/dtau = F(beta x) - x.

At a fold value w_f of w the profile z* is a double root, F(z*) = F'(z*) = 0, a = F''(z*)/2 != 0.
Formal prediction: if a*z* < 0 the profile keeps an open (one-sided) basin at w = w_f, so the
midpoint 0 has positive probability; if a*z* > 0 it does not.  We measure, for increasing
tau_f, the width of the set of x0 whose profile z(tau_f) = beta x(tau_f) lies in
[z* - 1/2 |z*|, z* + 1/2 |z*|] (flows on the line preserve order, so this set is an interval).
"""
import json, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

OUT = "/mnt/data/khoitm8/cfm-collapse/results/paperA_proofs_20261203/wc_case"


def mk(lam, B1, B2, Bu):
    G = lambda z: lam * np.tanh(z + B1) + (1 - lam) * np.tanh(z + B2)
    H = lambda z: np.tanh(z + Bu)
    s2 = lambda u: 1 / np.cosh(u) ** 2
    dG = lambda z: lam * s2(z + B1) + (1 - lam) * s2(z + B2)
    dH = lambda z: s2(z + Bu)
    return G, H, dG, dH


def folds(par):
    G, H, dG, dH = mk(*par)
    W = lambda z: G(z) * dH(z) - dG(z) * H(z)
    zs = np.linspace(-6, 6, 120001)
    v = W(zs)
    out = []
    for i in np.where(np.sign(v[:-1]) * np.sign(v[1:]) < 0)[0]:
        z = brentq(W, zs[i], zs[i + 1], xtol=1e-15)
        w = -G(z) / (G(z) - H(z))
        if w > 0:
            F = lambda s: (1 + w) * G(s) - w * H(s)
            h = 1e-4
            a = (F(z + h) - 2 * F(z) + F(z - h)) / (2 * h * h)
            out.append(dict(zstar=z, w_f=w, a=a, F=F(z),
                            dF=(F(z + h) - F(z - h)) / (2 * h)))
    return out


def width(par, w, zstar, tau_f, tau0=0.0):
    G, H, _, _ = mk(*par)
    F = lambda s: (1 + w) * G(s) - w * H(s)

    def zeta(x0):
        def rhs(tau, x):
            eps = np.exp(-tau); t = 1 - eps; beta = t / eps ** 2
            return [F(beta * x[0]) - x[0]]
        sol = solve_ivp(rhs, (tau0, tau_f), [x0], method="LSODA", rtol=1e-12, atol=1e-15)
        eps = np.exp(-tau_f); t = 1 - eps
        return t / eps ** 2 * sol.y[0, -1]

    lo, hi = -3.0, 3.0
    zl, zh = zeta(lo), zeta(hi)
    d = 0.5 * abs(zstar)
    def bis(pred, a, b):
        for _ in range(70):
            m = 0.5 * (a + b)
            if pred(m): b = m
            else: a = m
        return 0.5 * (a + b)
    xm = bis(lambda x: zeta(x) > zstar, lo, hi)
    xp = bis(lambda x: zeta(x) >= zstar + d, xm, hi)
    xn = bis(lambda x: zeta(x) > zstar - d, lo, xm)
    from scipy.stats import norm
    return dict(tau_f=tau_f, x_minus=xn, x_plus=xp, width=xp - xn,
                prob=float(norm.cdf(xp) - norm.cdf(xn)), zl=zl, zh=zh)


def main():
    res = []
    for par in [(0.6, 2.0, -1.0, 0.3), (0.3, 1.5, -2.0, -0.2), (0.5, 2.5, -0.5, 0.0),
                (0.7819432152802451, 3.3020446182217738, 0.8530862061374389, 1.8359724878719872),
                (0.8388358077296334, -3.5314557215584452, -1.311063515634717, -2.7977642648412875)]:
        for fo in folds(par):
            rec = dict(par=par, **fo, rows=[])
            for tf in [4, 6, 8, 10]:
                rec["rows"].append(width(par, fo["w_f"], fo["zstar"], tf))
            res.append(rec)
            print(json.dumps(rec), flush=True)
    with open(os.path.join(OUT, "critical_fold_profile_check.json"), "w") as fh:
        json.dump(res, fh, indent=1)


if __name__ == "__main__":
    main()
