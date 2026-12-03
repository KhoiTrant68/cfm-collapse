"""Rebuild the N=2000 CIFAR-10 instance of cifar_composition_exact.py (read-only, no download).

Same construction as src.problems.inpainting.InpaintingProblem.create(N=2000, seed=0,
dataset="cifar10"): first 2000 indices of torch.randperm(50000, Generator.manual_seed(0)),
images scaled to [-1, 1] in float32, flattened channel-first; labels = top 16 rows of each
channel. Returns float64 arrays (the solver casts the float32 npz to float64).
"""
from __future__ import annotations

import pathlib
import pickle

import numpy as np
import torch

ROOT = pathlib.Path("/mnt/data/khoitm8/datasets/cifar10/cifar-10-batches-py")
CACHE = pathlib.Path("/mnt/data/khoitm8/cfm-collapse/results/paperA_proofs_20261203/cifar2000_seed0.npz")


def load(cache: bool = True):
    if cache and CACHE.exists():
        d = np.load(CACHE)
        return d["X"].astype(np.float64), d["Y"].astype(np.float64)
    data = []
    for k in range(1, 6):
        with open(ROOT / f"data_batch_{k}", "rb") as f:
            data.append(pickle.load(f, encoding="latin1")["data"])
    raw = np.concatenate(data)                                  # (50000, 3072) uint8, CHW order
    g = torch.Generator().manual_seed(0)
    idx = torch.randperm(raw.shape[0], generator=g)[:2000].numpy()
    x = torch.from_numpy(raw[idx].reshape(-1, 3, 32, 32)).to(torch.float32) / 255.0
    x = x * 2.0 - 1.0
    X = x.flatten(1).numpy()
    Y = x[:, :, :16, :].flatten(1).numpy()
    if cache:
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        np.savez(CACHE, X=X, Y=Y, idx=idx)
    return X.astype(np.float64), Y.astype(np.float64)
