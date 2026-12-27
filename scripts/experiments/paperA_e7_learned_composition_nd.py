"""Learned guided label averaging on two training atoms in d dimensions.

See Table tab:learned-composition-nd.

RECONSTRUCTION. The script that wrote results/learned_composition_nd_20261125 is not in the repository
(main.tex TODO "R7 runs"). This file rebuilds it from scripts/theory/learned_composition.py (1-D) and
scripts/theory/learned_composition_2d.py, and from the settings recorded in the archived summaries:

  atoms +-u, u = randn(d, float64, torch CPU Generator.manual_seed(d + 7)) / norm   [reproduces the archived
      u bit for bit for d = 8 and d = 32]
  sources: torch.randn(1024, d, float64, CPU Generator.manual_seed(20261125 + d))   [reproduces the archived
      exact midpoint fractions 0.400390625/0.87890625/0.9970703125 (d=8) and 0.404296875/0.8623046875/0.98828125
      (d=32) at r = 2, 5, 10 with the exact 1-D basins of learned_composition_20261021/exact]
  scalar label y = a ell + h N(0,1), a = +-1, ell = h = 1, B = 1 (queries y = +-B), w_c = 1/sinh^2 1
  MLPVelocity(d, cond_dim = 2 + extra, width 256, depth 4), condition (y*mask, mask), dropout 0.1
  200k steps, batch 2048, AdamW lr 3e-3 wd 0, warm-up + cosine, clip 1 (learned_composition.train)
  variants  cfm_v   velocity, loss mean |v - (a u - x0)|^2           (archived loss scale checked: per-element mean)
            cfm_x_s data prediction, extra input asinh(t x/eps^2) (d features, centred at the tie 0)
            cfm_x_a data prediction, extra inputs asinh(t (x - a_k)/eps^2) for both atoms (2d features;
                    as cfm_x_a of learned_composition_2d.py: centred at the atoms, NOT at the tie)
  arms L1 (r = 0) and L3 at r in (0.9, 2, 5, 10), learned composite (1+w)/2 (m(.,B) + m(.,-B)) - w m_unc,
  integrated by learned_composition.ros2_states (rtol 1e-5; L3 r = 2 also at 1e-7), states at eps = 1e-2..1e-5,
  occupancy within delta of the midpoint 0 / of an atom / of neither; agree_exact = agreement of the
  midpoint indicator with the exact 1-D basin of <x0, u>.

Unverifiable details (sampling order inside a batch, the exact form of the extra inputs, max_iter) follow
the 1-D/2-D scripts. Differences from the archive: field.pt is saved, and an arm whose solver does not
finish is recorded (error, unfinished count) instead of aborting the run.

    python -u -m scripts.experiments.paperA_e7_learned_composition_nd --dim 8 --variant cfm_x_a --seed 2
"""
from __future__ import annotations

import argparse
import copy
import json
import math
import pathlib
import sys
import time

import numpy as np
import torch

from scripts.theory.learned_composition import EPS_OUT, EVAL_RTOL, ros2_states
from src.models.mlp_velocity import MLPVelocity

ELL, H, B, P_DROP = 1.0, 1.0, 1.0, 0.1
WIDTH = 256
N_SRC = 1024
SOURCE_SEED = 20261125
R_L3 = (0.9, 2.0, 5.0, 10.0)
DELTAS = (0.02, 0.05, 0.1)
VARIANTS = ("cfm_v", "cfm_x_s", "cfm_x_a")
OUT = "results/paperA_e7_20261203/learned_composition_nd"
EXACT = pathlib.Path("results/learned_composition_20261021/exact/summary.json")


def w_c(Bv=B):
    return 1.0 / math.sinh(Bv) ** 2


def unit_vector(d):
    g = torch.Generator().manual_seed(d + 7)
    u = torch.randn(d, generator=g, dtype=torch.float64)
    return u / u.norm()


def sources(d):
    return torch.randn(N_SRC, d, generator=torch.Generator().manual_seed(SOURCE_SEED + d), dtype=torch.float64)


class FieldND(torch.nn.Module):
    def __init__(self, variant, d, u):
        super().__init__()
        self.variant, self.d = variant, d
        self.data_pred = variant.startswith("cfm_x")
        self.register_buffer("u", u.float())
        self.n_centres = {"cfm_v": 0, "cfm_x_s": 1, "cfm_x_a": 2}[variant]
        self.net = MLPVelocity(d, cond_dim=2 + d * self.n_centres, width=WIDTH, depth=4)

    def centres(self, x):
        u = self.u.to(x.dtype)
        return {"cfm_v": [], "cfm_x_s": [torch.zeros_like(u)], "cfm_x_a": [-u, u]}[self.variant]

    def forward(self, x, eps, y, cond):
        t = 1 - eps
        c = cond.to(x.dtype)
        feats = [torch.asinh(t * (x - cc) / eps ** 2) for cc in self.centres(x)]
        out = self.net(x, t, torch.cat([y * c, c] + feats, -1))
        if self.data_pred:
            return out, (out - x) / eps
        return x + eps * out, out


