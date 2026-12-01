"""Paper B, E4 (docs/plan/paperB_gpu_plan_2026-12-01.md): preconditioning null control for rho and rad1.

EDM's denoiser is D(x, sigma) = c_skip(sigma) x + c_out(sigma) F(x, sigma), with c_skip = sd^2 / (sigma^2 + sd^2) -> 1
and c_out -> 0 as sigma -> 0. So any EDM network tends to the identity D = x near sigma = 0, whatever it learned.
This script asks which part of the late-noise quantities of Theorem relerr comes from that parameterisation.

It reruns EDM's 18-step Heun sampler with the same latents as scripts/mechanism/n3_directional_q.py (same generator,
batch order and dtype; the stored n1/err of that script's runs are compared when --compare is given) and records at
every x_k, with y1 the endpoint's nearest training image of the class and m* the exact posterior mean:

  n1     |x - y1|
  err    |D_theta - m*|            rho  = err / n1       rad1  = <(x-y1)/n1, D_theta - y1> / n1
  err0   |x - m*|                  rho0 = err0 / n1      rad0  = 1 identically (D = x; recorded as a check)
  errS   |c_skip x - m*|           rhoS = errS / n1      radS  = <(x-y1)/n1, c_skip x - y1> / n1   (F = 0)
  dskip  |D_theta - c_skip x| = |c_out F|, the part of the output the network actually learns
  cskip  c_skip(sigma)

Off-atom: d1/d2 >= 1/3 at the endpoint, as everywhere in the paper.

    PYTHONPATH=. python -u -m scripts.mechanism.paperB_null_control --network <pkl> --edm-repo <edm> \
        --cifar-root <dir> [--indices <npy>] --n-per-class 100 --out <dir> [--compare <stored q_per_sample.npz>]
    PYTHONPATH=. python -m scripts.mechanism.paperB_null_control --summarize <dir> [<dir> ...]
"""
from __future__ import annotations

import argparse
import json
import pathlib
import pickle
import sys
import time

import numpy as np
import torch

from scripts.mechanism.n3_edm_memorization import RATIO, Exact, edm_sigmas, load_cifar_train

KEYS = ("n1", "err", "rad1", "err0", "rad0", "errS", "radS", "dskip")


def run(a):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    X, lab = load_cifar_train(a.cifar_root)
    if a.indices:
        idx = torch.from_numpy(np.load(a.indices)).long(); X, lab = X[idx], lab[idx]
    X, lab = X.to(device), lab.to(device)
    classes = sorted(int(c) for c in lab.unique())
    exact = {c: Exact(X[lab == c]) for c in classes}
    sys.path.insert(0, str(pathlib.Path(a.edm_repo).resolve()))
    import dnnlib  # noqa: E402
    with dnnlib.util.open_url(a.network) as fh:
        net = pickle.load(fh)["ema"].to(device).eval()
    sd = float(net.sigma_data)

    def f(c, sigma, x):  # same call as n3_directional_q.make_f (float32 network, float64 out)
        cl = torch.nn.functional.one_hot(torch.full((len(x),), c, device=device), net.label_dim).float()
        s = torch.full((len(x),), float(sigma), device=device)
        return net(x.float().view(-1, 3, 32, 32), s, cl).reshape(len(x), -1).double()

    sig = edm_sigmas(a.steps)
    out = {k: [] for k in KEYS + ("label", "d1", "d2")}
    gen = torch.Generator(device="cpu").manual_seed(a.seed)
    t0 = time.time()
    with torch.no_grad():
        for c in classes:
            ex = exact[c]
            for b0 in range(0, a.n_per_class, a.batch):
                B = min(a.batch, a.n_per_class - b0)
                x = (torch.randn(B, X.shape[1], generator=gen, dtype=torch.float64) * sig[0]).to(device)
                xs, Ds = [], []
                for i in range(a.steps):
                    xs.append(x)
                    tc, tn = sig[i], sig[i + 1]
                    Dk = f(c, tc, x); Ds.append(Dk)
                    d = (x - Dk) / tc
                    xn = x + (tn - tc) * d
                    if i < a.steps - 1:
                        Dt = f(c, tn, xn)
                        xn = x + (tn - tc) * (0.5 * d + 0.5 * (xn - Dt) / tn)
                    x = xn
                dv, di = ex.nearest(x)
                y1 = ex.Y[di[:, 0]]
                rec = {k: torch.full((B, a.steps), float("nan"), dtype=torch.float64) for k in KEYS}
                for i in range(a.steps):
                    s = sig[i]; xk = xs[i]; Dx = Ds[i]; cs = sd ** 2 / (s ** 2 + sd ** 2)
                    m = ex(xk, s)
                    e1 = xk - y1; n1 = e1.norm(dim=1).clamp_min(1e-30); eh = e1 / n1[:, None]
                    S = cs * xk
                    rec["n1"][:, i] = n1.cpu()
                    rec["err"][:, i] = (Dx - m).norm(dim=1).cpu()
                    rec["rad1"][:, i] = ((eh * (Dx - y1)).sum(1) / n1).cpu()
                    rec["err0"][:, i] = (xk - m).norm(dim=1).cpu()
                    rec["rad0"][:, i] = ((eh * (xk - y1)).sum(1) / n1).cpu()
                    rec["errS"][:, i] = (S - m).norm(dim=1).cpu()
                    rec["radS"][:, i] = ((eh * (S - y1)).sum(1) / n1).cpu()
                    rec["dskip"][:, i] = (Dx - S).norm(dim=1).cpu()
                for k in KEYS:
                    out[k].append(rec[k])
                out["label"].append(torch.full((B,), c)); out["d1"].append(dv[:, 0].cpu()); out["d2"].append(dv[:, 1].cpu())
            print(f"  class {c} done, {time.time() - t0:.0f}s", flush=True)
    o = pathlib.Path(a.out); o.mkdir(parents=True, exist_ok=True)
    arr = {k: torch.cat(v).numpy() for k, v in out.items()}
    arr["sigma"] = np.asarray(sig[:a.steps]); arr["cskip"] = sd ** 2 / (arr["sigma"] ** 2 + sd ** 2)
    np.savez_compressed(o / "null_per_sample.npz", **arr)
    info = {"network": a.network, "indices": a.indices, "n_per_class": a.n_per_class, "batch": a.batch,
            "steps": a.steps, "seed": a.seed, "sigma_data": sd, "seconds": time.time() - t0,
            "off_atom_frac": float(np.mean(arr["d1"] / arr["d2"] >= RATIO))}
    if a.compare:
        z = np.load(a.compare)
        same_lab = bool(np.array_equal(z["label"], arr["label"]))
        info["compare"] = {"file": a.compare, "labels_equal": same_lab,
                           "max_rel_diff_n1": float(np.nanmax(np.abs(z["n1"] - arr["n1"]) / z["n1"])),
                           "max_abs_diff_rho": float(np.nanmax(np.abs(z["err"] / z["n1"] - arr["err"] / arr["n1"]))),
                           "max_abs_diff_rad1": float(np.nanmax(np.abs(z["rad1"] - arr["rad1"]))),
                           "offatom_equal": bool(np.array_equal(z["d1"] / z["d2"] >= RATIO, arr["d1"] / arr["d2"] >= RATIO))}
    (o / "null_run.json").write_text(json.dumps(info, indent=1))
    print(json.dumps(info, indent=1))


