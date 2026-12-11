# Non-member controls (S22, S23)

Thresholds: {'0.5': 0.5, 'q0.95': 0.5030844211578369, 'q0.99': 0.6080743074417114}

## Generated samples (pooled over seeds, n = 2304 per bandwidth)

| h | c | off-support | off and not copy (of all) | not copy (of off) | pair average (of off) |
|---|---|---|---|---|---|
| 4 | 0.5 | 0.169 [0.154, 0.185] | 0.048 [0.040, 0.058] | 0.285 [0.243, 0.332] | 0.170 [0.136, 0.210] |
| 4 | q0.95 | 0.169 [0.154, 0.185] | 0.048 [0.040, 0.058] | 0.285 [0.243, 0.332] | 0.170 [0.136, 0.210] |
| 4 | q0.99 | 0.169 [0.154, 0.185] | 0.074 [0.064, 0.086] | 0.440 [0.391, 0.489] | 0.082 [0.059, 0.114] |
| 6 | 0.5 | 0.270 [0.252, 0.288] | 0.067 [0.057, 0.078] | 0.248 [0.215, 0.283] | 0.170 [0.143, 0.202] |
| 6 | q0.95 | 0.270 [0.252, 0.288] | 0.069 [0.059, 0.080] | 0.256 [0.223, 0.291] | 0.167 [0.140, 0.199] |
| 6 | q0.99 | 0.270 [0.252, 0.288] | 0.116 [0.103, 0.130] | 0.429 [0.391, 0.468] | 0.077 [0.059, 0.101] |
- h = 4: per seed {"seed0": {"off_support": 0.15494791666666666, "off_and_not_copy_of_all_c=0.5": 0.036458333333333336, "off_and_not_copy_of_all_c=q0.95": 0.036458333333333336, "off_and_not_copy_of_all_c=q0.99": 0.0546875}, "seed1": {"off_support": 0.17447916666666666, "off_and_not_copy_of_all_c=0.5": 0.061197916666666664, "off_and_not_copy_of_all_c=q0.95": 0.061197916666666664, "off_and_not_copy_of_all_c=q0.99": 0.09114583333333333}, "seed2": {"off_support": 0.17708333333333334, "off_and_not_copy_of_all_c=0.5": 0.046875, "off_and_not_copy_of_all_c=q0.95": 0.046875, "off_and_not_copy_of_all_c=q0.99": 0.07682291666666667}}; pair average without floor (of off) 0.290 [0.248, 0.337], (of on) 0.001 [0.000, 0.003]
- h = 6: per seed {"seed0": {"off_support": 0.2604166666666667, "off_and_not_copy_of_all_c=0.5": 0.049479166666666664, "off_and_not_copy_of_all_c=q0.95": 0.05078125, "off_and_not_copy_of_all_c=q0.99": 0.1015625}, "seed1": {"off_support": 0.28125, "off_and_not_copy_of_all_c=0.5": 0.08333333333333333, "off_and_not_copy_of_all_c=q0.95": 0.0859375, "off_and_not_copy_of_all_c=q0.99": 0.125}, "seed2": {"off_support": 0.2682291666666667, "off_and_not_copy_of_all_c=0.5": 0.06770833333333333, "off_and_not_copy_of_all_c=q0.95": 0.0703125, "off_and_not_copy_of_all_c=q0.99": 0.12109375}}; pair average without floor (of off) 0.318 [0.283, 0.356], (of on) 0.000 [0.000, 0.002]

## CIFAR-10 test images against each training draw (n = 10000 per draw)

Copy and off-and-not-copy at q0.95 / q0.99 are fixed by the calibration (see docstring).

| draw | c | off-support | copy | off and not copy (of all) | pair average (of off) |
|---|---|---|---|---|---|
| draw0 | 0.5 | 1.000 [0.999, 1.000] | 0.056 [0.051, 0.060] | 0.944 [0.940, 0.949] | 0.001 [0.001, 0.002] |
| draw0 | q0.95 | 1.000 [0.999, 1.000] | 0.049 [0.045, 0.053] | 0.951 [0.947, 0.955] | 0.001 [0.001, 0.002] |
| draw0 | q0.99 | 1.000 [0.999, 1.000] | 0.011 [0.009, 0.013] | 0.989 [0.987, 0.991] | 0.000 [0.000, 0.000] |
| draw1 | 0.5 | 1.000 [1.000, 1.000] | 0.053 [0.049, 0.058] | 0.947 [0.942, 0.951] | 0.002 [0.001, 0.003] |
| draw1 | q0.95 | 1.000 [1.000, 1.000] | 0.049 [0.045, 0.054] | 0.951 [0.946, 0.955] | 0.002 [0.001, 0.002] |
| draw1 | q0.99 | 1.000 [1.000, 1.000] | 0.009 [0.007, 0.011] | 0.991 [0.989, 0.993] | 0.000 [0.000, 0.000] |
| draw2 | 0.5 | 1.000 [0.999, 1.000] | 0.056 [0.051, 0.060] | 0.944 [0.940, 0.949] | 0.002 [0.002, 0.004] |
| draw2 | q0.95 | 1.000 [0.999, 1.000] | 0.052 [0.048, 0.056] | 0.948 [0.944, 0.952] | 0.002 [0.001, 0.003] |
| draw2 | q0.99 | 1.000 [0.999, 1.000] | 0.010 [0.008, 0.012] | 0.990 [0.988, 0.992] | 0.000 [0.000, 0.000] |

