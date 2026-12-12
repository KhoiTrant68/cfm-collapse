"""Least image distance g and largest image norm A of the CIFAR-10 training draws of seeds 0, 1, 2.

The bound on the exact label-noise field at the networks' cutoff eps = 1e-4 (appendix on the kernel
protocol) reads g and A off each draw. The draw of network seed s is the first 2000 indices of
torch.randperm(50000, Generator.manual_seed(s)) of the CIFAR-10 training batches, scaled to [-1, 1] in
float32 and flattened channel-first, as in InpaintingProblem.create(N=2000, seed=s) of
src/problems/inpainting.py. The draws are kept, gitignored, as
results/paperA_e7_20261203/offsupport_sscd/cifar2000_seed{s}.npz (keys X, idx); the SSCD scripts of
scripts/experiments read them from there. A kept draw is used as it is, and checked against the batches
when they are present; a missing draw is rebuilt from the batches (no download; --batches names their
folder when it is not data/cifar-10-batches-py), and --write-draws saves it. Every draw must have the
sha256 that draw_geometry.json records for it, unless --update.

Output: results/paperA_e7_20261203/offsupport_sscd/draw_geometry.json, read by
scripts/checks/verify_paper_numbers.py.

    python -m scripts.theory.paperA_draw_geometry [--batches data/cifar-10-batches-py] [--write-draws] [--update]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import pickle

import numpy as np
import torch

ROOT = pathlib.Path(__file__).resolve().parents[2]
E7 = ROOT / "results/paperA_e7_20261203/offsupport_sscd"
SEEDS = (0, 1, 2)
N = 2000


def read_batches(batches):
    """The 50000 CIFAR-10 training images as uint8 rows in channel-first order."""
    data = []
    for k in range(1, 6):
        with open(batches / f"data_batch_{k}", "rb") as f:
            data.append(pickle.load(f, encoding="latin1")["data"])
    return np.concatenate(data)


def rebuild(raw, seed):
    g = torch.Generator().manual_seed(seed)
    idx = torch.randperm(raw.shape[0], generator=g)[:N].numpy()
    x = torch.from_numpy(raw[idx].reshape(-1, 3, 32, 32)).to(torch.float32) / 255.0
    return (x * 2.0 - 1.0).flatten(1).numpy(), idx


def geometry(X):
    """g with the pair that attains it, and A with the image that attains it."""
    Xd = X.astype(np.float64)
    nx = np.einsum("ij,ij->i", Xd, Xd)
    D = nx[:, None] + nx[None, :] - 2 * Xd @ Xd.T
    np.fill_diagonal(D, np.inf)
    # The Gram form only picks the closest candidates; their distances are then taken directly.
    cand = np.argpartition(D, 16, axis=None)[:16]
    g, i, j = min((float(np.linalg.norm(Xd[a] - Xd[b])), int(min(a, b)), int(max(a, b)))
                  for a, b in zip(*np.unravel_index(cand, D.shape)))
    k = int(nx.argmax())
    return {"g_min": g, "g_pair": [i, j], "a_max": float(np.sqrt(nx[k])), "a_argmax": k}


def sha256(a, dtype):
    return hashlib.sha256(np.ascontiguousarray(a, dtype=dtype).tobytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--batches", type=pathlib.Path, default=None,
                    help="folder with data_batch_1..5 of CIFAR-10 (python version); without it, "
                         "data/cifar-10-batches-py of the checkout is used when present")
    ap.add_argument("--write-draws", action="store_true",
                    help="save the draws rebuilt from the batches as cifar2000_seed{s}.npz")
    ap.add_argument("--update", action="store_true",
                    help="record draws that differ from those draw_geometry.json records")
    args = ap.parse_args()
    batches = args.batches or ROOT / "data/cifar-10-batches-py"
    absent = [f"data_batch_{k}" for k in range(1, 6) if not (batches / f"data_batch_{k}").exists()]
    if args.batches is not None and absent:
        raise SystemExit(f"{batches} lacks the CIFAR-10 batches {', '.join(absent)} (data_batch_1 to data_batch_5)")
    raw = read_batches(batches) if not absent else None
    record = E7 / "draw_geometry.json"
    recorded = ({r["seed"]: r for r in json.loads(record.read_text(encoding="utf-8"))["draws"]}
                if record.exists() else {})
    draws = []
    for s in SEEDS:
        path = E7 / f"cifar2000_seed{s}.npz"
        kept = path.exists()
        if kept:
            z = np.load(path)
            X, idx = z["X"], z["idx"]
            if raw is not None:
                Xb, idxb = rebuild(raw, s)
                if not (np.array_equal(idx, idxb) and np.array_equal(X, Xb)):
                    raise SystemExit(f"{path} differs from the draw of seed {s} rebuilt from {batches}")
            note = f"seed {s}: {path.name}" + (" (matches the batches)" if raw is not None else "")
        else:
            if raw is None:
                raise SystemExit(f"{path} is missing and {batches} has no CIFAR-10 batches; pass --batches")
            X, idx = rebuild(raw, s)
            note = f"seed {s}: rebuilt from the batches" + (f", saved as {path.name}" if args.write_draws else "")
        rec = {"seed": s, "n": int(X.shape[0]), "dim": int(X.shape[1]),
               "x_sha256": sha256(X, np.float32), "idx_sha256": sha256(idx, np.int64), **geometry(X)}
        old = recorded.get(s)
        if old is not None and not args.update and \
                (old.get("x_sha256"), old.get("idx_sha256")) != (rec["x_sha256"], rec["idx_sha256"]):
            raise SystemExit(f"the draw of seed {s} differs from the one {record.relative_to(ROOT)} records; "
                             "pass --update to record it instead")
        if not kept and args.write_draws:
            E7.mkdir(parents=True, exist_ok=True)
            np.savez(path, X=X, idx=idx)
        print(note)
        print(f"  g = {rec['g_min']:.6f} (images {rec['g_pair']}), A = {rec['a_max']:.6f} (image {rec['a_argmax']})")
        draws.append(rec)
    out = {"script": "scripts/theory/paperA_draw_geometry.py",
           "draw": "first 2000 indices of torch.randperm(50000, Generator.manual_seed(seed)) of the CIFAR-10 "
                   "training batches, scaled to [-1, 1] in float32, flattened channel-first",
           "g_min": min(r["g_min"] for r in draws), "a_max": max(r["a_max"] for r in draws), "draws": draws}
    E7.mkdir(parents=True, exist_ok=True)
    (E7 / "draw_geometry.json").write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(f"g = {out['g_min']:.6f}, A = {out['a_max']:.6f} -> {(E7 / 'draw_geometry.json').relative_to(ROOT)}")


if __name__ == "__main__":
    main()