def sample_batch(n, d, u, gen, device):
    a = (torch.randint(0, 2, (n, 1), generator=gen, device=device) * 2 - 1).float()
    y = a * ELL + H * torch.randn(n, 1, generator=gen, device=device)
    x0 = torch.randn(n, d, generator=gen, device=device)
    eps = torch.rand(n, 1, generator=gen, device=device).clamp_min(1e-7)
    x1 = a * u[None]
    xt = eps * x0 + (1 - eps) * x1
    cond = torch.rand(n, 1, generator=gen, device=device) > P_DROP
    return dict(x1=x1, y=y, eps=eps, xt=xt, u=x1 - x0, cond=cond)


def train(field, variant, d, steps, batch, lr, seed, device, log_every=1000):
    gen = torch.Generator(device=device).manual_seed(seed)
    opt = torch.optim.AdamW(field.parameters(), lr=lr, weight_decay=0.0)
    warm = min(1000, steps // 10)
    sched = torch.optim.lr_scheduler.LambdaLR(
        opt, lambda k: min(1.0, (k + 1) / warm) * (0.01 + 0.99 * 0.5 * (1 + math.cos(math.pi * k / steps))))
    u = field.u
    curve, run, t0 = [], 0.0, time.time()
    for k in range(steps):
        b = sample_batch(batch, d, u, gen, device)
        m, v = field(b["xt"], b["eps"], b["y"], b["cond"])
        loss = ((m - b["x1"]) ** 2).mean() if field.data_pred else ((v - b["u"]) ** 2).mean()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(field.parameters(), 1.0)
        opt.step(); sched.step()
        if (k + 1) % 50 == 0:
            lv = loss.item()
            if not math.isfinite(lv):
                raise RuntimeError(f"non-finite loss at step {k + 1}")
            run += lv
        if (k + 1) % log_every == 0:
            curve.append({"step": k + 1, "loss": run / (log_every // 50), "seconds": time.time() - t0})
            run = 0.0
            if (k + 1) % (20 * log_every) == 0:
                print(f"  step {k+1} loss {curve[-1]['loss']:.5f} {curve[-1]['seconds']:.0f}s", flush=True)
    return curve


def learned_mean(field, queries, coefs, device):
    net = copy.deepcopy(field).double()
    coef = torch.tensor(coefs, dtype=torch.float64, device=device)[:, None, None]
    K = len(queries)

    def F(x, tau):
        n = x.shape[0]
        y = torch.cat([torch.full((n, 1), 0.0 if q is None else q, dtype=torch.float64, device=device) for q in queries])
        cond = torch.cat([torch.full((n, 1), q is not None, device=device) for q in queries])
        m, _ = net(x.repeat(K, 1), torch.exp(-tau)[:, None].repeat(K, 1), y, cond)
        return (coef * m.view(K, n, -1)).sum(0)
    return F


def exact_basins():
    rows = json.loads(EXACT.read_text())["rows"]
    return {r["r"]: r["basin"] for r in rows if r["arm"] == "E4" and r["B"] == 1.0}


def evaluate(field, d, device, max_iter, smoke=False):
    u = field.u.double()
    x0 = sources(d).to(device)
    if smoke:
        x0 = x0[:64]
    s0 = (x0 @ u).cpu().numpy()
    basins = exact_basins()
    configs = [("L1", 0.0)] + [("L3", r) for r in R_L3]
    rows, finals = [], {}
    for arm, r in (configs[:2] if smoke else configs):
        w = r * w_c()
        queries, coefs = ([B, -B], [0.5, 0.5]) if arm == "L1" else ([B, -B, None], [(1 + w) / 2, (1 + w) / 2, -w])
        bas = basins.get(r) if arm == "L3" else None
        in_basin = np.zeros_like(s0, dtype=bool) if bas is None else (s0 > bas[0]) & (s0 < bas[1])
        row = {"arm": arm, "B": B, "r": r, "w": w, "exact_midpoint_probability_sources": float(in_basin.mean())}
        start = time.time()
        F = learned_mean(field, queries, coefs, device)
        try:
            xs = ros2_states(F, x0, rtol=EVAL_RTOL[0], max_iter=max_iter).permute(2, 0, 1)   # (n_eps, n, d)
            tight = (ros2_states(F, x0, rtol=EVAL_RTOL[1], max_iter=max_iter).permute(2, 0, 1)
                     if (arm == "L3" and r == 2.0) else None)
        except RuntimeError as e:
            row.update(seconds=time.time() - start, error=str(e))
            rows.append(row)
            print(f"  {arm} r={r:g}: FAILED {e} ({row['seconds']:.0f}s)", flush=True)
            continue
        row["seconds"] = time.time() - start
        row["by_eps"] = []
        ib = torch.from_numpy(in_basin).to(device)
        for i, eps in enumerate(EPS_OUT):
            x = xs[i]
            nrm = x.norm(dim=1)
            perp = (x - (x @ u)[:, None] * u[None]).norm(dim=1)
            dat = torch.minimum((x - u).norm(dim=1), (x + u).norm(dim=1))
            e = {"eps": eps, "max_norm": float(nrm.max()), "max_perp_norm": float(perp.max())}
            for dl in DELTAS:
                occ = nrm < dl
                e[f"occ_{dl}"] = float(occ.double().mean())
                e[f"atoms_{dl}"] = float((dat < dl).double().mean())
                e[f"none_{dl}"] = float((~occ & (dat >= dl)).double().mean())
                e[f"agree_exact_{dl}"] = float((occ == ib).double().mean())
                if tight is not None:
                    e[f"occ_{dl}_tight"] = float((tight[i].norm(dim=1) < dl).double().mean())
            row["by_eps"].append(e)
        rows.append(row)
        finals[f"{arm}_r{r:g}"] = xs[-1].cpu().numpy().astype(np.float32)
        print(f"  {arm} r={r:g}: occ_0.05@1e-5 = {row['by_eps'][-1]['occ_0.05']:.4f} none {row['by_eps'][-1]['none_0.05']:.3f}"
              f" exact {row['exact_midpoint_probability_sources']:.4f} ({row['seconds']:.0f}s)", flush=True)
    return rows, finals


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dim", type=int, required=True)
    ap.add_argument("--variant", choices=VARIANTS, required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--steps", type=int, default=200_000)
    ap.add_argument("--batch", type=int, default=2048)
    ap.add_argument("--lr", type=float, default=3e-3)
    ap.add_argument("--max-iter", type=int, default=1_000_000)
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--smoke", action="store_true")
    ap.add_argument("--no-eval", action="store_true")
    ap.add_argument("--eval-only", action="store_true")
    args = ap.parse_args()
    device = "cuda" if torch.cuda.is_available() else "cpu"
    torch.manual_seed(args.seed)
    out = pathlib.Path(args.out) / f"d{args.dim}_{args.variant}_seed{args.seed}"
    out.mkdir(parents=True, exist_ok=True)
    start = time.time()
    u = unit_vector(args.dim)
    field = FieldND(args.variant, args.dim, u).to(device)
    if args.eval_only:
        field.load_state_dict(torch.load(out / "field.pt", map_location=device))
        summary = json.loads((out / "summary.json").read_text())
    else:
        curve = train(field, args.variant, args.dim, args.steps, args.batch, args.lr, args.seed, device)
        torch.save(field.state_dict(), out / "field.pt")
        summary = {"variant": args.variant, "dim": args.dim, "seed": args.seed, "steps": args.steps,
                   "batch": args.batch, "lr": args.lr, "width": WIDTH, "B": B, "w_c": w_c(), "h": H, "ell": ELL,
                   "p_drop": P_DROP, "u": u.tolist(), "curve": curve, "python": sys.version,
                   "torch": torch.__version__, "train_seconds": time.time() - start,
                   "reconstructed_script": "scripts/experiments/paperA_e7_learned_composition_nd.py"}
        (out / "summary.json").write_text(json.dumps(summary, indent=1))
    field.eval()
    if not args.no_eval:
        rows, finals = evaluate(field, args.dim, device, args.max_iter, smoke=args.smoke)
        summary.update(arms=rows, eps_out=EPS_OUT, rtol=EVAL_RTOL, n_sources=N_SRC, source_seed=SOURCE_SEED + args.dim,
                       max_iter=args.max_iter, solver="ROS2 per source (scripts/theory/learned_composition.ros2_states)")
        np.savez_compressed(out / "final_states.npz", **finals)
    summary["seconds"] = time.time() - start
    (out / "summary.json").write_text(json.dumps(summary, indent=1))
    print(f"wrote {out} in {summary['seconds']:.0f}s", flush=True)


if __name__ == "__main__":
    main()