Pixel targets of Table 9 among off-support test images:

- draw0: near midpoint 1/3 0.000 [0.000, 0.000], 1/2 0.000 [0.000, 0.000], near hull 1/3 0.000 [0.000, 0.001], median d1 20.62; pair average without floor (of off) 0.455 [0.445, 0.465]
- draw1: near midpoint 1/3 0.000 [0.000, 0.000], 1/2 0.000 [0.000, 0.000], near hull 1/3 0.000 [0.000, 0.000], median d1 20.63; pair average without floor (of off) 0.455 [0.445, 0.465]
- draw2: near midpoint 1/3 0.000 [0.000, 0.000], 1/2 0.000 [0.000, 0.000], near hull 1/3 0.000 [0.000, 0.000], median d1 20.66; pair average without floor (of off) 0.465 [0.455, 0.475]

Factors of the pair-average statistic among off-support items: floor = cos_mid > c; nearer | floor = cos_mid > max(cos_a, cos_b) among those above the floor.

- samples h = 4, c = 0.5: floor 0.645 [0.596, 0.691], nearer | floor 0.263 [0.212, 0.321] (n = 251)
- samples h = 4, c = q0.95: floor 0.640 [0.591, 0.686], nearer | floor 0.265 [0.214, 0.323] (n = 249)
- samples h = 4, c = q0.99: floor 0.350 [0.304, 0.398], nearer | floor 0.235 [0.172, 0.313] (n = 136)
- samples h = 6, c = 0.5: floor 0.641 [0.603, 0.678], nearer | floor 0.266 [0.225, 0.311] (n = 399)
- samples h = 6, c = q0.95: floor 0.630 [0.592, 0.667], nearer | floor 0.265 [0.224, 0.311] (n = 392)
- samples h = 6, c = q0.99: floor 0.307 [0.272, 0.344], nearer | floor 0.251 [0.195, 0.317] (n = 191)
- test draw0, c = 0.5: floor 0.007 [0.006, 0.009], nearer | floor 0.197 [0.121, 0.304] (n = 71)
- test draw0, c = q0.95: floor 0.007 [0.005, 0.009], nearer | floor 0.203 [0.125, 0.312] (n = 69)
- test draw0, c = q0.99: floor 0.002 [0.002, 0.003], nearer | floor 0.000 [0.000, 0.143] (n = 23)
- test draw1, c = 0.5: floor 0.007 [0.005, 0.009], nearer | floor 0.246 [0.160, 0.360] (n = 69)
- test draw1, c = q0.95: floor 0.006 [0.005, 0.008], nearer | floor 0.231 [0.145, 0.346] (n = 65)
- test draw1, c = q0.99: floor 0.002 [0.001, 0.003], nearer | floor 0.000 [0.000, 0.161] (n = 20)
- test draw2, c = 0.5: floor 0.008 [0.006, 0.010], nearer | floor 0.300 [0.211, 0.408] (n = 80)
- test draw2, c = q0.95: floor 0.008 [0.006, 0.010], nearer | floor 0.276 [0.188, 0.386] (n = 76)
- test draw2, c = q0.99: floor 0.002 [0.001, 0.003], nearer | floor 0.000 [0.000, 0.168] (n = 19)

Pooled over draws: {"note": "the same 10000 test images against each of the three draws; shares only, no interval", "off_support": 0.9999, "near_midpoint_1/2_among_off": 0.0, "near_hull_1/3_among_off": 3.333666700003334e-05, "c=0.5": {"copy": 0.05486666666666667, "off_and_not_copy_of_all": 0.9451333333333334, "pair_average_among_off": 0.0018335166850018336, "floor_among_off": 0.007334066740007334, "nearer_given_floor_among_off": {"k": 55, "n": 220, "share": 0.25, "wilson95": [0.19740284366655653, 0.311177914564056]}}, "c=q0.95": {"copy": 0.05, "off_and_not_copy_of_all": 0.95, "pair_average_among_off": 0.001666833350001667, "floor_among_off": 0.0070007000700070005, "nearer_given_floor_among_off": {"k": 50, "n": 210, "share": 0.23809523809523808, "wilson95": [0.18552078794537208, 0.30007942926479336]}}, "c=q0.99": {"copy": 0.01, "off_and_not_copy_of_all": 0.99, "pair_average_among_off": 0.0, "floor_among_off": 0.0020668733540020667, "nearer_given_floor_among_off": {"k": 0, "n": 62, "share": 0.0, "wilson95": [0.0, 0.05834407296809256]}}}
