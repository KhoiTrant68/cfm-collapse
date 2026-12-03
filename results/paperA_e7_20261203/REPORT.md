# Follow-up experiments E7 (2026-12-03)

Covers panel items S3 (learned composition in d = 8/32), S20 (SSCD copy check of the Table 9 off-support
CIFAR-10 samples) and the S5 gap (the Table 7 rerun is not bit-identical). No existing file was edited.
All new scripts are listed below. Environment: /mnt/data/khoitm8/envs/bench (python 3.12, torch 2.12.1,
numpy 2.5.4, scipy 1.18.1, scipy-openblas 0.3.34). GPU 0 was shared with two EDM trainings.

## 1. S3: learned guided label averaging in d = 8/32 (tab:learned-composition-nd). NOT COMPLETED

**Generating script.** The script is not in the repository, which confirms the main.tex TODO. It is not
listed in scripts/README.md or results/INDEX.md, and a grep of /mnt/data/khoitm8 for `cfm_x_a`,
`learned_composition_nd` and `failed_run1_oom` finds only the 2-D script and the archived logs. The
archived run directories hold no field.pt, so a resume is impossible. I reconstructed the script as
`scripts/experiments/paperA_e7_learned_composition_nd.py`, starting from learned_composition.py and
learned_composition_2d.py. Checks against the archive:
* atoms +-u, u = torch.randn(d, float64, CPU Generator.manual_seed(d + 7)), normalised. This reproduces
  the archived u bit for bit for d = 8 and d = 32.
* sources: torch.randn(1024, d, float64, CPU Generator.manual_seed(20261125 + d)). Projected on u and run
  through the exact 1-D basins (learned_composition_20261021/exact), they reproduce the archived exact
  midpoint fractions bit for bit: d=8 0.400390625 / 0.87890625 / 0.9970703125; d=32 0.404296875 /
  0.8623046875 / 0.98828125 at r = 2, 5, 10.
* training (same sampler order as the 1-D script, per-element mean loss): the loss averaged over steps
  1-1000 is 0.2622 vs archived 0.2629 (d8 cfm_v s0), 0.03400 vs 0.03401 (d8 cfm_x_a s0), and 0.2307 vs
  0.2293 (d32 cfm_v s1). These are close but not identical. The archive used torch 2.13.0+cu129 and
  bench has 2.12.1.
* variants: cfm_v; cfm_x_s = data prediction with asinh(t x/eps^2), d features centred AT THE TIE;
  cfm_x_a = data prediction with asinh(t(x -+ u)/eps^2), 2d features centred AT THE ATOMS (as cfm_x_a in
  the 2-D script). This answers the main.tex TODO at the cfm_x_a paragraph: cfm_x_a is NOT tie-centred,
  so it does not contradict the d <= 2 result. The tie-centred network of the grid is cfm_x_s. This
  rests on the reconstruction plus the 2-D definition; it is not proven from the archived code.
* evaluation: the archived settings recorded in the summaries. 1024 sources, arms L1 and L3 at
  r = 0.9/2/5/10 (B = 1), learned_composition.ros2_states at rtol 1e-5 (L3 r=2 also at 1e-7),
  max_iter 1e6, occupancy at eps = 1e-5, delta = 0.05.

**Why the archived runs did not finish.** The 17 missing runs are all 9 runs in d = 128, all 6 cfm_x_s
runs in d = 8/32, and d8_cfm_x_a_seed2 and d32_cfm_x_a_seed1 (logs/failed*.txt).
* The d = 128 OOM is not intrinsic. A probe with 1024 sources peaks at 0.63 GB of GPU memory, so the
  OOM came from the shared GPU. The real obstacle in d = 128 is cost: one ROS2 iteration takes 1.5 s
  (8x the 0.19 s of d = 8), because the Jacobian needs d backward passes.
* The other failures are stiffness stalls. A stall probe
  (`scripts/experiments/paperA_e7_nd_stall_probe.py`, log
  `learned_composition_nd/logs/stall_probe_d8_cfm_x_s_seed0_L3_r0.9.log`) on the rerun field d8 cfm_x_s
  seed 0, arm L3 at r = 0.9, shows the following. After 2000 iterations 1011 of 1024 sources are done.
  The last 13 sit at tau 2.5-3.1 (eps of about 0.05-0.08) with step sizes 1e-5 to 1e-7, and they advance
  tau by about 0.04 per 2000 iterations. These sources hit max_iter = 1e6 ("sources unfinished") only
  after tens of hours, so the archived runs stopped with unfinished sources.

