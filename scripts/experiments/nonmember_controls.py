"""Non-member controls for the CIFAR-10 off-support instruments (panel 2026-12-10, items S22 and S23).

Generated samples (as in App. F.1): the 768 samples per network at eps = 1e-4 of the second integration
(results/cifar_offatom_midpoints_20261125), networks h in {4, 6}, seeds 0-2, each trained on its own draw of
2000 CIFAR-10 training images. Per-sample SSCD cosines are read from per_sample.npz of
paperA_e7_offsupport_sscd.py: nn_sim (largest cosine to a training image), cos_a, cos_b (to the two images of
the pair whose pixel segment is nearest the sample, among its 32 nearest training images) and cos_mid (to
that pair's pixel average). Off-support: nearest pixel distance d1 > d2 / 3 (d2 the second nearest).

Non-members: the 10000 CIFAR-10 test images, in no training draw, scored against each of the three draws
with exactly the same instruments:
  * ratio test: d1 > d2 / 3 ("off-support");
  * SSCD copy: nn_sim > c;
  * pair-average statistic: cos_mid > c and cos_mid > max(cos_a, cos_b), with the pair chosen as for the
    samples (nearest pixel segment among the 32 nearest training images);
  * pixel targets of Table 9: d_mid <= d1/3 and <= d1/2 (nearest pair midpoint among the 32 nearest),
    d_hull <= d1/3 (convex hull of the 32 nearest, the same nonnegative least squares as
    paperA_table9_offsupport_targets.py).
Thresholds c: 0.5 and the 0.95 and 0.99 quantiles of the pooled held-out null of paperA_sscd_threshold.py
(the largest cosine of a test image to a draw).

S22 asks for the joint share of samples that are off-support AND not SSCD copies, with an interval, and for
the ratio test on non-members. S23 asks for a non-member baseline of the pair-average statistic.

Intervals: Wilson 95%. Samples: pooled over the three seeds of a bandwidth. The samples of a network share 16
sources at each of 48 conditions, so the Wilson interval treats clustered samples as independent; the
per-seed shares are listed next to it and show the spread across networks. Test images: per draw
(n = 10000); the pooled share over the three draws reuses the same images and is given without an interval.

Calibration identity: the thresholds q0.95 and q0.99 are quantiles of the largest cosine of these same test
images to these same draws, so the test images' "copy" share (and with it "off_and_not_copy_of_all") at those
thresholds is 0.05 and 0.01 by construction. They are kept as a consistency check, not as measurements; the
ratio test, the pair-average statistic and the pixel targets on test images are not fixed by the calibration.
"pair_average_nofloor" is the same comparison without the cosine floor (cos_mid > max(cos_a, cos_b)), the
literal form of the reviewer's question 4. The joint statistic factors as "floor_among_off" (cos_mid > c) times
"nearer_given_floor_among_off" (cos_mid > max(cos_a, cos_b) among those above the floor); comparing the two
factors between samples and test images says which factor the contrast comes from.

    CUDA_VISIBLE_DEVICES=6 PYTHONPATH=. /mnt/data/khoitm8/envs/bench/bin/python scripts/experiments/nonmember_controls.py
Output: results/nonmember_controls_20261210/{summary.json, SUMMARY.md, test_per_draw.npz}
"""
from __future__ import annotations

import json
import pathlib
import pickle
import sys

import numpy as np
import torch

ROOT = pathlib.Path(__file__).resolve().parents[2]  # the checkout this script is in
sys.path.insert(0, str(ROOT / "scripts/experiments"))
from paperA_e7_offsupport_sscd import SSCD, embed, wilson  # noqa: E402
from paperA_table9_offsupport_targets import hull_weights  # noqa: E402

E7 = ROOT / "results/paperA_e7_20261203/offsupport_sscd"
SRC = ROOT / "results/cifar_offatom_midpoints_20261125"
TEST = pathlib.Path("/mnt/data/khoitm8/datasets/cifar10/cifar-10-batches-py/test_batch")
THRESH = ROOT / "results/paperA_sscd_threshold_20261206/summary.json"
OUT = ROOT / "results/nonmember_controls_20261210"
K = 32


def sh(mask, denom=None):
    k = int(np.sum(mask)); n = int(np.size(mask) if denom is None else denom)
    return {"k": k, "n": n, "share": k / n if n else float("nan"), "wilson95": wilson(k, n)}


