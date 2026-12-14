"""Carlini et al. (2023, Section 5.1) extraction criterion for the CIFAR-10 samples of App. F.1 (panel item 44).

Criterion.  For a generated image x^ and a training image x,
    l(x^, x; S) = ||x^ - x||_2 / (alpha * mean_{y in S} ||x^ - y||_2),
S the n nearest training images to x^, alpha = 0.5, n = 50 (their values).  x^ is called an extraction of its
nearest training image x when l <= delta.  Carlini et al. do not state delta for CIFAR-10, so delta is calibrated
here as for the SSCD copy threshold: on the 10000 CIFAR-10 test images, which are in no training draw, scored
against each draw; delta_q is the q-quantile of their l (q = 0.05, 0.01, 0.001: the share of non-members that the
criterion would flag).  The ratio is scale-free, so the pixel scale ([-1, 1] here) does not matter.

Samples: the second pass of App. F.1, endpoints_last of
  results/cifar_offatom_midpoints_20261125/exp3_cifar_heff_h{4,6}_s{0,1,2}_ckpt_60000.npz (768 per network),
each network against its own draw results/paperA_e7_20261203/offsupport_sscd/cifar2000_seed{s}.npz.
Off-support: nearest image farther than 1/3 of the second nearest (the memorisation test), recomputed here and
checked against the stored d1_2, d2_2.

Output: results/paperA_carlini_20261214/summary.json.  CPU only.
"""
import json
import pathlib
import pickle

import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "results/cifar_offatom_midpoints_20261125"
DRAW = ROOT / "results/paperA_e7_20261203/offsupport_sscd"
TEST = pathlib.Path("/mnt/data/khoitm8/datasets/cifar10/cifar-10-batches-py/test_batch")
OUT = ROOT / "results/paperA_carlini_20261214"
ALPHA, NNB = 0.5, 50
QS = (0.05, 0.01, 0.001)


def ratios(E, X, bs=1000):
    xx = (X ** 2).sum(1)
    l, d1, d2, nn = [], [], [], []
    for i in range(0, len(E), bs):
        e = E[i:i + bs]
        D = np.sqrt(np.maximum((e ** 2).sum(1)[:, None] + xx[None] - 2 * e @ X.T, 0))
        part = np.partition(D, NNB, axis=1)[:, :NNB]
        part.sort(1)
        l.append(part[:, 0] / (ALPHA * part.mean(1)))
        d1.append(part[:, 0]); d2.append(part[:, 1]); nn.append(D.argmin(1))
    return [np.concatenate(v) for v in (l, d1, d2, nn)]


def sh(m):
    return {"k": int(m.sum()), "n": int(m.size), "share": float(m.mean())}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with open(TEST, "rb") as f:
        T = pickle.load(f, encoding="bytes")[b"data"].astype(np.float64) / 255.0 * 2 - 1
    draws = {s: np.load(DRAW / f"cifar2000_seed{s}.npz")["X"].astype(np.float64) for s in (0, 1, 2)}
    lt = {s: ratios(T, draws[s])[0] for s in (0, 1, 2)}
    pooled_t = np.concatenate(list(lt.values()))
    delta = {str(q): float(np.quantile(pooled_t, q)) for q in QS}
    res = {"alpha": ALPHA, "n_neighbours": NNB,
           "delta_calibration": "q-quantile of l over the 10000 test images against each of the three draws, pooled",
           "delta": delta,
           "test": {f"draw{s}": {"min": float(v.min()), "median": float(np.median(v)),
                                 **{f"below_delta_{q}": sh(v <= d) for q, d in delta.items()}}
                    for s, v in lt.items()},
           "samples": {}}
    for h in (4, 6):
        L, OFF, rows = [], [], {}
        for s in (0, 1, 2):
            z = np.load(SRC / f"exp3_cifar_heff_h{h}_s{s}_ckpt_60000.npz")
            E = z["endpoints_last"].astype(np.float64).reshape(len(z["rows"]), -1)
            l, d1, d2, nn = ratios(E, draws[s])
            assert np.abs(d1 - z["d1_2"]).max() < 1e-3 and np.abs(d2 - z["d2_2"]).max() < 1e-3
            off = d1 > d2 / 3
            rows[f"seed{s}"] = {"n": int(len(l)), "off_support": float(off.mean()),
                                **{f"extracted_{q}": float((l <= d).mean()) for q, d in delta.items()},
                                **{f"unique_images_{q}": int(len(np.unique(nn[l <= d]))) for q, d in delta.items()}}
            L.append(l); OFF.append(off)
        l, off = np.concatenate(L), np.concatenate(OFF)
        r = {"n": int(l.size), "median_l": float(np.median(l)),
             "median_l_off": float(np.median(l[off])), "median_l_on": float(np.median(l[~off])),
             "max_l_on": float(l[~off].max())}
        for q, d in delta.items():
            r[f"delta_{q}"] = {"extracted_of_all": sh(l <= d), "extracted_among_off": sh((l <= d)[off]),
                               "extracted_among_on": sh((l <= d)[~off]),
                               "off_and_not_extracted_of_all": sh(off & (l > d))}
        r["per_seed"] = rows
        res["samples"][str(h)] = r
        print(h, json.dumps({k: v for k, v in r.items() if k != "per_seed"}, indent=1))
    print(json.dumps({"delta": delta, "test": res["test"]}, indent=1))
    (OUT / "summary.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
