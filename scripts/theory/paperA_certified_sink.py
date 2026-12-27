"""Certified balls around the sinks of the spectral check, by interval arithmetic, and a trapping test per source.

See Theorem thm:spectral(a); the configurations are those of Table tab:spectral.

All these configurations have every atom on the unit sphere around z = 0 (S = A), so the
blown-up profile equation is exact (no off-tie remainder):  dx/dtau = M(beta x) - x  for all t,
equivalently d xi/d tilde-tau = M(xi) + kappa xi with kappa = eps^2/t^2 = 1/(t beta).

Interval part (mpmath.iv, outward rounding):
  (1) Gamma(0) = D M(0) is certified negative definite with margin lam_t by an interval
      Cholesky factorisation of -(Gamma(0) + lam_t I).
  (2) Lipschitz bound  ||Gamma(xi) - Gamma(0)|| <= C |xi|,  C = 2 sum_k |c_k|  (atoms on the unit
      sphere; Lemma S5.1 of the proof file), so  lambda_max Gamma(xi) <= -lam_t + C|xi|.
  (3) d = 2 only: a cover of the disc |xi| <= rho by boxes on which Gamma(box) + lam1 I < 0 is
      certified by interval Cholesky (larger certified balls than (2)).
  (4) Certified lower bound of the basin probability (Proposition S5.3): every source with
      |x0| < rho sqrt(e lam1) converges to z, so  Pr(X_1 = z) >= P(|N(0,I_d)|^2 < e lam1 rho^2).

A-posteriori part (floating point, same sources/seed/protocol as spectral_criterion_check.py):
  a source is counted as certified-trapped at fast time u when its computed profile satisfies
  |xi| <= rho(kappa(u)) / 2 with the certified rho of (2)/(3) for the current kappa, and the
  run is repeated at a tighter tolerance to check that the two computed states differ by less than
  rho/2 (the integration itself is not interval-verified: GAP, see proof file).

Outputs: results/theory_spectral_20261206/certified_sink/summary.json (since 2026-12-06 with the atoms of
simplex_fixed, the orientation of Table tab:spectral; the 2026-12-03 run used the build-dependent simplex())

    /mnt/data/khoitm8/envs/bench/bin/python -m scripts.theory.paperA_certified_sink
"""
from __future__ import annotations

import json
import math
import pathlib
import time

import mpmath
import numpy as np
from mpmath import iv
from scipy.integrate import solve_ivp

from scripts.theory.spectral_criterion_check import Field, product_config, simplex_fixed, vertex_priors

OUT = pathlib.Path("results/theory_spectral_20261206/certified_sink")   # 2026-12-03 run: paperA_proofs_20261203/certified_sink
U_CHECK = (1e1, 1e2, 1e3, 1e4)
T0 = 0.5
iv.prec = 80


# ----------------------------------------------------------------------------------------------
# interval linear algebra
def iv_cholesky_pd(Mi):
    """True if interval Cholesky of the symmetric interval matrix Mi succeeds with positive pivots,
    which proves that every symmetric matrix in Mi is positive definite."""
    n = len(Mi)
    L = [[iv.mpf(0)] * n for _ in range(n)]
    for j in range(n):
        dj = Mi[j][j] - sum((L[j][k] ** 2 for k in range(j)), iv.mpf(0))
        if not dj.a > 0:
            return False
        L[j][j] = iv.sqrt(dj)
        for i in range(j + 1, n):
            L[i][j] = (Mi[i][j] - sum((L[i][k] * L[j][k] for k in range(j)), iv.mpf(0))) / L[j][j]
    return True


