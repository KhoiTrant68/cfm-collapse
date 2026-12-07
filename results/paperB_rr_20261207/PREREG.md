# Paper B, R7: equivalence margins fixed before the confirmatory run

Written 2026-12-07 15:15:14 UTC by `scripts/mechanism/paperB_r7_prereg.py`, before `public_seen_s2` and `public_unseen_s2` existed.
Source of the margins: `results/paperB_rr_20261206/PAIRED_ALL.json` (sha256 `0aeecb2f11f775c038136f5f83fc6d9e5022eaabf74f00c21b5f614c08639182`), the two 2000-image models only.

Rule: a cell is informative iff both 2000-image paired 95% intervals have lower end > 0; its margin is m = 0.5 x the mean of their two differences. 35 of 48 cells are informative.

- **network**: edm-cifar10-32x32-cond-vp.pkl (public model)
- **seen_reference**: results/paperB_20261201/reference_sets/public_seen1000_indices.npy (as public_fold0 / Table 1)
- **unseen_reference**: results/paperB_20261201/reference_sets/cifar10_test.npz (as public_unseen / Table 1)
- **latent_seed**: 2
- **n_per_class**: 200
- **n_latents**: 2000
- **steps**: 18
- **sampler_and_criteria**: unchanged from Table 1 (n3_swap.py --record-handover); d_abs = 3.396 as in PAIRED_ALL
- **test**: cell passes iff its paired 95% interval lies inside [-m, m]; all informative cells reported
- **family**: no multiplicity adjustment: a joint claim over cells needs every interval inside its margin (intersection-union), and 95% intervals are conservative for a 5% two-one-sided test
- **if_a_cell_fails**: the paper says that this cell is not shown equivalent and gives its difference and interval
- **bootstrap**: {'B': 4000, 'generator_seed': 20261207, 'unit': 'latent, same indices in both arms', 'interval': '95% percentile'}
- **swap_sigmas**: [5, 2, 1, 0.5, 0.2, 0.1, 0.05, 0.02]

