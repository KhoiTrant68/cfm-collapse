# E1 and E2 on lab09 (2026-12-01, GPU 6, H100)

All 16 runs of `revision_wip/paperB_gpu_bundle/run_e1e2.sh` finished (13:14-13:35 UTC). Full tables: SWAP_SUMMARY.md.
n = 500 per run (50 per class), 18-step Heun, swap levels s = 5 ... 0.02. Numbers below: net->exact =L.

## E2: replicates (exact field = the model's own training set)

| run | off-atom | s=5 | s=2 | s=1 | s=0.5 |
|---|---|---|---|---|---|
| public seed 0 | 1.000 | 0.306 | 0.560 | 0.896 | 0.956 |
| public seed 1 | 1.000 | 0.282 | 0.500 | 0.880 | 0.958 |
| 1000@0.5Mimg seed 0 | 1.000 | 0.492 | 0.632 | 0.880 | 0.948 |
| 1000@0.5Mimg seed 1 | 0.998 | 0.526 | 0.660 | 0.902 | 0.966 |
| 2000 seed 0 | 0.472 | 0.558 | 0.738 | 0.934 | 0.972 |
| 2000 seed 1 | 0.490 | 0.602 | 0.734 | 0.910 | 0.964 |
| 500 s0 seed 0 | 0.038 | 0.926 | 0.982 | 0.996 | 0.998 |
| 500 s0 seed 1 | 0.064 | 0.934 | 0.960 | 0.994 | 0.994 |
| 500 s1 seed 0 | 0.042 | 0.936 | 0.978 | 0.996 | 1.000 |
| 500 s1 seed 1 | 0.056 | 0.940 | 0.966 | 0.990 | 0.998 |

Seed 0 of public, 1000 and 500 s0 reproduce the stored A30 runs (identical to 3 decimals except 500 s0 at s=5:
0.926 vs 0.928, see E0_REPRO_NOTE.md).

## E1: unseen reference set (same latents, seed 0)

| model | seen set | s=1 seen / unseen [95% Wilson] / drop | s=0.5 seen / unseen / drop |
|---|---|---|---|
| public | 1000 train/class | 0.900 / 0.896 [0.866, 0.920] / +0.4 | 0.950 / 0.956 / -0.6 |
| 500 s0 | own 500 | 0.996 / 0.898 [0.868, 0.922] / +9.8 | 0.998 / 0.948 / +5.0 |
| 500 s1 | own 500 | 0.996 / 0.860 [0.827, 0.888] / +13.6 | 1.000 / 0.942 / +5.8 |
| 2000 | own 2000 | 0.934 / 0.808 [0.771, 0.840] / +12.6 | 0.972 / 0.914 / +5.8 |
| 1000@0.5Mimg | own 1000 | 0.880 / 0.914 [0.886, 0.936] / -3.4 | 0.948 / 0.972 / -2.4 |

## Against the registered prediction (README of the bundle, written before the runs)

- "Drop below 5 points on every model" (geometric reading): **not met**; the 500-image models drop 9.8 and 13.6 at s=1.
- "Drop of 10 points or more on the memorising (500-image) models but not on the public model" (network-specific
  reading): **not met as registered**: 500 s0 drops 9.8 at s=1 (just under 10) and both drop only 5.0-5.8 at s=0.5.
  The public model does not drop.
- So the registered outcome is **"in between: report both, claim neither."**

Descriptive (not registered): with an unseen reference set every model lands at about the same =L (0.81-0.91 at
s=1), close to the public model's own-set value; the memorising models gain about 10-14 points at s=1 (5-6 at s=0.5)
only on their own training set. The 2000-image model drops as much as the 500-image ones at s=1.