def iv_gamma(atoms, priors_logw, coefs, box):
    """Interval enclosure of Gamma(xi) = sum_k c_k Cov_{pi_k(xi)}(a) for xi in box (list of iv)."""
    A = atoms if isinstance(atoms, list) else [[iv.mpf(float(v)) for v in row] for row in atoms]
    N, d = len(A), len(A[0])
    G = [[iv.mpf(0)] * d for _ in range(d)]
    for c, lw in zip(coefs, priors_logw):
        # q_j = 1 / sum_i exp(lw_i - lw_j + <xi, a_i - a_j>)
        q = []
        for j in range(N):
            s = iv.mpf(0)
            for i in range(N):
                ex = lw[i] - lw[j]
                for m in range(d):
                    ex = ex + box[m] * (A[i][m] - A[j][m])
                s = s + iv.exp(ex)
            q.append(1 / s)
        mean = [sum((q[j] * A[j][m] for j in range(N)), iv.mpf(0)) for m in range(d)]
        for m in range(d):
            for n in range(m, d):
                cov = sum((q[j] * (A[j][m] - mean[m]) * (A[j][n] - mean[n]) for j in range(N)), iv.mpf(0))
                G[m][n] = G[m][n] + c * cov
    for m in range(d):
        for n in range(m):
            G[m][n] = G[n][m]
    return G


def iv_M0(atoms, priors_logw, coefs):
    N, d = len(atoms), len(atoms[0])
    out = [iv.mpf(0)] * d
    for c, lw in zip(coefs, priors_logw):
        Z = sum((iv.exp(l) for l in lw), iv.mpf(0))
        for m in range(d):
            out[m] = out[m] + c * sum((iv.exp(lw[j]) * atoms[j][m] for j in range(N)), iv.mpf(0)) / Z
    return out


def certify_neg_def(G, lam):
    d = len(G)
    Mi = [[-(G[m][n] + (iv.mpf(lam) if m == n else 0)) for n in range(d)] for m in range(d)]
    return iv_cholesky_pd(Mi)


# ----------------------------------------------------------------------------------------------
def iv_simplex(n):
    """Exact regular simplex (interval enclosure): vertex i = sqrt(n/(n-1)) (h_k)_i over the Helmert
    basis h_k = (1,..,1,-k,0,..)/sqrt(k(k+1)) of the hyperplane 1^perp, k = 1..n-1."""
    sc = iv.sqrt(iv.mpf(n) / (n - 1))
    out = []
    for i in range(n):
        row = []
        for k in range(1, n):
            hk = (1 if i < k else (-k if i == k else 0))
            row.append(sc * hk / iv.sqrt(iv.mpf(k * (k + 1))))
        out.append(row)
    return out


def iv_product(half):
    import itertools
    nrm = iv.sqrt(sum((iv.mpf(h) ** 2 for h in half), iv.mpf(0)))
    return [[iv.mpf(sg * h) / nrm for sg, h in zip(signs, half)]
            for signs in itertools.product((-1.0, 1.0), repeat=len(half))]


def config_list():
    B = 2.0
    out = []
    for name, n_v, n_src in (("tri2", 3, 2048), ("simplex8", 9, 2048)):
        atoms = simplex_fixed(n_v)                # = iv_simplex below (2026-12-06)
        m = (math.exp(B) - 1) / (math.exp(B) + n_v - 1)
        wc = (1 - m * m) / (m * m)
        # interval log-weights of the vertex priors (unnormalised: e^B on the favoured vertex)
        for ratio in (0.5, 0.9, 1.1, 2.0, 5.0):
            w = ratio * wc
            lw_cond = [[iv.mpf(B) if j == k else iv.mpf(0) for j in range(n_v)] for k in range(n_v)]
            lw = lw_cond + [[iv.mpf(0)] * n_v]
            coefs = [iv.mpf(1 + w) / n_v] * n_v + [iv.mpf(-w)]
            out.append({"name": name, "label": f"{ratio:g} w_c", "w": w, "atoms": atoms, "iv_atoms": iv_simplex(n_v),
                        "lw": lw, "coefs": coefs,
                        "field": Field(atoms, vertex_priors(n_v, B), w), "n_src": n_src,
                        "abs_coef": 1 + 2 * w})
    for name, half, Bv, n_src in (("rect2", np.array([2.0, 1.0]), np.array([2.0, 0.5]), 2048),
                                  ("cube8", np.array([2.0] * 4 + [1.0] * 4), np.array([2.0] * 4 + [0.5] * 4), 512)):
        atoms, logp, scale = product_config(half, Bv)
        import itertools
        signs = np.array(list(itertools.product((-1.0, 1.0), repeat=len(half))))
        for w in (1.0, 5.0):
            lw = [[iv.mpf(float(sg @ Bv)) for sg in signs], [iv.mpf(float(-(sg @ Bv))) for sg in signs],
                  [iv.mpf(0)] * len(atoms)]
            coefs = [iv.mpf(1 + w) / 2, iv.mpf(1 + w) / 2, iv.mpf(-w)]
            out.append({"name": name, "label": f"w={w:g}", "w": w, "atoms": atoms, "iv_atoms": iv_product(half),
                        "lw": lw, "coefs": coefs,
                        "field": Field(atoms, logp, w), "n_src": n_src, "abs_coef": 1 + 2 * w})
    return out


