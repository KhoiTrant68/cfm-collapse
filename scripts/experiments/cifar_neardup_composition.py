"""Guided label averaging with the exact field at a near-duplicate CIFAR-10 pair (panel 2026-12-10, item S25).

The composition example of the paper (results/cifar_composition_replay) uses pairs of distinct images in the
seed-0 draw of 2000 CIFAR-10 training images. No pair of that draw has SSCD cosine above 0.85: its most
similar pair under SSCD is 1491/1514 (cosine 0.805, one of the eight selected pairs), and its pixel-closest
pairs have cosine at most 0.50. This script adds a pair more similar than any pair of the draw.

Pair selection (fixed before any composition run):
  * all 50000 CIFAR-10 training images are embedded with SSCD (sscd_disc_mixup, 32 -> 224 bilinear, ImageNet
    normalisation, L2-normalised, as in paperA_e7_offsupport_sscd.py);
  * candidate pairs: each image with its SSCD nearest neighbour, cosine > 0.85, not pixel-identical;
  * kept: pairs with exactly one member in the seed-0 draw, ordered by cosine. The two highest are
    (train 32496 in the draw, train 24236 not in it; cosine 0.960, pixel distance 7.22, both class 4) and
    (train 17988 in the draw, train 3655 not in it; cosine 0.932, pixel distance 8.18, both class 6).
  For each, the instance is the seed-0 draw plus the partner (N = 2001), i.e. the draw in which one record
  has a near-duplicate. Atoms are the images in [-1, 1]^3072, labels their top halves (rows 0-15 of each
  channel), as in the paper's instance.

Composition: scripts.theory.cifar_composition_exact at the pair, B = 1, 512 sources of the common pool
(seed 20261105), w / w_c in {0, 0.5, 0.9, 1.1, 2, 5, 10}, the baseline tolerances of the paper's runs
(rtol 1e-6, atol 1e-9, hand-off 1e-12), and for the first pair a tightened run (rtol 1e-8, atol 1e-11) at
{0.9, 1.1, 2, 5}.

Scoring of the blend (the midpoint z = (a + b) / 2 at which a midpoint trajectory ends):
  * SSCD cosine of z to a and to b, and its largest cosine to any other training image of the instance;
  * thresholds: 0.5 and the 0.95 / 0.99 quantiles of the held-out null of paperA_sscd_threshold.py;
  * the pixel ratio test of App. F.1 (nearest training image within 1/3 of the second nearest): at z the
    two nearest images are a and b, both at distance r, so the test calls z off-support.
  The same scores are given for the midpoints of the paper's eight selected pairs (distinct images).

    CUDA_VISIBLE_DEVICES=6 PYTHONPATH=. /mnt/data/khoitm8/envs/bench/bin/python \
        scripts/experiments/cifar_neardup_composition.py
Output: results/cifar_composition_neardup_20261210/{summary.json, SUMMARY.md, pair_*.json, data_*.npz}
"""
from __future__ import annotations

import json
import pathlib
import pickle
import subprocess
import sys

import numpy as np
import torch

ROOT = pathlib.Path(__file__).resolve().parents[2]  # the checkout this script is in
sys.path.insert(0, str(ROOT / "scripts/experiments"))
from paperA_e7_offsupport_sscd import SSCD, embed  # noqa: E402

OUT = ROOT / "results/cifar_composition_neardup_20261210"
DRAW = ROOT / "results/paperA_e7_20261203/offsupport_sscd/cifar2000_seed0.npz"
BATCHES = pathlib.Path("/mnt/data/khoitm8/datasets/cifar10/cifar-10-batches-py")
THRESH = ROOT / "results/paperA_sscd_threshold_20261206/summary.json"
REPLAY = ROOT / "results/cifar_composition_replay/summary.json"
PY = sys.executable  # the solver runs under the interpreter that runs this script
RATIOS = ["0", "0.5", "0.9", "1.1", "2", "5", "10"]
SELECTED = [(292, 1938), (1491, 1514), (158, 230), (1578, 1677), (81, 819), (1104, 1984), (1315, 1877),
            (17, 678)]


def load_train():
    A, L = [], []
    for k in range(1, 6):
        with open(BATCHES / f"data_batch_{k}", "rb") as f:
            d = pickle.load(f, encoding="bytes")
        A.append(d[b"data"]); L += d[b"labels"]
    return np.concatenate(A).astype(np.float32) / 255.0 * 2 - 1, np.array(L)


