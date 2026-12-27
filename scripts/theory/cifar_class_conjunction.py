"""Where does the exact conjunction of two CIFAR-10 classes end?

See Proposition prop:shared-tie and Theorem thm:hardconj-class.

The training set is the N = 2000 images of seed 0 with their CIFAR-10 classes. For classes S1, S2 the field is

    dx/dtau = (1+w)/2 (m_S1 + m_S2) - w m_all - x,      tau = -log(1-t),  eps = 1-t,

where m_S is the posterior mean under the uniform prior on S (hard class labels, no label noise). Each of the 45 pairs of
classes gets the same number of sources from N(0, I_3072), and every w the same sources.

Integration. The posteriors depend on x only through P_k = <x, a_k>, and dP/dtau = G Q - P with the Gram matrix G and
the combined weights Q, so nothing of dimension 3072 is integrated. Up to tau = 0.3 DOP853 follows all sources and all
images together. After that LSODA follows each source on the images whose posterior exceeds exp(-CUT) in one of the three
fields; the set is chosen again at every grid time, and a step is repeated with any image left out of it whose
posterior rises above exp(-CUT/2).

Endpoint. Let a, b be the images of S1, S2 with the largest posterior, z = (a+b)/2, and let x* = prox_{wg}((1+w)z) be the
point of Theorem thm:hardconj(a): (1+w)z - x* = w m* with m* in the convex hull of the images nearest to x*. (x* = z if
and only if z lies in the convex hull of its nearest images.) If a and b keep all the mass of their class posteriors, then
y = x - t x* satisfies

    dy/dtau = -y - w (m_all - m*).

Let T be a set of images that contains the nearest images of x* and keeps all the mass of the unconditional posterior,
and split y into its projection y1 on the span of the differences of T and the rest y2. Then y2 shrinks like eps, and since
<y, m_all - m*> >= -(eps^2/t) log|T| (Step 3 of the proof of that theorem, with t x* for x*),

    |y1|^2 <= exp(-2s) (|y1(0)|^2 + 2 w log|T| eps0^2 s / t0),      s = tau - tau0 .

This bounds, for all later times, the log-ratio of the posterior of an image k to that of an image e,
-(t / 2 eps^2) [ t (|x*-a_k|^2 - |x*-e|^2) + 2 <y, e - a_k> ]. The source is counted once the bound is below -40 for every
other image of S1 against a, every other image of S2 against b and, if w > 0, every image outside T against the images
nearest to x*: from then on the exact flow converges to x*. A source for which this has not happened by tau = 7 is counted
as undecided.

These are floating-point computations with exact flows. They say nothing about samples of a trained network.

    python scripts/theory/cifar_class_conjunction.py --data cifar2000_seed0.npz --w 2 --part 0 6 --out parts   # 0 to 5
    python scripts/theory/cifar_class_conjunction.py --merge parts --tighter parts_1e-10     # writes results/, see OUT

cifar2000_seed0.npz: see results/cifar_composition_replay/README.md. A sixth of the sources of one w takes under a minute.
"""
import argparse
import json
import os
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "3")
import numpy as np
from scipy.integrate import solve_ivp

OUT = Path("results/cifar_class_conjunction_20261226")
CLASSES = Path("results/cifar_midpoint_pairs_20261225/summary.json")      # class_of_each_image
CUT, SURE, TAU_A, TAU_END = 50.0, 40.0, 0.3, 7.0
GRID = np.concatenate([np.arange(TAU_A, 1, 0.05), np.arange(1, 2, 0.1), np.arange(2, TAU_END + 0.1, 0.25)])


def softmax(L):
    E = np.exp(L - L.max(-1, keepdims=True))
    return E / E.sum(-1, keepdims=True)


