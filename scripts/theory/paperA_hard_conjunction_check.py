"""Numerical checks for the hard-conditioning conjunction (paper A, item R5).

Theorem H1 (identifying labels): the field (1+w) sum_k lam_k v_{e_{i_k}} - w v_{p_u} sends EVERY
source to x*_w = prox_{w g}((1+w) z), z = sum_k lam_k a_{i_k}, g(x) = max_j (<x,a_j> - |a_j|^2/2),
with |x_t - x*|^2 <= 4 eps^2 max(|x_0 - x*|, 2 w A)^2 + w A^2 eps + 4 w log(1/p_min) eps^2 log(1/(2 eps))
for t >= 1/2 (A = max_j |a_j|).
Checks: (i) the bound along integrated trajectories; (ii) all endpoints coincide with x*; (iii) the
characterisation x* + w m = (1+w) z, m in conv nn(x*); (iv) the two-atom tie gives x* = z.
Theorem H2 (class labels): explicit 1-D examples with two off-support endpoints and a virtual atom.

    /mnt/data/khoitm8/envs/bench/bin/python -m scripts.theory.paperA_hard_conjunction_check
"""
from __future__ import annotations

import json
import math
import pathlib

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize

OUT = pathlib.Path("results/paperA_proofs_20261203/hard_conjunction_check.json")


def gibbs_mean(x, t, A, logp):
    """Posterior mean of the prior exp(logp) (entries -inf allowed) at (x, t)."""
    eps = 1 - t
    lg = logp + (t * (A @ x) - 0.5 * t * t * (A ** 2).sum(1)) / eps ** 2
    lg = lg - lg.max()
    q = np.exp(lg)
    q /= q.sum()
    return q @ A


def mean_cov(x, t, A, logp):
    eps = 1 - t
    lg = logp + (t * (A @ x) - 0.5 * t * t * (A ** 2).sum(1)) / eps ** 2
    lg = lg - lg.max()
    q = np.exp(lg)
    q /= q.sum()
    m = q @ A
    C = (A * q[:, None]).T @ A - np.outer(m, m)
    return m, C


def integrate(A, terms, x0, tau_end=12.0, t_eval=None):
    """dx/dtau = sum_k c_k m_k(x,t) - x with analytic Jacobian sum_k c_k beta Cov_k - I (Radau)."""
    d = A.shape[1]

    def rhs(tau, x):
        t = -math.expm1(-tau)
        return sum(c * mean_cov(x, t, A, lp)[0] for c, lp in terms) - x

    def jac(tau, x):
        t = -math.expm1(-tau)
        beta = t * math.exp(2 * tau)
        return sum(c * beta * mean_cov(x, t, A, lp)[1] for c, lp in terms) - np.eye(d)
    return solve_ivp(rhs, (0.0, tau_end), x0, method="Radau", jac=jac, rtol=1e-10, atol=1e-12, t_eval=t_eval)


def prox(A, c, w):
    """x* = argmin |x - c|^2/2 + w max_j(<x,a_j> - |a_j|^2/2) via the dual QP on the simplex."""
    if w == 0:
        return c.copy(), None
    N = len(A)
    h = 0.5 * (A ** 2).sum(1)
    fun = lambda th: 0.5 * w * np.sum((th @ A) ** 2) - c @ (th @ A) + th @ h
    jac = lambda th: w * A @ (th @ A) - A @ c + h
    best = None
    for k in range(N + 1):
        th0 = np.full(N, 1.0 / N) if k == N else np.eye(N)[k] * 0.9 + 0.1 / N
        res = minimize(fun, th0, jac=jac, method="SLSQP", bounds=[(0, 1)] * N,
                       constraints=[{"type": "eq", "fun": lambda th: th.sum() - 1, "jac": lambda th: np.ones(N)}],
                       options={"ftol": 1e-15, "maxiter": 1000})
        if best is None or res.fun < best.fun:
            best = res
    th = best.x
    return c - w * th @ A, th


