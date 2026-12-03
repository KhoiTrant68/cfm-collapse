"""Paper B, panel 2026-12-03: three short experiments on the stored EDM models (E6).

dodson     R3. The model exchange of Dodson et al. (2026): from the same latents, the 500-image model runs outside
           sigma in [0.14, 8.4] and the public model inside it, and the reverse, next to each model alone. Copies
           (d1/d2 < 1/3 within the class) are counted against the 500-image model's training images (seen) and
           against as many CIFAR-10 training images outside its subset (unseen for that model).
handover   S7. The handed state held fixed: the exact field built from a reference set R runs from the latent down to
           the first schedule level <= s; from that same state the late part is run by the public model and by the
           2000-image model. Landing (d1/d2 < 1/3 against R) is compared at equal handed state. R is the 2000-image
           model's training subset (seen by both networks: the public model saw all 50000 images) or the CIFAR-10
           test set (seen by neither).
mi         S17. Per-record membership inference on the 2000-image model: members are its 2000 training images,
           non-members the 2000 disjoint training images of results/paperB_20261201/reference_sets. A record a is noised
           to x = a + sigma z, the deterministic sampler is run from sigma to 0, and the score is -|endpoint - a| (the
           multi-step reconstruction the swaps rest on); the one-step score -|D(x; sigma) - a| is the loss baseline.
           Reported: AUC and TPR at FPR 1% and 0.1% (2 of 2000 non-members, so that column is coarse).

    PYTHONPATH=. python -m scripts.mechanism.paperB_e6_experiments {dodson,handover,mi} --out results/paperB_e6_20261203
"""
from __future__ import annotations

import argparse
import json
import pathlib
import types

import numpy as np
import torch

from scripts.mechanism.n3_edm_memorization import RATIO, Exact, edm_sigmas, load_cifar_train, make_net

M = pathlib.Path("/mnt/data/khoitm8/models/edm")
S = M / "subsets/results"
NETS = {"public": M / "edm-cifar10-32x32-cond-vp.pkl",
        "sub500s0": S / "n3_edm_sub500_20261115/train_sub500_s0/00000-cifar10_sub500_s0-cond-ddpmpp-edm-gpus1-batch128-fp32/network-snapshot-010000.pkl",
        "sub2000": S / "n3_edm_sub2000_20261117/train_sub2000_s0/00000-cifar10_sub2000_s0-cond-ddpmpp-edm-gpus1-batch128-fp32/network-snapshot-010000.pkl"}
IND = {"sub500s0": M / "subsets/data/edm_subsets/cifar10_sub500_s0_indices.npy",
       "sub2000": M / "subsets/data/edm_subsets/cifar10_sub2000_s0_indices.npy"}
E1 = pathlib.Path("results/paperB_20261201/reference_sets")
EDM_REPO = "/mnt/data/khoitm8/third_party/edm"
CIFAR = "/mnt/data/khoitm8/datasets/cifar10"


def net(name, dev):
    f, _ = make_net(types.SimpleNamespace(fake_net=False, edm_repo=EDM_REPO, network=str(NETS[name])), dev, None)
    return f


def heun_from(den, x, sig):
    """EDM deterministic Heun from state x at sig[0] down to sig[-1] = 0 (last step Euler)."""
    n = len(sig) - 1
    for i in range(n):
        tc, tn = float(sig[i]), float(sig[i + 1])
        d = (x - den(x, tc)) / tc
        xn = x + (tn - tc) * d
        if i < n - 1:
            xn = x + (tn - tc) * (0.5 * d + 0.5 * (xn - den(xn, tn)) / tn)
        x = xn
    return x


def ref_set(kind, X, lab):
    if kind == "test":
        z = np.load(E1 / "cifar10_test.npz")
        return torch.from_numpy(z["X"]).double(), torch.from_numpy(z["labels"]).long()
    idx = torch.from_numpy(np.load(kind)).long()
    return X[idx], lab[idx]


def on_atom(ex, x):
    v, _ = ex.nearest(x)
    return (v[:, 0] / v[:, 1] < RATIO).cpu()


def latents(n_per_class, seed):
    g = torch.Generator(device="cpu").manual_seed(seed)
    return [torch.randn(n_per_class, 3072, generator=g, dtype=torch.float64) for _ in range(10)]


def run_dodson(a, dev, X, lab):
    sig = edm_sigmas(18)
    nets = {k: net(k, dev) for k in ("public", "sub500s0")}
    refs = {"seen": ref_set(str(IND["sub500s0"]), X, lab), "unseen": ref_set(str(E1 / "sub500s0_disjoint_indices.npy"), X, lab)}
    cfgs = {"sub500 alone": ("sub500s0", "sub500s0"), "public alone": ("public", "public"),
            "sub500 outside, public inside": ("sub500s0", "public"), "public outside, sub500 inside": ("public", "sub500s0")}
    lo, hi = 0.14, 8.4
    out = {k: {"seen": [], "unseen": []} for k in cfgs}
    for c, z in enumerate(latents(a.n_per_class, 0)):
        L = torch.full((len(z),), c, dtype=torch.long, device=dev)
        ex = {r: Exact(Y[l == c].to(dev)) for r, (Y, l) in refs.items()}
        for k, (outer, inner) in cfgs.items():
            den = (lambda o, i: lambda x, s: nets[i](x, s, L) if lo <= s <= hi else nets[o](x, s, L))(outer, inner)
            xe = heun_from(den, z.to(dev) * sig[0], sig)
            for r in refs:
                out[k][r].append(on_atom(ex[r], xe))
        print("class", c, flush=True)
    return {k: {r: float(torch.cat(v).double().mean()) for r, v in d.items()} for k, d in out.items()}