class Conjunction:
    def __init__(self, X, y, w):
        self.G = X @ X.T
        self.g = np.diag(self.G).copy()
        self.w = w
        self.members = [np.flatnonzero(y == c) for c in range(10)]

    def logits(self, P, tau, idx=slice(None)):
        eps = np.exp(-tau)
        t = 1 - eps
        return t / eps ** 2 * (P - 0.5 * t * self.g[idx])

    def batch_rhs(self, tau, flat, pairs, per):
        """All sources together: rows per*j .. per*j+per-1 belong to the pair of classes j."""
        P = flat.reshape(-1, len(self.g))
        L = self.logits(P, tau)
        Q = -self.w * softmax(L) if self.w else np.zeros_like(L)
        for j, pair in enumerate(pairs):
            rows = slice(per * j, per * (j + 1))
            for c in pair:
                Q[rows, self.members[c]] += 0.5 * (1 + self.w) * softmax(L[rows, self.members[c]])
        return (Q @ self.G - P).ravel()

    def segment(self, P, tau0, tau1, S1, S2, rtol, atol):
        """Follow one source from tau0 to tau1 on the images that matter; returns P at tau1."""
        w, groups = self.w, (S1, S2, np.arange(len(P)))
        keep = np.zeros(len(P), bool)

        def add(L, cut):
            for S in groups:
                keep[S[L[S] > L[S].max() - cut]] = True

        add(self.logits(P, tau0), CUT)
        for _ in range(40):
            T = np.flatnonzero(keep)
            GT, one, two = self.G[T], np.isin(T, S1), np.isin(T, S2)
            GTT, PT = GT[:, T], P[T]
            fields = ((one, 0.5 * (1 + w)), (two, 0.5 * (1 + w)), (slice(None), -w))

            def rhs(tau, V):                                   # x = exp(tau0-tau) x(tau0) + sum_T V_k a_k
                L = self.logits(np.exp(tau0 - tau) * PT + V @ GTT, tau, T)
                Q = np.zeros(len(T))
                for m, c in fields:
                    Q[m] += c * softmax(L[m])
                return Q - V

            def jac(tau, V):
                L = self.logits(np.exp(tau0 - tau) * PT + V @ GTT, tau, T)
                J = np.zeros((len(T), len(T)))
                for m, c in fields:
                    q = softmax(L[m])
                    J[m] += c * q[:, None] * (GTT[m] - q @ GTT[m])
                eps = np.exp(-tau)
                return (1 - eps) / eps ** 2 * J - np.eye(len(T))

            sol = solve_ivp(rhs, (tau0, tau1), np.zeros(len(T)), method="LSODA", jac=jac, rtol=rtol, atol=atol,
                            t_eval=np.linspace(tau0, tau1, 6)[1:])
            assert sol.success, sol.message
            for tau, V in zip(sol.t, sol.y.T):
                Pt = np.exp(tau0 - tau) * P + V @ GT
                add(self.logits(Pt, tau), CUT / 2)
            if keep.sum() == len(T):
                return Pt
        raise RuntimeError(f"the set of images did not settle: {len(T)} images at tau = {tau0:.2f}")

    def limit(self, a, b):
        """x* as signed weights of the images, and the images nearest to it (active set on the optimality conditions)."""
        G, g, w = self.G, self.g, self.w
        base = np.zeros(len(g))
        base[[a, b]] = 0.5 * (1 + w)
        if w == 0:
            return base, []
        h0 = 0.5 * (1 + w) * (G[a] + G[b]) - 0.5 * g
        J = [int(h0.argmax())]
        for _ in range(200):                                   # x* = (1+w)z - w sum_J p_j a_j, <x*,a_j>-|a_j|^2/2 = mu on J
            n = len(J)
            K = np.zeros((n + 1, n + 1))
            K[:n, :n], K[:n, n], K[n, :n] = w * G[np.ix_(J, J)], 1, 1
            p = np.linalg.solve(K, np.append(h0[J], 1))
            if p[:n].min() < -1e-12:
                J.pop(int(p[:n].argmin()))
                continue
            h = h0 - w * p[:n] @ G[J]
            k = int(h.argmax())
            if k in J or h[k] <= p[n] + 1e-8:
                x = base
                x[J] -= w * p[:n]
                return x, J
            J.append(k)
        raise RuntimeError("no optimal active set")

    def settled(self, P, tau, S1, S2):
        """The endpoint, if the bound of the module docstring decides it at tau, and None otherwise."""
        G, g, w = self.G, self.g, self.w
        eps = np.exp(-tau)
        t = 1 - eps
        L = self.logits(P, tau)
        for S in (S1, S2):
            top = np.partition(L[S], -2)[-2:]
            if top[1] - top[0] < SURE:
                return None
        a, b = int(S1[L[S1].argmax()]), int(S2[L[S2].argmax()])
        x, J = self.limit(a, b)
        nz = np.flatnonzero(x)
        xG = x[nz] @ G[nz]                                     # <x*, a_k>
        far2 = g - 2 * xG                                      # |x*-a_k|^2 up to a constant
        y = P - t * xG                                         # <y, a_k>
        T = list(J)
        while True:
            if len(T) < 2:
                y1, rho, D = np.zeros(len(g)), 0.0, np.zeros((1, len(g)))
            else:
                D = G[T[1:]] - G[T[0]]                         # <a_i - a_0, a_k> for i in T
                C = np.linalg.cholesky(D[:, T[1:]] - D[:, [T[0]]])
                D = np.linalg.solve(C, D)                      # images in an orthonormal basis of the span
                v = np.linalg.solve(C, y[T[1:]] - y[T[0]])     # y1 in that basis
                y1, Y2, B = v @ D, v @ v, 2 * w * np.log(len(T)) * eps ** 2 / t
                rho = np.sqrt(0.5 * B * np.exp(2 * Y2 / B - 1) if 2 * Y2 < B else Y2)      # largest |y1| from now on

            def sure(e, k):
                """Lower bound, from tau on, of the log-ratio of the posteriors of e and of the images k."""
                rest = (y[e] - y1[e]) - (y[k] - y1[k])         # <y2, e - a_k>
                span = np.sqrt(((D[:, [e]] - D[:, k]) ** 2).sum(0))
                return t / (2 * eps ** 2) * (t * (far2[k] - far2[e]) - 2 * np.maximum(0, -rest) - 2 * rho * span)

            if min(sure(a, S1[S1 != a]).min(), sure(b, S2[S2 != b]).min()) < SURE:
                return None
            if w == 0:
                break
            rest = np.setdiff1d(np.arange(len(g)), T)
            short = rest[np.max([sure(j, rest) for j in J], axis=0) < SURE]
            if len(short) == 0:
                break
            if len(T) + len(short) > 40:
                return None
            T += short.tolist()
        return x, a, b, J, len(T)