def select_pairs(A, F, indraw, dev, thr=0.85):
    """SSCD nearest-neighbour pairs with cosine > thr, not pixel-identical, exactly one member in the draw."""
    Fd = F.to(dev)
    cand = {}
    for s in range(0, len(A), 2048):
        S = Fd[s:s + 2048] @ Fd.T
        S[torch.arange(S.shape[0]), torch.arange(s, s + S.shape[0])] = -1
        v, j = S.max(1)
        for a in (v > thr).nonzero().squeeze(1).tolist():
            key = (min(s + a, j[a].item()), max(s + a, j[a].item()))
            cand[key] = v[a].item()
    rows = []
    for (a, b), c in cand.items():
        dpx = float(np.linalg.norm(A[a] - A[b]))
        if dpx > 0 and indraw[a] != indraw[b]:
            rows.append({"in_draw": int(a if indraw[a] else b), "partner": int(b if indraw[a] else a),
                         "sscd_cos": c, "pixel_dist": dpx})
    rows.sort(key=lambda r: -r["sscd_cos"])
    return rows, len(cand)


def score_midpoint(X, i, j, F, thr):
    """SSCD and pixel scores of z = (X[i] + X[j]) / 2 against the instance X (F: SSCD features of X)."""
    z = 0.5 * (X[i] + X[j])
    d = np.sqrt(np.maximum(((X - z) ** 2).sum(1), 0))
    o = np.argsort(d)
    return {"cos_a": float(F["z"] @ F["X"][i]), "cos_b": float(F["z"] @ F["X"][j]),
            "cos_ab": float(F["X"][i] @ F["X"][j]),
            "max_cos_other": float(np.delete(F["X"] @ F["z"], [i, j]).max()),
            "pixel_d1": float(d[o[0]]), "pixel_d2": float(d[o[1]]), "pixel_nearest_two": [int(o[0]), int(o[1])],
            "ratio_test_off_support": bool(d[o[0]] > d[o[1]] / 3),
            "copy_of_both": {k: bool(min(float(F["z"] @ F["X"][i]), float(F["z"] @ F["X"][j])) > c)
                             for k, c in thr.items()}}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = torch.jit.load(SSCD, map_location=dev).eval()
    A, L = load_train()
    draw = np.load(DRAW)
    X0, idx = draw["X"].astype(np.float32), draw["idx"]
    assert np.abs(A[idx] - X0).max() == 0, "seed-0 draw does not match the training batches"
    indraw = np.zeros(len(A), bool); indraw[idx] = True
    F = embed(model, A, dev)
    pairs, n_cand = select_pairs(A, F, indraw, dev)
    t = json.loads(THRESH.read_text())["calibrated"]
    thr = {"0.5": 0.5, "q0.95": t["0.95"]["threshold"], "q0.99": t["0.99"]["threshold"]}
    res = {"script": "scripts/experiments/cifar_neardup_composition.py", "n_candidate_pairs": n_cand,
           "candidates_one_in_draw_top10": pairs[:10], "thresholds": thr, "pairs": []}
    for rank, p in enumerate(pairs[:2]):
        pos = int(np.nonzero(idx == p["in_draw"])[0][0])
        X = np.concatenate([X0, A[p["partner"]][None]])
        Y = X.reshape(-1, 3, 32, 32)[:, :, :16, :].reshape(len(X), -1)
        data = OUT / f"data_seed0_plus_train{p['partner']}.npz"
        np.savez(data, X=X.astype(np.float64), Y=Y.astype(np.float64),
                 idx=np.concatenate([idx, [p["partner"]]]))
        i, j = pos, len(X) - 1
        runs = {"main": ["--ratios", *RATIOS, "--out", str(OUT / "main")]}
        if rank == 0:
            runs["rtol1e-8"] = ["--ratios", "0.9", "1.1", "2", "5", "--rtol", "1e-8", "--atol", "1e-11",
                                "--out", str(OUT / "rtol1e-8")]
        rec = dict(p, instance_index_in_draw=i, instance_index_partner=j, data=str(data.relative_to(ROOT)),
                   class_in_draw=int(L[p["in_draw"]]), class_partner=int(L[p["partner"]]), runs={})
        for name, extra in runs.items():
            cmd = [PY, "-u", "-m", "scripts.theory.cifar_composition_exact", "--data", str(data), "--pair",
                   str(i), str(j), "--B", "1", "--sources", "512", *extra]
            done = pathlib.Path(extra[-1]) / f"pair_{i}_{j}_B1.json"
            prev = json.loads(done.read_text()) if done.exists() else None
            k = extra.index("--ratios") + 1
            want = []
            while k < len(extra) and not extra[k].startswith("--"):
                want.append(float(extra[k])); k += 1
            if (prev and prev["sources"] == 512 and prev["B"] == 1.0
                    and [r["ratio"] for r in prev["rows"]] == want
                    and prev["rtol"] == (1e-8 if "--rtol" in extra else 1e-6)
                    and prev["atol"] == (1e-11 if "--atol" in extra else 1e-9) and prev["handoff"] == 1e-12):
                print("reusing finished run", done, flush=True)
            else:
                print(" ".join(cmd), flush=True)
                subprocess.run(cmd, check=True, cwd=ROOT)
            out = json.loads(done.read_text())
            rec["runs"][name] = {"r": out["r"], "margin_sq": out["margin_sq"], "dy2": out["dy2"], "h": out["h"],
                                 "w_c": out["w_c"], "rtol": out["rtol"], "atol": out["atol"],
                                 "handoff": out["handoff"],
                                 "rows": [{"ratio": r["ratio"], "midpoint": r["midpoint"],
                                           "pair_atoms": r["pair_atoms"], "unresolved": r["unresolved"],
                                           "other_atoms": 1 - r["midpoint"] - r["pair_atoms"] - r["unresolved"],
                                           "seconds": r["seconds"]} for r in out["rows"]]}
        fX = embed(model, X, dev).numpy()
        fz = embed(model, 0.5 * (X[i] + X[j])[None], dev).numpy()[0]
        rec["blend_scores"] = score_midpoint(X.astype(np.float64), i, j, {"X": fX, "z": fz}, thr)
        res["pairs"].append(rec)
    # the paper's eight selected pairs (distinct images in the seed-0 draw), for contrast
    fX0 = embed(model, X0, dev).numpy()
    S = fX0 @ fX0.T
    np.fill_diagonal(S, -1)
    a, b = np.unravel_index(int(S.argmax()), S.shape)
    iu = np.triu_indices(len(X0), 1)
    res["draw_most_similar_pair"] = {"pair": sorted([int(a), int(b)]), "sscd_cos": float(S[a, b]),
                                     "pairs_above_0.5": int((S[iu] > 0.5).sum()),
                                     "pairs_above_0.85": int((S[iu] > 0.85).sum())}
    sel = []
    for i, j in SELECTED:
        fz = embed(model, 0.5 * (X0[i] + X0[j])[None], dev).numpy()[0]
        sel.append(dict(pair=[i, j], **score_midpoint(X0.astype(np.float64), i, j, {"X": fX0, "z": fz}, thr)))
    res["selected_pairs_of_the_paper"] = sel
    (OUT / "summary.json").write_text(json.dumps(res, indent=1))
    lines = ["# Exact guided label averaging at a near-duplicate CIFAR-10 pair (B = 1, 512 sources)", "",
             f"Thresholds: {thr}", ""]
    for rec in res["pairs"]:
        lines += [f"## train {rec['in_draw']} (draw) + train {rec['partner']} (added): SSCD cos "
                  f"{rec['sscd_cos']:.3f}, pixel distance {rec['pixel_dist']:.2f}", ""]
        for name, run in rec["runs"].items():
            lines += [f"{name}: r = {run['r']:.3f}, margin^2 = {run['margin_sq']:.1f}, h = {run['h']:.3f}", "",
                      "| w/w_c | midpoint | pair atoms | other atoms | unresolved |", "|---|---|---|---|---|"]
            lines += [f"| {r['ratio']:g} | {r['midpoint']:.3f} | {r['pair_atoms']:.3f} | {r['other_atoms']:.3f} | "
                      f"{r['unresolved']:.3f} |" for r in run["rows"]]
            lines.append("")
        lines += [f"blend: {json.dumps(rec['blend_scores'])}", ""]
    lines += ["## Midpoints of the paper's eight selected pairs", ""]
    lines += [f"- {s['pair']}: cos_a {s['cos_a']:.3f}, cos_b {s['cos_b']:.3f}, cos_ab {s['cos_ab']:.3f}, "
              f"copy of both {s['copy_of_both']}" for s in sel]
    (OUT / "SUMMARY.md").write_text("\n".join(lines) + "\n")
    (OUT / "STATUS").write_text("COMPLETE\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