def run_states(field, n_src, seed, rtol, atol):
    """Copy of spectral_criterion_check.run with configurable tolerances; returns xi and tau at U_CHECK."""
    d = field.atoms.shape[1]
    rng = np.random.default_rng(seed)
    x = rng.standard_normal((n_src, d))
    x0 = x.copy()
    tau0 = -math.log(1 - T0)
    n1 = 2000
    h = tau0 / n1

    def f1(x, tau):
        t = 1 - math.exp(-tau)
        beta = t / (1 - t) ** 2
        return field.M(beta * x) - x
    tau = 0.0
    for _ in range(n1):
        k1 = f1(x, tau); k2 = f1(x + h / 2 * k1, tau + h / 2)
        k3 = f1(x + h / 2 * k2, tau + h / 2); k4 = f1(x + h * k3, tau + h)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        tau += h
    beta0 = T0 / (1 - T0) ** 2
    y0 = np.concatenate([(beta0 * x).ravel(), [tau0]])

    def f2(u, y):
        xi = y[:-1].reshape(n_src, d)
        tau = y[-1]
        t = 1 - math.exp(-tau)
        beta = t / (1 - t) ** 2
        return np.concatenate([(field.M(xi) + xi / (t * beta)).ravel(), [1.0 / beta]])
    sol = solve_ivp(f2, (0.0, U_CHECK[-1]), y0, method="RK45", rtol=rtol, atol=atol, t_eval=U_CHECK)
    assert sol.success
    return x0, [sol.y[:-1, j].reshape(n_src, d) for j in range(len(sol.t))], [float(sol.y[-1, j]) for j in range(len(sol.t))]