**What was run** (outputs under `learned_composition_nd/`, field.pt saved for an `--eval-only` resume).
The 8 missing d = 8/32 runs were run with the same settings and seeds, concurrently on GPU 0: d8/d32
cfm_x_s seeds 0-2, d8_cfm_x_a_seed2 and d32_cfm_x_a_seed1. All 8 trained (200k steps, about 27 min
each; final losses match the archived scale: about 0.030 for d8 and 0.0076 for d32). I stopped the
evaluation after 2 h 56 min of wall time (8 processes, about 23 process-hours on the shared GPU).
At that point no run had passed the L3 r = 2 arm, and the stalls above imply tens of GPU-hours per
remaining arm. The arms that did finish (`partial_arms_from_logs.json`) are all controls (L1 and
L3 r = 0.9) with exact probability 0. Their midpoint occupancy is 0 in every run, with 'none'
fractions of 0.000-0.007.
**No new run contributes to r = 2, 5 or 10. The grid is still 10 of 27 finished, and the d = 128 runs
were not attempted.** Estimate for the full grid: the 8 d = 8/32 runs need at least 8 x (5 arms + the
tight r = 2 pass), with stalled arms running to max_iter (about 1e6 iterations each, roughly 10-40 h
per stalled arm under the present GPU sharing). The 9 d = 128 runs cost about 8x more per iteration.
In total that is well over 100 GPU-hours with the archived solver settings. A change of protocol (a
cap on max_iter or wall time per arm, with unfinished sources counted as "unresolved") is needed to
finish the grid. That is a decision for the author.

**Quantities the paper reports, for the finished runs** (`learned_composition_nd_summary.json/.txt`,
script `scripts/experiments/paperA_e7_summarize_nd.py`). These are archived runs only, at eps = 1e-5
and delta = 0.05. Intervals: Student-t 95% over seeds (df = n-1) for the mean occupancy, and Wilson
95% for the share pooled over all sources of all seeds.

| field | d | seeds | r | exact | max occ | mean occ, t95 | pooled share, Wilson95 | none range |
|---|---|---|---|---|---|---|---|---|
| velocity | 8 | 0,1,2 | 2 | 0.400 | 0.000 | 0.000 | 0/3072 [0, 0.0012] | 0.01-0.33 |
| velocity | 8 | 0,1,2 | 5 | 0.879 | 0.000 | 0.000 | 0/3072 [0, 0.0012] | 0.00-0.26 |
| velocity | 8 | 0,1,2 | 10 | 0.997 | 0.000 | 0.000 | 0/3072 [0, 0.0012] | 0.00-0.61 |
| velocity | 32 | 0,1,2 | 2 | 0.404 | 0.000 | 0.000 | 0/3072 [0, 0.0012] | 0.00-0.00 |
| velocity | 32 | 0,1,2 | 5 | 0.862 | 0.000 | 0.000 | 0/3072 [0, 0.0012] | 0.00-0.18 |
| velocity | 32 | 0,1,2 | 10 | 0.988 | 0.001 | 0.0003 [-0.0011, 0.0017] | 1/3072 [0.0001, 0.0018] | 0.00-0.99 |
| cfm_x_a | 8 | 0,1 | 2 | 0.400 | 0.000 | 0.000 | 0/2048 [0, 0.0019] | 0.21-0.29 |
| cfm_x_a | 8 | 0,1 | 5 | 0.879 | 0.001 | 0.0005 [-0.0057, 0.0067] | 1/2048 [0.0001, 0.0028] | 0.16-0.73 |
| cfm_x_a | 8 | 0,1 | 10 | 0.997 | 0.000 | 0.000 | 0/2048 [0, 0.0019] | 0.03-0.33 |
| cfm_x_a | 32 | 0,2 | 2 | 0.404 | 0.002 | 0.0010 [-0.0114, 0.0134] | 2/2048 [0.0003, 0.0036] | 0.03-0.59 |
| cfm_x_a | 32 | 0,2 | 5 | 0.862 | 0.000 | 0.000 | 0/2048 [0, 0.0019] | 0.01-0.48 |
| cfm_x_a | 32 | 0,2 | 10 | 0.988 | 0.000 | 0.000 | 0/2048 [0, 0.0019] | 0.31-0.88 |

These numbers reproduce Table tab:learned-composition-nd. Every Wilson upper bound is at most 0.0036,
against exact probabilities of 0.40-0.997. Neither finished variant uses a tie-centred input.

## 2. S20: SSCD copy check of the off-support CIFAR-10 samples (Table 9, tab:cifar-offsupport). DONE

Scripts: `scripts/experiments/paperA_e7_offsupport_sscd.py` and `paperA_e7_sscd_pair_baseline.py`.
Outputs: `offsupport_sscd/summary.json`, `per_sample.npz`, `pair_average_baseline.json` and
`offsupport_sscd.log`. Runtime about 2 min on GPU 0.

Samples: the 768 samples per network at eps = 1e-4 (`endpoints_last`) in
results/cifar_offatom_midpoints_20261125/exp3_cifar_heff_h{4,6}_s{0,1,2}_ckpt_60000.npz. Each sample's
midpoint pair is `pair_2`. Off-support means d1 > d2/3, which reproduces 0.155-0.177 (h=4) and
0.260-0.281 (h=6).

**Training sets: correction needed.** Seed s was trained on its own CIFAR-10 draw: the first 2000
indices of torch.randperm(50000, manual_seed(s)). It was not trained on the seed-0 draw. With the
seed-s draw, the recomputed nearest pixel distance matches d1_2 to < 5e-4 for all 6 networks. With the
seed-0 draw it is off by about 30 for seeds 1 and 2. The draws are cached in
`offsupport_sscd/cifar2000_seed{s}.npz`.