def q(v):
    v = v[np.isfinite(v)]
    return "n/a" if v.size == 0 else f"{np.median(v):.3f} [{np.quantile(v, .25):.3f}, {np.quantile(v, .75):.3f}]"


def summarize(dirs):
    L = ["# E4: preconditioning null control (rho and rad1 of D_theta vs the null denoisers)", "",
         "Generated by `scripts/mechanism/paperB_null_control.py --summarize`. Medians [25%, 75%] over samples. "
         "rho = |D - m*|/n1, rad1 = <(x-y1)/n1, D-y1>/n1 with y1 the endpoint's nearest training image. "
         "Null denoisers: D = x (rho0; rad0 = 1 identically) and D = c_skip x, the EDM parameterisation with F = 0 "
         "(rhoS, radS). |c_out F| = |D_theta - c_skip x| is the part the network learns, relative to n1. "
         "Off-atom: d1/d2 >= 1/3.", ""]
    for dname in dirs:
        d = pathlib.Path(dname)
        z = np.load(d / "null_per_sample.npz"); info = json.loads((d / "null_run.json").read_text())
        off = z["d1"] / z["d2"] >= RATIO
        L += [f"## {d.name} (n = {len(off)}, off-atom {off.mean():.3f})", ""]
        if "compare" in info:
            L += [f"Same latents as `{info['compare']['file']}`: " + ", ".join(f"{k} = {v}" for k, v in info["compare"].items()
                                                                              if k != "file"), ""]
        for gname, g in (("on-atom", ~off), ("off-atom", off)):
            if g.sum() == 0:
                continue
            L += [f"{gname} (n = {int(g.sum())})", "",
                  "| k | sigma | c_skip | rho (net) | rho0 (D=x) | rhoS (c_skip x) | rad1 (net) | radS | |c_out F|/n1 |",
                  "|---|---|---|---|---|---|---|---|---|"]
            for i in range(8, len(z["sigma"])):
                n = z["n1"][g, i]
                L.append(f"| {i} | {z['sigma'][i]:.3g} | {z['cskip'][i]:.4f} | {q(z['err'][g, i] / n)} | "
                         f"{q(z['err0'][g, i] / n)} | {q(z['errS'][g, i] / n)} | {q(z['rad1'][g, i])} | "
                         f"{q(z['radS'][g, i])} | {q(z['dskip'][g, i] / n)} |")
            L.append("")
        L += [f"check: max |rad0 - 1| = {np.nanmax(np.abs(z['rad0'] - 1)):.2e}", ""]
    text = "\n".join(L)
    pathlib.Path(dirs[0]).parent.joinpath("NULL_CONTROL.md").write_text(text)
    print(text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--network"); ap.add_argument("--edm-repo"); ap.add_argument("--cifar-root", default="data")
    ap.add_argument("--indices"); ap.add_argument("--n-per-class", type=int, default=100)
    ap.add_argument("--batch", type=int, default=25); ap.add_argument("--steps", type=int, default=18)
    ap.add_argument("--seed", type=int, default=0); ap.add_argument("--out"); ap.add_argument("--compare")
    ap.add_argument("--summarize", nargs="+", metavar="DIR")
    a = ap.parse_args()
    if a.summarize:
        return summarize(a.summarize)
    if not (a.out and a.network and a.edm_repo):
        ap.error("--out, --network and --edm-repo are required")
    run(a)


if __name__ == "__main__":
    main()
