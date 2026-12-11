# Exact guided label averaging at a near-duplicate CIFAR-10 pair (B = 1, 512 sources)

Thresholds: {'0.5': 0.5, 'q0.95': 0.5030844211578369, 'q0.99': 0.6080743074417114}

## train 32496 (draw) + train 24236 (added): SSCD cos 0.960, pixel distance 7.22

main: r = 3.611, margin^2 = 22.5, h = 2.558

| w/w_c | midpoint | pair atoms | other atoms | unresolved |
|---|---|---|---|---|
| 0 | 0.000 | 1.000 | 0.000 | 0.000 |
| 0.5 | 0.000 | 1.000 | 0.000 | 0.000 |
| 0.9 | 0.000 | 1.000 | 0.000 | 0.000 |
| 1.1 | 0.037 | 0.963 | 0.000 | 0.000 |
| 2 | 0.125 | 0.875 | 0.000 | 0.000 |
| 5 | 0.107 | 0.893 | 0.000 | 0.000 |
| 10 | 0.086 | 0.914 | 0.000 | 0.000 |

rtol1e-8: r = 3.611, margin^2 = 22.5, h = 2.558

| w/w_c | midpoint | pair atoms | other atoms | unresolved |
|---|---|---|---|---|
| 0.9 | 0.000 | 1.000 | 0.000 | 0.000 |
| 1.1 | 0.037 | 0.963 | 0.000 | 0.000 |
| 2 | 0.125 | 0.875 | 0.000 | 0.000 |
| 5 | 0.107 | 0.893 | 0.000 | 0.000 |

blend: {"cos_a": 0.9838115572929382, "cos_b": 0.9845516681671143, "cos_ab": 0.9596009254455566, "max_cos_other": 0.37847891449928284, "pixel_d1": 3.6112112514087675, "pixel_d2": 3.6112112514087675, "pixel_nearest_two": [2000, 226], "ratio_test_off_support": true, "copy_of_both": {"0.5": true, "q0.95": true, "q0.99": true}}

## train 17988 (draw) + train 3655 (added): SSCD cos 0.932, pixel distance 8.18

main: r = 4.092, margin^2 = 39.7, h = 3.267

| w/w_c | midpoint | pair atoms | other atoms | unresolved |
|---|---|---|---|---|
| 0 | 0.000 | 1.000 | 0.000 | 0.000 |
| 0.5 | 0.000 | 1.000 | 0.000 | 0.000 |
| 0.9 | 0.000 | 1.000 | 0.000 | 0.000 |
| 1.1 | 0.039 | 0.961 | 0.000 | 0.000 |
| 2 | 0.357 | 0.643 | 0.000 | 0.000 |
| 5 | 0.869 | 0.131 | 0.000 | 0.000 |
| 10 | 0.992 | 0.008 | 0.000 | 0.000 |

blend: {"cos_a": 0.9481714963912964, "cos_b": 0.9623695611953735, "cos_ab": 0.931623637676239, "max_cos_other": 0.48871058225631714, "pixel_d1": 4.091622711048225, "pixel_d2": 4.091622711048225, "pixel_nearest_two": [2000, 1395], "ratio_test_off_support": true, "copy_of_both": {"0.5": true, "q0.95": true, "q0.99": true}}

## Midpoints of the paper's eight selected pairs

- [292, 1938]: cos_a 0.762, cos_b 0.783, cos_ab 0.730, copy of both {'0.5': True, 'q0.95': True, 'q0.99': True}
- [1491, 1514]: cos_a 0.802, cos_b 0.846, cos_ab 0.805, copy of both {'0.5': True, 'q0.95': True, 'q0.99': True}
- [158, 230]: cos_a 0.691, cos_b 0.702, cos_ab 0.516, copy of both {'0.5': True, 'q0.95': True, 'q0.99': True}
- [1578, 1677]: cos_a 0.701, cos_b 0.632, cos_ab 0.360, copy of both {'0.5': True, 'q0.95': True, 'q0.99': True}
- [81, 819]: cos_a 0.894, cos_b 0.792, cos_ab 0.754, copy of both {'0.5': True, 'q0.95': True, 'q0.99': True}
- [1104, 1984]: cos_a 0.201, cos_b 0.753, cos_ab 0.110, copy of both {'0.5': False, 'q0.95': False, 'q0.99': False}
- [1315, 1877]: cos_a 0.453, cos_b 0.619, cos_ab 0.230, copy of both {'0.5': False, 'q0.95': False, 'q0.99': False}
- [17, 678]: cos_a 0.704, cos_b 0.625, cos_ab 0.456, copy of both {'0.5': True, 'q0.95': True, 'q0.99': True}