def run(args):
    start = time.time()
    X = np.load(args.data)["X"].astype(np.float64)
    y = np.array(list(json.loads(CLASSES.read_text(encoding="utf-8"))["class_of_each_image"]), dtype=int)
    assert X.shape == (2000, 3072) and len(y) == 2000
    k, parts, n = args.part[0], args.part[1], args.per_pair
    use = list(range(45))[k::parts]
    pairs = [[(i, j) for i in range(10) for j in range(i + 1, 10)][u] for u in use]
    rows = np.concatenate([np.arange(n * u, n * (u + 1)) for u in use])
    c = Conjunction(X, y, args.w)
    P0 = np.random.default_rng(args.seed).standard_normal((45 * n, X.shape[1]))[rows] @ X.T
    del X
    sol = solve_ivp(c.batch_rhs, (0, TAU_A), P0.ravel(), method="DOP853", args=(pairs, n),
                    rtol=0.1 * args.rtol, atol=10 * args.rtol, t_eval=[TAU_A])
    assert sol.success, sol.message
    print(f"w = {args.w:g}: {len(rows)} sources at tau = {TAU_A}, {sol.nfev} evaluations, "
          f"{time.time() - start:.0f} s", flush=True)
    G, g, table, weights, undecided = c.G, c.g, [], {}, []
    for i, P in enumerate(sol.y[:, -1].reshape(P0.shape)):
        c1, c2 = pairs[i // n]
        S1, S2 = c.members[c1], c.members[c2]
        for t0, t1 in zip(GRID[:-1], GRID[1:]):
            P = c.segment(P, t0, t1, S1, S2, args.rtol, 0.01 * args.rtol)
            found = c.settled(P, t1, S1, S2)
            if found:
                break
        else:
            undecided.append(int(rows[i]))
            continue
        x, a, b, J, size = found
        nz = np.flatnonzero(np.abs(x) > 1e-12)
        xG = x[nz] @ G[nz]
        d1, d2 = np.sort(np.sqrt(np.maximum(x[nz] @ xG[nz] - 2 * xG + g, 0)))[:2]
        z = len(nz) == 2 and np.abs(x[nz] - 0.5).max() < 1e-9
        margin = np.delete(g - G[a] - G[b] + G[a, b], [a, b]).min()                 # least |z-a_k|^2 - r^2
        r = 0.5 * np.sqrt(g[a] + g[b] - 2 * G[a, b])
        table.append([int(rows[i]), c1, c2, a, b, int(z), *(round(float(v), 4) for v in (t1, r, d1, d2, margin))])
        if not z:
            weights[int(rows[i])] = {int(v): round(float(x[v]), 6) for v in nz}
            assert sorted(J) == sorted(nz) or not {a, b} <= set(J)
    args.out.mkdir(parents=True, exist_ok=True)
    head = {"w": args.w, "per_class_pair": n, "seed": args.seed, "rtol": args.rtol}
    (args.out / f"w{args.w:g}_part{k}of{parts}.json").write_text(
        json.dumps(head | {"table": table, "weights": weights, "undecided": undecided}), encoding="utf-8")
    print(f"  at a midpoint {len(table) - len(weights)}, elsewhere {len(weights)}, undecided {len(undecided)}; "
          f"{time.time() - start:.0f} s", flush=True)


COLUMNS = ["source", "class_1", "class_2", "a", "b", "at_midpoint", "tau_decided", "r", "distance_to_nearest_image",
           "distance_to_second_nearest_image", "least_margin_sq_at_midpoint"]


def load(parts):
    """w -> (settings, table, weights, undecided sources) from the files of the parts."""
    files, out = {}, {}
    for p in sorted(parts.glob("w*_part*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        files.setdefault(d["w"], []).append(d)
    for w, ds in sorted(files.items()):
        heads = [{k: d[k] for k in ("w", "per_class_pair", "seed", "rtol")} for d in ds]
        assert all(h == heads[0] for h in heads)
        table = sorted(r for d in ds for r in d["table"])
        undecided = sorted(k for d in ds for k in d["undecided"])
        assert sorted([r[0] for r in table] + undecided) == list(range(45 * heads[0]["per_class_pair"])), f"w = {w:g}: parts"
        out[w] = heads[0], table, {int(k): v for d in ds for k, v in d["weights"].items()}, undecided
    return out


def merge(parts, out, tighter=None):
    """One file of endpoints per w, and the counts; tighter: the same runs at a smaller tolerance, compared source by source."""
    summary = {"script": "scripts/theory/cifar_class_conjunction.py", "images": 2000, "class_pairs": 45, "by_w": {}}
    again = load(tighter) if tighter else {}
    out.mkdir(parents=True, exist_ok=True)
    for w, (head, table, weights, undecided) in load(parts).items():
        T = {k: np.array(v) for k, v in zip(COLUMNS, zip(*table))}
        mid, d1 = T["at_midpoint"] == 1, T["distance_to_nearest_image"]
        negative = [-min(v.values()) for v in weights.values()]
        per_pair = [int(mid[(T["class_1"] == i) & (T["class_2"] == j)].sum()) for i in range(10) for j in range(i + 1, 10)]
        n_images = [len(v) for v in weights.values()]
        summary.update({k: v for k, v in head.items() if k != "w"})
        row = summary["by_w"][f"{w:g}"] = {
            "sources": len(table) + len(undecided), "midpoint_of_one_image_of_each_class": int(mid.sum()),
            "elsewhere": len(weights), "undecided": len(undecided),
            "distinct_midpoints": len(set(zip(T["a"][mid].tolist(), T["b"][mid].tolist()))),
            "midpoints_with_no_image_nearer_than_the_two": int((T["least_margin_sq_at_midpoint"][mid] > 0).sum()),
            "midpoints_per_class_pair": [min(per_pair), max(per_pair)],
            "elsewhere_number_of_images": {str(m): n_images.count(m) for m in sorted(set(n_images))},
            "elsewhere_both_images_among_the_nearest": sum(
                all(weights[r[0]].get(str(e), 0) > 0 for e in r[3:5]) for r in table if r[0] in weights),
            "elsewhere_most_negative_weight": [round(float(f(negative)), 4) for f in (np.median, max)] if negative else None,
            "elsewhere_largest_distance_to_the_midpoint_over_r": round(float(np.sqrt(
                np.maximum((d1 / T["r"])[~mid] ** 2 - 1, 0)).max()), 4) if negative else None,
            "least_distance_to_a_training_image": round(float(d1.min()), 3),
            "median_distance_to_nearest_image": round(float(np.median(d1)), 2),
            "least_ratio_of_the_two_nearest_distances": round(float((d1 / T["distance_to_second_nearest_image"]).min()), 4),
            "latest_tau_decided": float(T["tau_decided"].max())}
        if w in again:
            head2, table2, weights2, _ = again[w]
            assert {k: v for k, v in head2.items() if k != "rtol"} == {k: v for k, v in head.items() if k != "rtol"}
            other = {r[0]: r[3:6] for r in table2}
            row[f"same_endpoint_at_rtol_{head2['rtol']:g}"] = sum(
                other.get(r[0]) == r[3:6] and set(weights.get(r[0], ())) == set(weights2.get(r[0], ())) for r in table)
        lines = [json.dumps(r, separators=(",", ":")) for r in table]
        (out / f"endpoints_w{w:g}.json").write_text(
            json.dumps(head | {"columns": COLUMNS})[:-1] + ',\n"table":[\n' + ",\n".join(lines) + '\n],\n"weights":'
            + json.dumps(dict(sorted(weights.items())), separators=(",", ":")) + "}\n", encoding="utf-8", newline="\n")
    (out / "summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data")
    ap.add_argument("--w", type=float)
    ap.add_argument("--part", type=int, nargs=2, default=(0, 1), metavar=("K", "PARTS"), help="class pairs K, K+PARTS, ...")
    ap.add_argument("--per-pair", type=int, default=24)
    ap.add_argument("--seed", type=int, default=20261226)
    ap.add_argument("--rtol", type=float, default=1e-8)
    ap.add_argument("--out", type=Path, help="directory for the part (--data) or the merged files (--merge)")
    ap.add_argument("--merge", type=Path, metavar="PARTS")
    ap.add_argument("--tighter", type=Path, metavar="PARTS", help="with --merge: parts of the same runs with a smaller --rtol")
    a = ap.parse_args()
    if a.merge:
        merge(a.merge, a.out or OUT, a.tighter)
    elif a.data and a.w is not None and a.out:
        run(a)
    else:
        ap.error("give --data, --w and --out, or --merge")