| kind | cell | 2000 first | 2000 second | informative | margin m |
|---|---|---|---|---|---|
| eqL | s=5 | +0.264 [+0.206, +0.320] | +0.266 [+0.208, +0.324] | yes | 0.1325 |
| eqL | s=2 | +0.250 [+0.190, +0.310] | +0.236 [+0.178, +0.292] | yes | 0.1215 |
| eqL | s=1 | +0.126 [+0.084, +0.166] | +0.062 [+0.022, +0.102] | yes | 0.0470 |
| eqL | s=0.5 | +0.058 [+0.030, +0.088] | +0.032 [+0.004, +0.060] | yes | 0.0225 |
| eqL | s=0.2 | +0.022 [+0.006, +0.040] | +0.018 [+0.004, +0.036] | yes | 0.0100 |
| eqL | s=0.1 | +0.008 [+0.000, +0.018] | +0.006 [-0.002, +0.016] | no |  |
| eqL | s=0.05 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | no |  |
| eqL | s=0.02 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | no |  |
| landing | 0.2|s=5 | +0.618 [+0.576, +0.662] | +0.646 [+0.606, +0.690] | yes | 0.3160 |
| landing | 0.2|s=2 | +0.790 [+0.756, +0.824] | +0.766 [+0.730, +0.804] | yes | 0.3890 |
| landing | 0.2|s=1 | +0.974 [+0.960, +0.988] | +0.978 [+0.964, +0.990] | yes | 0.4880 |
| landing | 0.2|s=0.5 | +0.994 [+0.986, +1.000] | +1.000 [+1.000, +1.000] | yes | 0.4985 |
| landing | 0.2|s=0.2 | +0.984 [+0.972, +0.994] | +0.982 [+0.970, +0.992] | yes | 0.4915 |
| landing | 0.2|s=0.1 | +0.368 [+0.326, +0.410] | +0.370 [+0.328, +0.412] | yes | 0.1845 |
| landing | 0.2|s=0.05 | +0.002 [+0.000, +0.006] | +0.002 [+0.000, +0.006] | no |  |
| landing | 0.2|s=0.02 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | no |  |
| landing | 1/3|s=5 | +0.862 [+0.832, +0.892] | +0.850 [+0.818, +0.882] | yes | 0.4280 |
| landing | 1/3|s=2 | +0.968 [+0.952, +0.982] | +0.972 [+0.956, +0.986] | yes | 0.4850 |
| landing | 1/3|s=1 | +0.998 [+0.994, +1.000] | +0.996 [+0.990, +1.000] | yes | 0.4985 |
| landing | 1/3|s=0.5 | +0.968 [+0.952, +0.982] | +0.978 [+0.964, +0.990] | yes | 0.4865 |
| landing | 1/3|s=0.2 | +0.426 [+0.382, +0.468] | +0.442 [+0.400, +0.486] | yes | 0.2170 |
| landing | 1/3|s=0.1 | +0.012 [+0.004, +0.022] | +0.006 [+0.000, +0.014] | no |  |
| landing | 1/3|s=0.05 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | no |  |
| landing | 1/3|s=0.02 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | no |  |
| landing | 0.5|s=5 | +0.920 [+0.896, +0.942] | +0.928 [+0.906, +0.950] | yes | 0.4620 |
| landing | 0.5|s=2 | +0.990 [+0.980, +0.998] | +0.990 [+0.980, +0.998] | yes | 0.4950 |
| landing | 0.5|s=1 | +0.942 [+0.920, +0.962] | +0.940 [+0.918, +0.960] | yes | 0.4705 |
| landing | 0.5|s=0.5 | +0.498 [+0.452, +0.542] | +0.486 [+0.442, +0.530] | yes | 0.2460 |
| landing | 0.5|s=0.2 | +0.044 [+0.028, +0.062] | +0.046 [+0.028, +0.066] | yes | 0.0225 |
| landing | 0.5|s=0.1 | +0.000 [+0.000, +0.000] | +0.002 [+0.000, +0.006] | no |  |
| landing | 0.5|s=0.05 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | no |  |
| landing | 0.5|s=0.02 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | no |  |
| landing | abs|s=5 | +0.222 [+0.186, +0.258] | +0.250 [+0.214, +0.288] | yes | 0.1180 |
| landing | abs|s=2 | +0.360 [+0.318, +0.402] | +0.394 [+0.352, +0.436] | yes | 0.1885 |
| landing | abs|s=1 | +0.860 [+0.830, +0.890] | +0.872 [+0.842, +0.902] | yes | 0.4330 |
| landing | abs|s=0.5 | +1.000 [+1.000, +1.000] | +1.000 [+1.000, +1.000] | yes | 0.5000 |
| landing | abs|s=0.2 | +0.990 [+0.980, +0.998] | +0.992 [+0.984, +0.998] | yes | 0.4955 |
| landing | abs|s=0.1 | +0.818 [+0.782, +0.852] | +0.818 [+0.784, +0.852] | yes | 0.4090 |
| landing | abs|s=0.05 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | no |  |
| landing | abs|s=0.02 | +0.000 [+0.000, +0.000] | +0.000 [+0.000, +0.000] | no |  |
| half | 0.2|nominal | +3.763 [+3.727, +3.803] | +3.765 [+3.729, +3.806] | yes | 1.8821 |
| half | 0.2|effective | +3.646 [+3.605, +3.691] | +3.648 [+3.607, +3.695] | yes | 1.8235 |
| half | 1/3|nominal | +3.094 [+3.032, +3.160] | +3.120 [+3.059, +3.192] | yes | 1.5534 |
| half | 1/3|effective | +2.921 [+2.873, +2.973] | +2.941 [+2.893, +2.998] | yes | 1.4653 |
| half | 0.5|nominal | +2.299 [+2.234, +2.380] | +2.281 [+2.222, +2.360] | yes | 1.1452 |
| half | 0.5|effective | +2.298 [+2.237, +2.362] | +2.281 [+2.226, +2.346] | yes | 1.1449 |
| half | abs|nominal | +3.071 [+3.023, +3.124] | +3.111 [+3.060, +3.168] | yes | 1.5456 |
| half | abs|effective | +3.340 [+3.264, +3.425] | +3.407 [+3.323, +3.499] | yes | 1.6868 |
