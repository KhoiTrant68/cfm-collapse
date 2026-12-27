"""Certified lower bounds on the probability of the sinks of the spectral check, in interval arithmetic.

Recomputes the certificates of paperA_certified_sink.py with three fixes of rigour:

(1) Box cover (d = 2): the box edges are one array e_0 = -rho < e_1 < ... < e_nb = rho (e_nb set to rho exactly), and
    box (a, b) is [e_a, e_{a+1}] x [e_b, e_{b+1}], so adjacent boxes share their edge exactly and the union of the boxes
    is the square [-rho, rho]^2, which contains the disc |xi| <= rho. A box is skipped only if its closest point to 0 is
    farther than rho, tested in interval arithmetic (skipped only when that is certain).
(2) Analytic ball: rho and lam1 are computed in interval arithmetic from the certified lam_t and the Lipschitz constant
    C of Lemma S5.1; rho is the lower endpoint of 2 lam_t / (3 C) and lam1 the lower endpoint of lam_t - C rho, so that
    lam_max Gamma(xi) <= -lam_t + C |xi| <= -lam1 holds on |xi| <= rho with outward rounding.
(3) Probability bound: u = e * lam1 * rho^2 is evaluated in interval arithmetic and its lower endpoint is used; the
    reported bound is the lower endpoint of the interval Poisson-tail sum, printed rounded down.

The per-source floating-point trajectory checks of paperA_certified_sink.py are not repeated here.

    PYTHONPATH=. python -m scripts.theory.paperA_certified_sink_cert
"""
from __future__ import annotations

import json
import math
import pathlib
import time

import mpmath
import numpy as np
from mpmath import iv

from scripts.theory.paperA_certified_sink import certify_neg_def, config_list, iv_gamma, iv_M0

iv.prec = 80
OUT = pathlib.Path("results/paperA_proofs_20261203/certified_sink")


def lo(x):
    return mpmath.mpf(x.a)


def chi2_cdf_lower_iv(u_iv, d):
    """Lower bound of P(|N(0, I_d)|^2 < u) for even d and every u in u_iv: Poisson-tail form, all terms positive,
    evaluated at the lower endpoint of u (the cdf is increasing in u)."""
    v = iv.mpf(lo(u_iv)) / 2
    s = sum((v ** k / math.factorial(k) for k in range(d // 2, d // 2 + 80)), iv.mpf(0))
    return lo(iv.exp(-v) * s)


def round_down(x, digits=4):
    if x <= 0:
        return 0.0
    e = math.floor(math.log10(x))
    f = 10 ** (digits - 1 - e)
    return math.floor(x * f) / f


def box_cover(ia, cfg, rho, lam1, nb=24):
    edges = [-rho + k * (2 * rho / nb) for k in range(nb)] + [rho]
    edges[0] = -rho
    rr = iv.mpf(rho) ** 2
    for a_ in range(nb):
        for b_ in range(nb):
            bx = [iv.mpf([edges[a_], edges[a_ + 1]]), iv.mpf([edges[b_], edges[b_ + 1]])]
            # closest point of the box to the origin, coordinatewise; skip only if certainly outside the disc
            cl = [iv.mpf(0) if (I.a <= 0 <= I.b) else (I.a if I.a > 0 else I.b) for I in bx]
            dist2 = cl[0] ** 2 + cl[1] ** 2
            if dist2.a > rr.b:
                continue
            if not certify_neg_def(iv_gamma(ia, cfg["lw"], cfg["coefs"], bx), lam1):
                return False
    return True


def main():
    t0 = time.time()
    rows = []
    for cfg in config_list():
        d = cfg["atoms"].shape[1]
        ev = np.linalg.eigvalsh(cfg["field"].H0())
        if ev.max() >= 0:
            continue
        ia = cfg["iv_atoms"]
        M0 = iv_M0(ia, cfg["lw"], cfg["coefs"])
        lam_t = float(-ev.max()) * (1 - 1e-6)
        G0 = iv_gamma(ia, cfg["lw"], cfg["coefs"], [iv.mpf(0)] * d)
        row = {"config": cfg["name"], "w": cfg["label"], "d": d,
               "M0_encloses_0": all(m.a <= 0 <= m.b for m in M0),
               "Gamma0_negdef_certified": bool(certify_neg_def(G0, lam_t)), "lam_t": lam_t}
        C = iv.mpf(2) * iv.mpf(cfg["abs_coef"])
        rho_an = lo(iv.mpf(2) * iv.mpf(lam_t) / (iv.mpf(3) * C))
        lam1_an = lo(iv.mpf(lam_t) - C * iv.mpf(rho_an))
        certs = {"analytic": {"rho": float(rho_an), "lam1": float(lam1_an)}}
        if d == 2 and row["Gamma0_negdef_certified"]:
            best = None
            for f in (1, 2, 4, 8, 16, 32, 64, 128):
                rho = float(rho_an) * f
                for frac in (0.75, 0.5, 0.25):
                    lam1 = lam_t * frac
                    if box_cover(ia, cfg, rho, lam1) and (best is None or rho * rho * lam1 > best["rho"] ** 2 * best["lam1"]):
                        best = {"rho": rho, "lam1": lam1, "boxes_per_side": 24}
            if best:
                certs["boxes"] = best
        row["certificates"] = certs
        if d % 2 == 0:
            row["P_lower_bound"] = {}
            for k, c in certs.items():
                u = iv.e * iv.mpf(c["lam1"]) * iv.mpf(c["rho"]) ** 2
                row["P_lower_bound"][k] = round_down(float(chi2_cdf_lower_iv(u, d)))
        rows.append(row)
        print(json.dumps(row), f"{time.time() - t0:.0f}s", flush=True)
    (OUT / "certificates_v2.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
