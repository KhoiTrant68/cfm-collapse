"""Paths of the exact flows that the figures of paper_theory draw: on the line, in the plane, on CIFAR-10.

    PYTHONPATH=. python scripts/theory/exact_flow_paths.py --line --plane                    # under a minute on a CPU
    PYTHONPATH=. python scripts/theory/exact_flow_paths.py --cifar cifar2000_seed0.npz       # a few minutes on a CPU

Every field is a combination sum_k c_k v_{p_k} of exact fields with positive priors p_k and sum_k c_k = 1. In
tau = -log(1-t) its flow is dx/dtau = m - x, with m the same combination of the posterior means of the atoms.
Nothing is trained and nothing is sampled except the sources.

--line   (line.npz; Figure fig:overview) the atoms +1 and -1, source N(0,1), B = 1. Fields, with b the half
         log-odds of +1 against -1 of a prior: "exact" b = 0; "noise" b = B, label noise at the label of +1;
         "guidance" (1+w) v_B - w v_0; "two" c v_B + (1-c) v_{-B} with c = -1/2; "three" the conjunction
         (1+w)(v_B + v_{-B})/2 - w v_0; w = 2 w_c, w_c = 1/sinh^2 B (Theorem thm:composition). RK4 in tau up to
         t = 0.99 with steps 0.4 (1-t)^2/(t sum|c_k|); the maps x0 -> x_t are increasing, so the density of X_t
         follows from the paths of a grid of sources. The boundaries between the sources of two endpoints are
         the repelling zeros of the profile function F(z) = sum_k c_k tanh(z + b_k), z = tx/(1-t)^2, followed
         backwards from 1-t = 2e-3 with Radau; they give the endpoint law. Checks: the endpoint law of a single
         field is its prior, and the midpoint probability of "three" is the stored one of
         results/theory_composition_20261019 (0.4059).
--plane  (plane.npz; Figure fig:flow-plane) the triangle of scripts/theory/theory_basin_map.py (B = 2, that script's
         fields and endpoint classes), 400 sources from N(0, I_2): one field, guidance and the conjunction at
         w = 2 w_c, and the conjunction at w = w_c/2.
--cifar  (cifar.npz; Figure fig:flow-cifar) the CIFAR-10 instance of scripts/theory/cifar_composition_exact.py (2000
         images, labels = top halves; the argument is that script's --data file), pair 1578/1677, bandwidth
         with B = 1, and its pool of 512 sources: one condition, guidance and the conjunction at w = 2 w_c, and
         the conjunction at w = w_c/2. The state is x = (decaying part) + sum_k alpha_k a_k, so the 2000
         inner products come from the Gram matrix; RK4 in tau up to t = 0.9. Images whose weight is below 1e-14
         in every posterior of every source are dropped at checkpoints, and the full posterior over all 2000
         images is evaluated at the end to bound what was dropped. Stored: the coordinate
         <x_t - t z, a_i - a_j>/(2 r^2) of the first 128 sources (1 at a_i, 0 at the midpoint z, -1 at a_j), the endpoint
         of all 512, and the states of one source as images. Checks: the endpoints of the conjunction against the
         stored classes of results/cifar_composition_replay/selected.json, source by source.

summary.json holds the parameters, the endpoint laws and the outcome of the checks. The paths are stored in half
precision, which is far below a pixel of the figures; the laws, endpoints and checks are computed in double precision.
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "8")

import argparse
import json
import math
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

OUT = Path("results/exact_flow_paths_20261224")
B = 1.0
WC = 1 / math.sinh(B) ** 2
C_TWO = -0.5


def three(w):
    return (1 + w) / 2, (1 + w) / 2, -w


# --------------------------------------------------------------------------------------------------- line
LINE = {"exact": ((1.0,), (0.0,)), "noise": ((1.0,), (B,)), "guidance": ((1 + 2 * WC, -2 * WC), (B, 0.0)),
        "two": ((C_TWO, 1 - C_TWO), (B, -B)), "three": (three(2 * WC), (B, -B, 0.0))}
T_LINE = np.concatenate([np.linspace(0, 0.9, 91), np.linspace(0.9, 0.99, 19)[1:]])
SHARED = 0.4                                    # the source drawn in every panel


def ndtr(x):
    return 0.5 * (1 + np.vectorize(math.erf)(np.asarray(x, float) / math.sqrt(2)))


def line_sources():
    from scipy.special import ndtri
    quant = ndtri((np.arange(20) + 0.5) / 20)   # 20 equally likely sources
    return np.unique(np.concatenate([np.linspace(-3.9, 3.9, 313), quant, [SHARED]])), quant


def F(z, c, b):
    return sum(ck * np.tanh(z + bk) for ck, bk in zip(c, b))


def rk4(f, x, tau_out, step):
    """States at tau_out (increasing, from 0) of dx/dtau = f(x, tau) with steps at most step(tau)."""
    out, tau, k = [], 0.0, 0
    while k < len(tau_out):
        if tau >= tau_out[k] - 1e-14:
            out.append(x.copy()); k += 1
            continue
        h = min(step(tau), tau_out[k] - tau)
        k1 = f(x, tau); k2 = f(x + h / 2 * k1, tau + h / 2)
        k3 = f(x + h / 2 * k2, tau + h / 2); k4 = f(x + h * k3, tau + h)
        x, tau = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), tau + h
    return np.stack(out)


def step_rule(rate, kappa=0.4, h_max=0.01):
    """kappa over the stiffness bound rate * t/(1-t)^2."""
    return lambda tau: min(h_max, kappa * math.exp(-2 * tau) / (max(-math.expm1(-tau), 1e-3) * rate))


def line_job(name):
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq
    c, b = LINE[name]
    x0, _ = line_sources()

    def rhs(x, tau):
        e = math.exp(-tau)
        return F((1 - e) * x / e ** 2, c, b) - x
    paths = rk4(rhs, x0, -np.log1p(-T_LINE), step_rule(sum(map(abs, c))))
    # repelling zeros of F, followed backwards (backwards they attract)
    z = np.linspace(-12, 12, 4002)              # an even number of points: 0 is not one of them
    f = F(z, c, b)
    eps1, bounds = 2e-3, []
    for i in np.flatnonzero(f[:-1] * f[1:] < 0):
        root = brentq(lambda s: F(s, c, b), z[i], z[i + 1], xtol=1e-14)
        if f[i + 1] < f[i]:
            continue                            # attracting: the midpoint itself
        tau1 = -math.log(eps1)
        sol = solve_ivp(lambda s, y: -rhs(y, tau1 - s), (0, tau1), [root * eps1 ** 2 / (1 - eps1)], method="Radau",
                        rtol=1e-10, atol=1e-13, dense_output=True)
        assert sol.success, sol.message
        bounds.append(sol.sol(tau1 + np.log1p(-T_LINE))[0])
    bounds = np.array(bounds)
    law = np.diff(np.concatenate([[0.0], ndtr(bounds[:, 0]), [1.0]]))
    return name, paths.astype(np.float16), bounds, law


def line():
    start = time.time()
    x0, quant = line_sources()
    data = {"t": T_LINE, "x0": x0, "quantiles": quant, "shared": SHARED}
    info = {"B": B, "w_c": WC, "w": 2 * WC, "c_two": C_TWO, "law": {}}
    with ProcessPoolExecutor(len(LINE)) as pool:
        for name, paths, bounds, law in pool.map(line_job, LINE):
            data[f"{name}_x"], data[f"{name}_bounds"], data[f"{name}_law"] = paths, bounds, law
            info["law"][name] = {k: float(v) for k, v in zip(("-1", "0", "+1") if len(law) == 3 else ("-1", "+1"), law)}
    prior = lambda bk: 1 / (1 + math.exp(-2 * bk))                    # noqa: E731
    stored = {r["name"]: r["basin_probability"] for r in json.loads(Path(
        "results/theory_composition_20261019/summary.json").read_text(encoding="utf-8"))["rows"]}["symmetric_B1_w2wc"]
    info["check"] = {"law_minus_prior": {n: info["law"][n]["+1"] - prior(LINE[n][1][0]) for n in ("exact", "noise")},
                     "midpoint_minus_stored": info["law"]["three"]["0"] - stored}
    assert max(map(abs, info["check"]["law_minus_prior"].values())) < 1e-6
    assert abs(info["check"]["midpoint_minus_stored"]) < 1e-6
    np.savez_compressed(OUT / "line.npz", **data)
    info["seconds"] = time.time() - start
    return info


# -------------------------------------------------------------------------------------------------- plane
PLANE = {"one": ("one", 0.0), "guidance": ("cfg", 2.0), "below": ("conj", 0.5), "above": ("conj", 2.0)}
T_PLANE = np.concatenate([np.linspace(0, 0.9, 31), np.linspace(0.9, 0.98, 5)[1:]])
N_PLANE, SEED_PLANE = 400, 20261224


def plane_job(name):
    import theory_basin_map as tb
    kind, r = PLANE[name]
    A = tb.triangle(top=True)
    x0 = np.random.default_rng(SEED_PLANE).standard_normal((N_PLANE, 2))
    c, logp = tb.field_spec(kind, r)
    paths = rk4(lambda x, tau: tb.M(tb.beta_of(tau) * x, A, c, logp) - x, x0, -np.log1p(-T_PLANE),
                step_rule(float(np.abs(c).sum())))
    return name, paths.astype(np.float16), tb.endpoints(x0, A, c, logp)[-1]


def plane():
    import theory_basin_map as tb
    start = time.time()
    data = {"t": T_PLANE, "atoms": tb.triangle(top=True)}
    info = {"B": tb.B, "w_c": tb.w_c(), "sources": N_PLANE, "seed": SEED_PLANE, "fields": {}, "classes": {}}
    with ProcessPoolExecutor(len(PLANE)) as pool:
        for name, paths, cls in pool.map(plane_job, PLANE):
            data[f"{name}_x"], data[f"{name}_class"] = paths, cls
            info["fields"][name] = {"kind": PLANE[name][0], "w_over_wc": PLANE[name][1]}
            info["classes"][name] = np.bincount(cls, minlength=8).tolist()   # atoms 0-2, centre 3, edges 4-6, unresolved 7
            assert not (cls == 7).any()
    np.savez_compressed(OUT / "plane.npz", **data)
    info["seconds"] = time.time() - start
    return info


# -------------------------------------------------------------------------------------------------- cifar
PAIR = (1578, 1677)
CIFAR = {"one": (1.0, 0.0, 0.0), "guidance": (1 + 2 * WC, 0.0, -2 * WC), "below": three(0.5 * WC), "above": three(2 * WC)}
T_CIFAR = np.concatenate([np.linspace(0, 0.3, 31), np.linspace(0.3, 0.9, 31)[1:]])
FRAMES = (0.0, 0.5, 0.7, 0.8, 0.9)
POOL, POOL_SEED, DRAWN, DROP = 512, 20261105, 128, 1e-14


def cifar_job(args):
    import torch
    name, path = args
    torch.set_num_threads(int(os.environ["OMP_NUM_THREADS"]))
    c = CIFAR[name]
    with np.load(path) as D:
        X, Y = (torch.from_numpy(D[k]).double() for k in ("X", "Y"))
    i, j = PAIR
    z, r = (X[i] + X[j]) / 2, float((X[i] - X[j]).norm() / 2)
    e = (X[i] - X[j]) / (2 * r)
    h = math.sqrt(float(((Y[i] - Y[j]) ** 2).sum()) / (4 * B))
    log_prior = torch.stack([-((Y - Y[i]) ** 2).sum(1) / (2 * h * h), -((Y - Y[j]) ** 2).sum(1) / (2 * h * h),
                             torch.zeros(len(Y), dtype=torch.float64)])
    used = [k for k in range(3) if c[k] != 0]
    coef = torch.tensor([c[k] for k in used], dtype=torch.float64)
    x0 = torch.randn(POOL, X.shape[1], generator=torch.Generator().manual_seed(POOL_SEED), dtype=torch.float64)
    norm2 = (X ** 2).sum(1)

    act = torch.arange(len(X))                                 # images kept
    base, tau_ref = x0, 0.0                                    # part of x that only decays
    al = torch.zeros(POOL, len(X), dtype=torch.float64)        # x = exp(tau_ref - tau) base + al X[act]
    G, P = X @ X.T, x0 @ X.T

    def posteriors(al, tau):
        eps, t = math.exp(-tau), -math.expm1(-tau)
        s = (t * (math.exp(tau_ref - tau) * P + al @ G) - 0.5 * t * t * norm2[act]) / eps ** 2
        return torch.softmax(log_prior[used][:, None, act] + s[None], -1)

    def rhs(al, tau):
        return torch.tensordot(coef, posteriors(al, tau), 1) - al

    tau, k, steps, coord, frames = 0.0, 0, 0, [], []
    tau_out = -np.log1p(-T_CIFAR)
    size = sum(map(abs, c))
    while k < len(tau_out):
        if tau >= tau_out[k] - 1e-14:
            t = T_CIFAR[k]
            state = math.exp(tau_ref - tau) * base + al @ X[act]
            coord.append((((state - t * z) @ e) / r).numpy())
            if any(abs(t - f) < 1e-9 for f in FRAMES):
                frames.append(state.numpy().astype(np.float32))
            if k and k % 2 == 0:                               # checkpoint: drop images without weight
                keep = posteriors(al, tau).amax((0, 1)) > DROP
                keep |= (act == i) | (act == j)
                if keep.sum() < 0.9 * len(act):
                    base, tau_ref = math.exp(tau_ref - tau) * base + al[:, ~keep] @ X[act[~keep]], tau
                    act, al = act[keep], al[:, keep]
                    G, P = X[act] @ X[act].T, base @ X[act].T
            k += 1
            continue
        if len(act) > 200:
            spread = 150.0
        else:                                                  # largest |a_k - a_l|^2/4 among the kept images
            spread = float((G.diagonal()[:, None] + G.diagonal()[None] - 2 * G).max()) / 4
        hh = min(0.01, tau_out[k] - tau, 0.5 * math.exp(-2 * tau) / (max(-math.expm1(-tau), 1e-4) * size * spread))
        k1 = rhs(al, tau); k2 = rhs(al + hh / 2 * k1, tau + hh / 2)
        k3 = rhs(al + hh / 2 * k2, tau + hh / 2); k4 = rhs(al + hh * k3, tau + hh)
        al, tau, steps = al + hh / 6 * (k1 + 2 * k2 + 2 * k3 + k4), tau + hh, steps + 1

    # endpoints, from the posteriors over all 2000 images at t = 0.9
    eps, t = math.exp(-tau), -math.expm1(-tau)
    q = torch.softmax(log_prior[used][:, None] + ((t * (state @ X.T) - 0.5 * t * t * norm2) / eps ** 2)[None], -1)
    gone = torch.ones(len(X), dtype=torch.bool); gone[act] = False
    dropped = float(q[:, :, gone].sum(-1).max()) if gone.any() else 0.0
    single = q.amax(-1).amin(0) > 1 - 1e-10
    same = (q.argmax(-1) == q.argmax(-1)[0]).all(0)
    on_pair = (q[:, :, i] + q[:, :, j]).amin(0) > 1 - 1e-10
    profile = (state - t * z) @ e * r * t / eps ** 2           # zeta = beta r <x - tz, e>
    ratio = {"below": 0.5, "above": 2.0}.get(name)
    wall = math.acosh(math.sqrt(ratio)) if ratio and ratio > 1 else 0.0
    cls = []
    for s in range(POOL):
        if single[s] and same[s]:
            cls.append(f"atom:{int(q[0, s].argmax())}")
        elif on_pair[s] and abs(float(profile[s])) < wall:
            cls.append("mid")
        else:
            cls.append("unresolved")
    return name, np.array(coord, dtype=np.float32), np.stack(frames), cls, {"steps": steps, "kept": len(act), "dropped_weight": dropped,
                                                                            "r": r, "h": h}


def cifar(path):
    start = time.time()
    i, j = PAIR
    with np.load(path) as D:
        X = D["X"][[i, j]]
    stored = json.loads(Path("results/cifar_composition_replay/selected.json").read_text(encoding="utf-8"))[f"{i}/{j}"]
    res, info = {}, {"pair": [i, j], "B": B, "w_c": WC, "sources": POOL, "source_seed": POOL_SEED, "drawn": DRAWN, "fields": {}}
    with ProcessPoolExecutor(2) as pool:
        for name, coord, frames, cls, meta in pool.map(cifar_job, [(n, path) for n in CIFAR]):
            res[name] = (coord, frames, cls)
            count = {"a_i": cls.count(f"atom:{i}"), "blend": cls.count("mid"), "a_j": cls.count(f"atom:{j}"),
                     "unresolved": cls.count("unresolved")}
            count["other image"] = POOL - sum(count.values())
            ref = {"below": "0.5", "above": "2.0"}.get(name)
            if ref:
                meta["agree_with_stored"] = sum(a == b for a, b in zip(cls, stored[ref]["classes"]))
            info["fields"][name] = {**count, **meta}
            print(name, info["fields"][name], flush=True)
    # one source for the strips of images: a_i under one condition and under guidance, the blend above the threshold
    shown = next(s for s in range(DRAWN) if res["one"][2][s] == res["guidance"][2][s] == f"atom:{i}"
                 and res["below"][2][s] in (f"atom:{i}", f"atom:{j}") and res["above"][2][s] == "mid")
    info["shown_source"] = shown
    img = lambda v: np.clip(np.round((v.reshape(-1, 3, 32, 32).transpose(0, 2, 3, 1) + 1) * 127.5), 0, 255).astype(np.uint8)  # noqa: E731
    data = {"t": T_CIFAR, "frame_t": np.array(FRAMES), "a_i": img(X[:1])[0], "a_j": img(X[1:])[0], "shown": shown}
    code = {f"atom:{i}": 1, "mid": 0, f"atom:{j}": -1, "unresolved": 9}
    for name, (coord, frames, cls) in res.items():
        data[f"{name}_q"] = coord[:, :DRAWN].astype(np.float16)
        data[f"{name}_class"] = np.array([code.get(v, 2) for v in cls], dtype=np.int8)      # 2: another image
        data[f"{name}_frames"] = img(frames[:, shown])
    np.savez_compressed(OUT / "cifar.npz", **data)
    info["seconds"] = time.time() - start
    return info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--line", action="store_true")
    ap.add_argument("--plane", action="store_true")
    ap.add_argument("--cifar", metavar="NPZ", help="cifar2000_seed0.npz (see results/cifar_composition_replay/README.md)")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    for key, run in (("line", line if args.line else None), ("plane", plane if args.plane else None),
                     ("cifar", (lambda: cifar(args.cifar)) if args.cifar else None)):
        if run is None:
            continue
        info = run()
        p = OUT / "summary.json"
        S = json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}
        S[key] = info
        p.write_text(json.dumps({k: S[k] for k in ("line", "plane", "cifar") if k in S}, indent=1), encoding="utf-8", newline="\n")
        print(key, json.dumps({k: v for k, v in info.items() if k != "fields"}), flush=True)


if __name__ == "__main__":
    main()