SSCD: sscd_disc_mixup, 32 -> 224 bilinear, ImageNet normalisation. A sample counts as a copy when the
cosine is > 0.5. Intervals are Wilson 95% on counts pooled over the three seeds; per-seed ranges are in
parentheses.

| h | group | n | copy of nearest train image | copy of a pair endpoint | copy of pixel average | nearer the average than either endpoint, and > 0.5 |
|---|---|---|---|---|---|---|
| 4 | on-support | 1915 | 0.999 [0.996, 1.000] | 0.999 | 0.875 | 0.001 [0.000, 0.003] |
| 4 | off-support | 389 | 0.715 [0.668, 0.757] (0.65-0.76) | 0.707 [0.660, 0.750] | 0.645 [0.596, 0.691] | 0.170 [0.136, 0.210] (0.15-0.20) |
| 4 | off, near hull 1/3 | 110 | 0.364 [0.280, 0.457] (0.31-0.52) | 0.345 | 0.427 | 0.264 [0.190, 0.353] |
| 4 | off, near midpoint 1/2 | 8 | 0.75 [0.41, 0.93] | 0.75 | 0.625 | 0.25 [0.07, 0.59] |
| 6 | on-support | 1682 | 1.000 [0.998, 1.000] | 1.000 | 0.859 | 0.000 [0.000, 0.002] |
| 6 | off-support | 622 | 0.752 [0.717, 0.785] (0.70-0.81) | 0.733 [0.697, 0.766] | 0.641 [0.603, 0.678] | 0.170 [0.143, 0.202] (0.13-0.20) |
| 6 | off, near hull 1/3 | 132 | 0.333 [0.259, 0.417] (0.31-0.35) | 0.288 | 0.333 | 0.212 [0.151, 0.289] |
| 6 | off, near midpoint 1/2 | 10 | 0.70 [0.40, 0.89] | 0.70 | 0.90 | 0.80 [0.49, 0.94] |

Reading:
* About three quarters of the pixel-off-support samples are SSCD feature copies of a training image.
  For 72-85% of off-support samples (per seed), the SSCD nearest neighbour is an endpoint of the
  nearest-midpoint pair.
* Samples near the hull are copies less often (0.33-0.36).
* "Copy of the pixel average" is not discriminative. The pixel average of a pair is itself an SSCD copy
  of its nearer endpoint for 97% of the pairs (median cosine 0.64), and 86-88% of exact copies also pass
  the test.
* The discriminative statistic is the last column. 17% of off-support samples are nearer in SSCD space
  to the pair's pixel average than to either endpoint (vs <= 0.1% of on-support samples).
* Conclusion: the off-support samples are mostly feature copies of a single endpoint. A minority (about
  17%) look more like the blend.

## 3. S5 gap: Table 7 rerun not bit-identical (tab:spectral). EXPLAINED

Scripts: `scripts/theory/paperA_e7_spectral_orientation.py`, `paperA_e7_spectral_angle_scan.py` and
`paperA_e7_simplex8_rotations.py`. Outputs are in `spectral_orientation/`. CPU only, about 1.5 h.

* **Cause: the simplex orientation is unrecorded, and in principle every LAPACK build may choose it
  differently.** `simplex(n)` takes the singular vectors of I - 11^T/n, whose singular value 1 has
  multiplicity n-1. The triangle's orientation relative to the fixed seed-11 sources is therefore
  arbitrary. The archive records no atoms and no library versions; it was run with an ephemeral
  `uv run` environment.
* Builds on this machine return only two orientations:
  - vertex at 90 deg (bench and 4 other envs), which gives the rerun's 0.1445;
  - vertex at -90 deg (ktv, locate, qwen_edit, vllm), which gives 0.1406.
  Neither matches the archive. With the atoms fixed, numpy/scipy versions and ULP-level changes of the
  atoms give identical results.
* **Reproduction.** Rotating the triangle so that its vertices sit at 48.91 + 120k deg reproduces all
  20 archived tri2 fractions exactly (5 guidance levels x 4 checkpoints; e.g. 2w_c 0.2119/0.1396 and
  5w_c 0.6953/0.6865). nfev also matches at 0.5w_c and 1.1w_c (944, 1988). At the stiff levels nfev
  changes by about 100 per 0.002 deg, so the archived floats cannot be pinned down exactly. The likely
  explanation is that the archive ran on a LAPACK build not present here; this is inferred, not
  confirmed.
* **Orientation spread** (240 orientations):
  - 2w_c: 0.135-0.153 (sd 0.0042);
  - 5w_c: 0.670-0.695 (sd 0.0054);
  - simplex8 over 32 random rotations, 5w_c: 0.0151-0.0273 (sd 0.0029); the archive's 0.0186 and the
    rerun's 0.0190 lie inside it;
  - simplex8 at 2w_c: 0 for every rotation.
  The exact simplex8 orientation cannot be recovered (it is an O(8) family). Recommendation: fix the
  orientation explicitly (e.g. the Helmert simplex of iv_simplex) and state the orientation spread.