def nn_set(A, x, tol=1e-6):
    d = np.linalg.norm(A - x, axis=1)
    return np.nonzero(d <= d.min() + tol)[0]


def z_in_C(A, z):
    """z in conv nn(z)?  (nonnegative least squares with an appended row of ones)."""
    from scipy.optimize import nnls
    S = nn_set(A, z, 1e-9)
    M = np.vstack([A[S].T, np.ones(len(S))])
    th, res = nnls(M, np.r_[z, 1.0])
    return bool(res < 1e-9)


def check_H1(seed):
    rng = np.random.default_rng(seed)
    d = int(rng.integers(1, 5))
    N = int(rng.integers(2, 8))
    A = rng.standard_normal((N, d)) * 2
    K = int(rng.integers(2, N + 1))
    ids = rng.choice(N, K, replace=False)
    lam = rng.dirichlet(np.ones(K)) if seed % 2 else np.full(K, 1.0 / K)
    z = lam @ A[ids]
    logpu = np.log(rng.dirichlet(np.ones(N)) * 0.5 + 0.5 / N)        # positive unconditional prior
    pmin = float(np.exp(logpu).min())
    Amax = float(np.linalg.norm(A, axis=1).max())
    out = []
    for w in (0.0, 0.3, 1.0, 3.0, 10.0):
        xs, th = prox(A, (1 + w) * z, w)
        # characterisation: m = ((1+w) z - x*)/w lies in conv nn(x*) (checked via the dual weights)
        char_ok = True
        if w > 0:
            S = nn_set(A, xs, 1e-5)
            char_ok = bool(th[np.setdiff1d(np.arange(N), S)].sum() < 1e-6)
        ends, worst = [], 0.0
        for k in range(6):
            x0 = rng.standard_normal(d) * (1 + 2 * k)

            terms = [((1 + w) * lam[k_], np.where(np.arange(N) == ids[k_], 0.0, -np.inf)) for k_ in range(K)]
            terms.append((-w, logpu))
            taus = np.linspace(math.log(2), 12.0, 120)
            s1 = integrate(A, terms, x0, 12.0, taus)
            D0 = max(np.linalg.norm(x0 - xs), 2 * w * Amax)
            for tau, x in zip(s1.t, s1.y.T):
                eps = math.exp(-tau)
                bnd = 4 * eps ** 2 * D0 ** 2 + w * Amax ** 2 * eps + 4 * w * math.log(1 / pmin) * eps ** 2 * math.log(1 / (2 * eps))
                worst = max(worst, np.sum((x - xs) ** 2) / bnd if bnd > 0 else (0.0 if np.sum((x - xs) ** 2) < 1e-20 else np.inf))
            ends.append(s1.y[:, -1])
        ends = np.array(ends)
        out.append({"w": w, "x_star": xs.tolist(), "z": z.tolist(), "x_star_is_z": bool(np.linalg.norm(xs - z) < 1e-6),
                    "z_in_C": z_in_C(A, z),
                    "char_ok": char_ok, "max_endpoint_dist": float(np.linalg.norm(ends - xs, axis=1).max()),
                    "max_sq_err_over_bound": float(worst)})
    return {"seed": seed, "d": d, "N": N, "K": K, "rows": out}


def tie_case(seed):
    """Two-atom tie inside a larger set: z midpoint of a,b with nn(z)={a,b}; expect x* = z for all w."""
    rng = np.random.default_rng(100 + seed)
    d = 3
    a, b = np.array([1.0, 0, 0]), np.array([-1.0, 0, 0])
    others = []
    while len(others) < 5:
        v = rng.standard_normal(d) * 2
        if np.linalg.norm(v) > 1.3:
            others.append(v)
    A = np.vstack([a, b, others]) + np.array([0.7, -0.4, 0.2])          # z not at the origin
    z = (A[0] + A[1]) / 2
    res = []
    for w in (0.0, 0.5, 2.0, 20.0):
        xs, _ = prox(A, (1 + w) * z, w)
        ends = []
        for k in range(8):
            x0 = rng.standard_normal(d) * 3

            n_ = len(A)
            terms = [((1 + w) / 2, np.where(np.arange(n_) == 0, 0.0, -np.inf)),
                     ((1 + w) / 2, np.where(np.arange(n_) == 1, 0.0, -np.inf)),
                     (-w, np.full(n_, -math.log(n_)))]
            s = integrate(A, terms, x0, 12.0)
            ends.append(s.y[:, -1])
        res.append({"w": w, "prox_minus_z": float(np.linalg.norm(xs - z)),
                    "max_endpoint_minus_z": float(np.linalg.norm(np.array(ends) - z, axis=1).max())})
    return res