@torch.no_grad()
def pixel_targets(T, X, dev, bs=500):
    """For each row of T: d1, d2 over X, and over its K nearest rows of X: the nearest-segment pair, d_mid
    (nearest pair midpoint), d_seg; all in float64 on the device (formulas of paperA_table9)."""
    Xd = torch.from_numpy(X).to(dev, torch.float64)
    xx = (Xd ** 2).sum(1)
    iu = torch.triu_indices(K, K, 1, device=dev)
    out = {k: [] for k in ("d1", "d2", "d_mid", "d_seg", "pair", "nb")}
    for s in range(0, len(T), bs):
        Td = torch.from_numpy(T[s:s + bs]).to(dev, torch.float64)
        D2 = ((Td ** 2).sum(1)[:, None] + xx[None] - 2 * Td @ Xd.T).clamp_min(0)
        Dk, nb = D2.topk(K, dim=1, largest=False)
        A = Xd[nb]                                                    # (b, K, d)
        G = A @ A.transpose(1, 2)                                     # (b, K, K)
        b = (A @ Td[:, :, None]).squeeze(2)                           # (b, K)
        x2 = (Td ** 2).sum(1)[:, None, None]
        gd = torch.diagonal(G, dim1=1, dim2=2)
        dm2 = x2 - (b[:, :, None] + b[:, None, :]) + (gd[:, :, None] + 2 * G + gd[:, None, :]) / 4
        uu = gd[:, :, None] - 2 * G + gd[:, None, :]
        uu = uu + torch.eye(K, device=dev, dtype=uu.dtype)[None] * (uu == 0)
        t = ((b[:, None, :] - b[:, :, None] - G + gd[:, :, None]) / uu).clamp(0, 1)
        ds2 = (x2 - 2 * ((1 - t) * b[:, :, None] + t * b[:, None, :]) + (1 - t) ** 2 * gd[:, :, None]
               + 2 * t * (1 - t) * G + t ** 2 * gd[:, None, :])
        dmu, dsu = dm2[:, iu[0], iu[1]], ds2[:, iu[0], iu[1]]
        js = dsu.argmin(1)
        p, q = iu[0][js], iu[1][js]
        out["d1"].append(Dk[:, 0].sqrt()); out["d2"].append(Dk[:, 1].sqrt())
        out["d_mid"].append(dmu.min(1).values.clamp_min(0).sqrt())
        out["d_seg"].append(dsu.gather(1, js[:, None]).squeeze(1).clamp_min(0).sqrt())
        out["pair"].append(torch.stack([nb.gather(1, p[:, None]).squeeze(1), nb.gather(1, q[:, None]).squeeze(1)], 1))
        out["nb"].append(nb)
    return {k: torch.cat(v).cpu().numpy() for k, v in out.items()}