def run_handover(a, dev, X, lab):
    sig = edm_sigmas(18)
    nets = {k: net(k, dev) for k in ("public", "sub2000")}
    refs = {"sub2000 train (seen by both)": ref_set(str(IND["sub2000"]), X, lab), "test set (seen by neither)": ref_set("test", X, lab)}
    res = {}
    for rname, (Y, l) in refs.items():
        res[rname] = {}
        for s in a.levels:
            k = int(np.nonzero(sig[:-1] <= s)[0].min())
            land = {n: [] for n in nets}
            for c, z in enumerate(latents(a.n_per_class, 0)):
                L = torch.full((len(z),), c, dtype=torch.long, device=dev)
                ex = Exact(Y[l == c].to(dev))
                xh = heun_from(lambda x, s_: ex(x, s_), z.to(dev) * sig[0], np.concatenate([sig[:k], [sig[k]]]))
                for n, f in nets.items():
                    xe = heun_from(lambda x, s_: f(x, s_, L), xh, sig[k:])
                    land[n].append(on_atom(ex, xe))
            res[rname][f"{s:g}"] = {"sigma_handover": float(sig[k]),
                                     **{n: float(torch.cat(v).double().mean()) for n, v in land.items()}}
            print(rname, s, res[rname][f"{s:g}"], flush=True)
    return res


def auc_tpr(pos, neg):
    s = np.concatenate([pos, neg]); y = np.concatenate([np.ones(len(pos)), np.zeros(len(neg))])
    order = np.argsort(-s, kind="stable"); y = y[order]
    tpr = np.cumsum(y) / len(pos); fpr = np.cumsum(1 - y) / len(neg)
    auc = float(np.trapezoid(np.concatenate([[0], tpr]), np.concatenate([[0], fpr])))
    at = lambda f: float(tpr[fpr <= f].max()) if np.any(fpr <= f) else 0.0  # noqa: E731
    return {"auc": auc, "tpr@1%": at(0.01), "tpr@0.1%": at(0.001)}


def run_mi(a, dev, X, lab):
    f = net("sub2000", dev)
    mem = torch.from_numpy(np.load(IND["sub2000"])).long()
    non = torch.from_numpy(np.load(E1 / "sub2000_disjoint_indices.npy")).long()
    sig18 = edm_sigmas(18)
    g = torch.Generator(device="cpu").manual_seed(20261203)
    res = {}
    for s in a.mi_sigmas:
        sig = np.concatenate([[s], sig18[(sig18 < s) & (sig18 > 0)], [0.0]])
        scores = {}
        for name, idx in (("member", mem), ("non", non)):
            A, Ll = X[idx].to(dev), lab[idx].to(dev)
            noise = torch.randn(A.shape, generator=g, dtype=torch.float64).to(dev)
            ms, os_ = [], []
            for b in range(0, len(A), 250):
                a_, l_, x = A[b:b + 250], Ll[b:b + 250], A[b:b + 250] + s * noise[b:b + 250]
                den = lambda x_, s_, l_=l_: f(x_, s_, l_)  # noqa: E731
                ms.append((-(heun_from(den, x, sig) - a_).norm(dim=1)).cpu())
                os_.append((-(f(x, s, l_) - a_).norm(dim=1)).cpu())
            scores[name] = (torch.cat(ms).numpy(), torch.cat(os_).numpy())
        res[f"{s:g}"] = {"multi_step": auc_tpr(scores["member"][0], scores["non"][0]),
                         "one_step": auc_tpr(scores["member"][1], scores["non"][1])}
        print(s, res[f"{s:g}"], flush=True)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["dodson", "handover", "mi"])
    ap.add_argument("--out", default="results/paperB_e6_20261203")
    ap.add_argument("--n-per-class", type=int, default=50)
    ap.add_argument("--levels", type=float, nargs="+", default=[1.0, 0.5, 0.2])
    ap.add_argument("--mi-sigmas", type=float, nargs="+", default=[0.2, 0.5, 1.0, 2.0, 5.0])
    a = ap.parse_args()
    dev = torch.device("cuda")
    X, lab = load_cifar_train(CIFAR)
    res = {"dodson": run_dodson, "handover": run_handover, "mi": run_mi}[a.what](a, dev, X, lab)
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    (out / f"{a.what}.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