def class_example(S1, S2, extra, w, x0s, tau_end=12.0):
    """1-D conjunction of two class labels (hard, uniform within class) with unconditional uniform prior."""
    atoms = np.array(sorted(set(S1) | set(S2) | set(extra)), float)[:, None]
    N = len(atoms)
    lp1 = np.where(np.isin(atoms[:, 0], S1), 0.0, -np.inf)
    lp2 = np.where(np.isin(atoms[:, 0], S2), 0.0, -np.inf)
    lpu = np.zeros(N)
    ends = []
    for x0 in x0s:
        s = integrate(atoms, [((1 + w) / 2, lp1), ((1 + w) / 2, lp2), (-w, lpu)], np.array([x0]), tau_end)
        ends.append(float(s.y[0, -1]))
    vals, counts = np.unique(np.round(ends, 4), return_counts=True)
    return {"S1": S1, "S2": S2, "extra": extra, "w": w, "endpoints": dict(zip(map(float, vals), map(int, counts)))}


def main():
    res = {}
    res["H1_random"] = []
    for s_ in range(16):
        res["H1_random"].append(check_H1(s_))
        print("H1 seed", s_, [(r["w"], round(r["max_endpoint_dist"], 6), round(r["max_sq_err_over_bound"], 4)) for r in res["H1_random"][-1]["rows"]], flush=True)
    res["tie"] = [tie_case(s_) for s_ in range(4)]
    print("tie", res["tie"], flush=True)
    x0s = np.linspace(-6, 14, 81)
    res["H2_examples"] = [class_example([0.0, 10.0], [4.0], [], w, x0s) for w in (0.0, 0.5, 2.0)]
    res["H2_examples"] += [class_example([0.0, 6.0], [2.0], [1.4], w, x0s) for w in (0.5,)]
    # identifying example with a non-candidate limit: atoms 0, 1.5, 2; conjunction of 0 and 2
    A = np.array([[0.0], [1.5], [2.0]])
    ex = []
    for w in (0.2, 0.4, 0.5, 1.0, 3.0):
        xs, _ = prox(A, (1 + w) * np.array([1.0]), w)
        pred = 1 - w / 2 if w < 0.5 else 0.75
        ex.append({"w": w, "x_star": float(xs[0]), "predicted": pred})
    res["noncandidate_example"] = ex
    worst = max(r["max_sq_err_over_bound"] for c in res["H1_random"] for r in c["rows"])
    endd = max(r["max_endpoint_dist"] for c in res["H1_random"] for r in c["rows"])
    charok = all(r["char_ok"] for c in res["H1_random"] for r in c["rows"])
    consist = all((r["x_star_is_z"] == r["z_in_C"]) for c in res["H1_random"] for r in c["rows"] if r["w"] > 0)
    res["summary"] = {"H1_xstar_eq_z_iff_z_in_C": consist,"H1_max_sq_err_over_bound": worst, "H1_max_endpoint_dist_to_prox": endd,
                      "H1_characterisation_ok": charok,
                      "tie_max_endpoint_minus_z": max(r["max_endpoint_minus_z"] for c in res["tie"] for r in c),
                      "tie_max_prox_minus_z": max(r["prox_minus_z"] for c in res["tie"] for r in c)}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1))
    print(json.dumps(res["summary"], indent=1))
    for e in res["H2_examples"]:
        print(e)
    for e in res["noncandidate_example"]:
        print(e)


if __name__ == "__main__":
    main()