def hull_dist(T, X, nb):
    d = np.empty(len(T))
    for n in range(len(T)):
        A = X[nb[n]]; x = T[n]
        lam = hull_weights(A, x)
        d[n] = np.linalg.norm(x - lam @ A)
    return d


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    dev = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = torch.jit.load(SSCD, map_location=dev).eval()
    t = json.loads(THRESH.read_text())["calibrated"]
    thr = {"0.5": 0.5, "q0.95": t["0.95"]["threshold"], "q0.99": t["0.99"]["threshold"]}
    ps = dict(np.load(E7 / "per_sample.npz"))
    res = {"script": "scripts/experiments/nonmember_controls.py", "thresholds": thr, "samples": {}, "test": {},
           "notes": {"calibration_identity": "test-image copy and off_and_not_copy shares at q0.95/q0.99 are fixed "
                     "by the calibration of those thresholds on the same test images",
                     "clustering": "samples share 16 sources at each of 48 conditions per network; see per_seed"}}

    # ---- generated samples: off-support, joint off-support-and-not-copy, pair-average statistic
    for h in (4, 6):
        keys = [f"h{h}_s{s}" for s in (0, 1, 2)]
        off = np.concatenate([ps[f"{k}_off"] for k in keys])
        nn = np.concatenate([ps[f"{k}_nn_sim"] for k in keys])
        end = np.concatenate([np.maximum(ps[f"{k}_cos_a"], ps[f"{k}_cos_b"]) for k in keys])
        mid = np.concatenate([ps[f"{k}_cos_mid"] for k in keys])
        z = [np.load(SRC / f"exp3_cifar_heff_h{h}_s{s}_ckpt_60000.npz") for s in (0, 1, 2)]
        d1 = np.concatenate([zz["d1_2"] for zz in z]); d2 = np.concatenate([zz["d2_2"] for zz in z])
        assert np.array_equal(off, d1 > d2 / 3)
        r = {"n": int(off.size), "off_support": sh(off)}
        for name, c in thr.items():
            r[f"c={name}"] = {"threshold": c,
                              "off_and_not_copy_of_all": sh(off & (nn <= c)),
                              "not_copy_among_off": sh((nn <= c)[off]),
                              "pair_average_among_off": sh(((mid > c) & (mid > end))[off]),
                              "pair_average_among_on": sh(((mid > c) & (mid > end))[~off]),
                              "floor_among_off": sh((mid > c)[off]),
                              "nearer_given_floor_among_off": sh((mid > end)[off & (mid > c)])}
        n_s = [len(ps[f"{k}_off"]) for k in keys]
        cut = np.cumsum([0] + n_s)
        r["per_seed"] = {f"seed{s}": {"off_support": float(off[cut[s]:cut[s + 1]].mean()),
                                       **{f"off_and_not_copy_of_all_c={name}":
                                          float((off & (nn <= c))[cut[s]:cut[s + 1]].mean()) for name, c in thr.items()}}
                         for s in (0, 1, 2)}
        r["pair_average_nofloor_among_off"] = sh((mid > end)[off])
        r["pair_average_nofloor_among_on"] = sh((mid > end)[~off])
        res["samples"][str(h)] = r

    # ---- non-members: CIFAR-10 test images against each training draw
    with open(TEST, "rb") as f:
        T = pickle.load(f, encoding="bytes")[b"data"].astype(np.float32) / 255.0 * 2 - 1
    fT = embed(model, T, dev)
    npz = {}
    pooled = {}
    for s in (0, 1, 2):
        X = np.load(E7 / f"cifar2000_seed{s}.npz")["X"].astype(np.float32)
        fX = embed(model, X, dev)
        px = pixel_targets(T.astype(np.float64), X.astype(np.float64), dev)
        d_hull = hull_dist(T.astype(np.float64), X.astype(np.float64), px["nb"])
        nn = (fT @ fX.T).max(1).values.numpy()
        pa, pb = px["pair"][:, 0], px["pair"][:, 1]
        cos_a = (fT * fX[pa]).sum(1).numpy(); cos_b = (fT * fX[pb]).sum(1).numpy()
        fM = embed(model, 0.5 * (X[pa] + X[pb]), dev)
        cos_m = (fT * fM).sum(1).numpy()
        end = np.maximum(cos_a, cos_b)
        off = px["d1"] > px["d2"] / 3
        r = {"n": len(T), "off_support": sh(off),
             "near_midpoint_1/3_among_off": sh((px["d_mid"] <= px["d1"] / 3)[off]),
             "near_midpoint_1/2_among_off": sh((px["d_mid"] <= px["d1"] / 2)[off]),
             "near_hull_1/3_among_off": sh((d_hull <= px["d1"] / 3)[off]),
             "median_d1": float(np.median(px["d1"]))}
        for name, c in thr.items():
            r[f"c={name}"] = {"copy": sh(nn > c), "off_and_not_copy_of_all": sh(off & (nn <= c)),
                              "pair_average_among_off": sh(((cos_m > c) & (cos_m > end))[off]),
                              "pair_average_among_all": sh((cos_m > c) & (cos_m > end)),
                              "floor_among_off": sh((cos_m > c)[off]),
                              "nearer_given_floor_among_off": sh((cos_m > end)[off & (cos_m > c)])}
        r["pair_average_nofloor_among_off"] = sh((cos_m > end)[off])
        res["test"][f"draw{s}"] = r
        for k, v in dict(off=off, nn=nn, end=end, mid=cos_m, d1=px["d1"], d2=px["d2"], d_mid=px["d_mid"],
                         d_hull=d_hull).items():
            pooled.setdefault(k, []).append(v)
            npz[f"draw{s}_{k}"] = v
        npz[f"draw{s}_pair"] = px["pair"]
        print("draw", s, json.dumps({k: (v["share"] if isinstance(v, dict) and "share" in v else None)
                                     for k, v in r.items()}), flush=True)
    P = {k: np.concatenate(v) for k, v in pooled.items()}
    res["test"]["pooled_over_draws"] = {
        "note": "the same 10000 test images against each of the three draws; shares only, no interval",
        "off_support": float(P["off"].mean()),
        "near_midpoint_1/2_among_off": float((P["d_mid"] <= P["d1"] / 2)[P["off"]].mean()),
        "near_hull_1/3_among_off": float((P["d_hull"] <= P["d1"] / 3)[P["off"]].mean()),
        **{f"c={name}": {"copy": float((P["nn"] > c).mean()),
                         "off_and_not_copy_of_all": float((P["off"] & (P["nn"] <= c)).mean()),
                         "pair_average_among_off": float(((P["mid"] > c) & (P["mid"] > P["end"]))[P["off"]].mean()),
                         "floor_among_off": float((P["mid"] > c)[P["off"]].mean()),
                         "nearer_given_floor_among_off": sh((P["mid"] > P["end"])[P["off"] & (P["mid"] > c)])}
           for name, c in thr.items()}}
    (OUT / "summary.json").write_text(json.dumps(res, indent=1))
    np.savez_compressed(OUT / "test_per_draw.npz", **npz)

    f3 = lambda x: f"{x['share']:.3f} [{x['wilson95'][0]:.3f}, {x['wilson95'][1]:.3f}]"
    L = ["# Non-member controls (S22, S23)", "", f"Thresholds: {thr}", "",
         "## Generated samples (pooled over seeds, n = 2304 per bandwidth)", "",
         "| h | c | off-support | off and not copy (of all) | not copy (of off) | pair average (of off) |",
         "|---|---|---|---|---|---|"]
    for h, r in res["samples"].items():
        for name in thr:
            x = r[f"c={name}"]
            L.append(f"| {h} | {name} | {f3(r['off_support'])} | {f3(x['off_and_not_copy_of_all'])} | "
                     f"{f3(x['not_copy_among_off'])} | {f3(x['pair_average_among_off'])} |")
    for h, r in res["samples"].items():
        L.append(f"- h = {h}: per seed {json.dumps(r['per_seed'])}; pair average without floor (of off) "
                 f"{f3(r['pair_average_nofloor_among_off'])}, (of on) {f3(r['pair_average_nofloor_among_on'])}")
    L += ["", "## CIFAR-10 test images against each training draw (n = 10000 per draw)", "",
          "Copy and off-and-not-copy at q0.95 / q0.99 are fixed by the calibration (see docstring).", "",
          "| draw | c | off-support | copy | off and not copy (of all) | pair average (of off) |",
          "|---|---|---|---|---|---|"]
    for d in ("draw0", "draw1", "draw2"):
        r = res["test"][d]
        for name in thr:
            x = r[f"c={name}"]
            L.append(f"| {d} | {name} | {f3(r['off_support'])} | {f3(x['copy'])} | "
                     f"{f3(x['off_and_not_copy_of_all'])} | {f3(x['pair_average_among_off'])} |")
    L += ["", "Pixel targets of Table 9 among off-support test images:", ""]
    for d in ("draw0", "draw1", "draw2"):
        r = res["test"][d]
        L.append(f"- {d}: near midpoint 1/3 {f3(r['near_midpoint_1/3_among_off'])}, 1/2 "
                 f"{f3(r['near_midpoint_1/2_among_off'])}, near hull 1/3 {f3(r['near_hull_1/3_among_off'])}, "
                 f"median d1 {r['median_d1']:.2f}; pair average without floor (of off) "
                 f"{f3(r['pair_average_nofloor_among_off'])}")
    L += ["", "Factors of the pair-average statistic among off-support items: floor = cos_mid > c; "
          "nearer | floor = cos_mid > max(cos_a, cos_b) among those above the floor.", ""]
    g3 = lambda x: f3(x) if x["n"] else "-"
    for h, r in res["samples"].items():
        for name in thr:
            x = r[f"c={name}"]
            L.append(f"- samples h = {h}, c = {name}: floor {f3(x['floor_among_off'])}, nearer | floor "
                     f"{g3(x['nearer_given_floor_among_off'])} (n = {x['nearer_given_floor_among_off']['n']})")
    for d in ("draw0", "draw1", "draw2"):
        for name in thr:
            x = res["test"][d][f"c={name}"]
            L.append(f"- test {d}, c = {name}: floor {f3(x['floor_among_off'])}, nearer | floor "
                     f"{g3(x['nearer_given_floor_among_off'])} (n = {x['nearer_given_floor_among_off']['n']})")
    L += ["", f"Pooled over draws: {json.dumps(res['test']['pooled_over_draws'])}"]
    (OUT / "SUMMARY.md").write_text("\n".join(L) + "\n")
    (OUT / "STATUS").write_text("COMPLETE\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