def chi2_cdf_lower(u, d):
    """Rigorous lower bound of P(|N(0,I_d)|^2 < u) for even d, without cancellation:
    P = e^{-u/2} sum_{k >= d/2} (u/2)^k / k!  (Poisson tail); all terms are positive, so a truncated
    sum evaluated in interval arithmetic gives a lower bound."""
    v = iv.mpf(u) / 2
    s = sum((v ** k / math.factorial(k) for k in range(d // 2, d // 2 + 60)), iv.mpf(0))
    return mpmath.mpf((iv.exp(-v) * s)._mpi_[0])   # lower endpoint (rounded down)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    t_start = time.time()
    for cfg in config_list():
        atoms, d = cfg["atoms"], cfg["atoms"].shape[1]
        G0f = cfg["field"].H0()
        ev = np.linalg.eigvalsh(G0f)
        row = {"config": cfg["name"], "w": cfg["label"], "d": d, "eig_Gamma0_float": ev.round(6).tolist()}
        ia = cfg["iv_atoms"]
        M0 = iv_M0(ia, cfg["lw"], cfg["coefs"])
        row["M0_encloses_0"] = all((m.a <= 0 <= m.b) for m in M0)
        row["M0_width"] = max(float(m.delta) for m in M0)
        if ev.max() >= 0:
            # not a sink: certify the sign of an eigenvalue only (positive eigenvalue => null basin)
            row["class"] = "not a sink (float)"
            rows.append(row)
            print(row, flush=True)
            continue
        G0 = iv_gamma(ia, cfg["lw"], cfg["coefs"], [iv.mpf(0)] * d)
        nrm = [sum((x ** 2 for x in row), iv.mpf(0)) for row in ia]
        row["atoms_unit_norm_enclosed"] = all(n_.a <= 1 <= n_.b for n_ in nrm)
        lam_t = float(-ev.max()) * (1 - 1e-6)
        ok = certify_neg_def(G0, lam_t)
        row["Gamma0_negdef_certified"] = ok
        row["lam_t"] = lam_t
        C = 2 * cfg["abs_coef"]   # exact atoms on the unit sphere (Lemma S5.1)
        row["C_lipschitz"] = C
        # analytic ball: maximise rho^2 lam1 with lam1 = lam_t - C rho
        rho_an, lam1_an = 2 * lam_t / (3 * C), lam_t / 3
        cert = {"analytic": {"rho": rho_an, "lam1": lam1_an}}
        # 2-D box refinement
        if d == 2 and ok:
            best = None
            for rho in [rho_an * f for f in (1, 2, 4, 8, 16, 32, 64, 128)]:
                for frac in (0.75, 0.5, 0.25):
                    lam1 = lam_t * frac
                    nb = 24
                    hb = 2 * rho / nb
                    good = True
                    for a_ in range(nb):
                        for b_ in range(nb):
                            lo = (-rho + a_ * hb, -rho + b_ * hb)
                            # skip boxes that do not meet the disc
                            cx = min(max(0.0, lo[0]), lo[0] + hb); cy = min(max(0.0, lo[1]), lo[1] + hb)
                            if cx * cx + cy * cy > rho * rho:
                                continue
                            box = [iv.mpf([lo[0], lo[0] + hb]), iv.mpf([lo[1], lo[1] + hb])]
                            if not certify_neg_def(iv_gamma(ia, cfg["lw"], cfg["coefs"], box), lam1):
                                good = False
                                break
                        if not good:
                            break
                    if good and (best is None or rho * rho * lam1 > best["rho"] ** 2 * best["lam1"]):
                        best = {"rho": rho, "lam1": lam1, "boxes_per_side": nb}
            if best:
                cert["boxes"] = best
        row["certificates"] = cert
        # certified lower bound of Pr(X_1 = z) (Proposition S5.3)
        lb = {}
        for k, c in cert.items():
            u = math.e * c["lam1"] * c["rho"] ** 2
            lb[k] = mpmath.nstr(chi2_cdf_lower(u, d), 6) if d % 2 == 0 else None
        row["P_lower_bound"] = lb
        # a-posteriori per-source test on floating-point trajectories
        x0, st1, taus1 = run_states(cfg["field"], cfg["n_src"], 11, 1e-8, 1e-10)
        _, st2, taus2 = run_states(cfg["field"], cfg["n_src"], 11, 1e-10, 1e-12)
        best_c = max(cert.values(), key=lambda c: c["rho"])
        checks = []
        for u, S1, S2, tau in zip(U_CHECK, st1, st2, taus1):
            t = -math.expm1(-tau)
            kappa = math.exp(-2 * tau) / t ** 2
            # radius for this kappa: analytic always; boxes if lam1 > kappa
            rads = [(lam_t - kappa) / C if lam_t > kappa else 0.0]
            if "boxes" in cert and cert["boxes"]["lam1"] > kappa:
                rads.append(cert["boxes"]["rho"])
            rho_k = max(rads)
            n1 = np.linalg.norm(S1, axis=1)
            n2 = np.linalg.norm(S2, axis=1)
            diff = np.linalg.norm(S1 - S2, axis=1)
            trapped = (n1 <= rho_k / 2) & (diff < rho_k / 2)
            checks.append({"u": u, "kappa": kappa, "rho": rho_k, "proxy_|xi|<5": float((n1 < 5).mean()),
                           "certified_trapped": float(trapped.mean()), "n_trapped": int(trapped.sum()),
                           "proxy_not_trapped": int(((n1 < 5) & ~trapped).sum()),
                           "tol_disagree_proxy": int(((n1 < 5) != (n2 < 5)).sum())})
        row["per_source"] = checks
        # sources certified directly by the initial-ball criterion
        row["sources_in_initial_ball"] = int((np.linalg.norm(x0, axis=1) < best_c["rho"] * math.sqrt(math.e * best_c["lam1"])).sum())
        rows.append(row)
        print(json.dumps({k: v for k, v in row.items() if k != "per_source"}), flush=True)
        print("   ", [(c["u"], c["proxy_|xi|<5"], c["certified_trapped"], c["proxy_not_trapped"]) for c in checks],
              f"{time.time() - t_start:.0f}s", flush=True)
    (OUT / "summary.json").write_text(json.dumps(rows, indent=1, default=str))


if __name__ == "__main__":
    main()
