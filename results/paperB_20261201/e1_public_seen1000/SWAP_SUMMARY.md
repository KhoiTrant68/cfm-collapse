# Proposal 2: denoiser swap at sigma = s

off = fraction off-atom (d1/d2 >= 1/3); =L, =E = fraction whose nearest training image equals that of the learned / exact endpoint; d1 = median endpoint distance to the nearest image; abs-L = median distance of the exact->net endpoint to the learned endpoint.

## . (n=500; learned off-atom 1.000, exact off-atom 0.000, learned and exact share the nearest image 0.160)

| s | t | net->exact off | =L | =E | d1 | exact->net off | =L | =E | d1 | abs-L |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0.1667 | 0.000 | 0.384 | 0.478 | 0.000 | 0.998 | 0.452 | 0.548 | 19.465 | 7.994 |
| 2 | 0.3333 | 0.000 | 0.614 | 0.294 | 0.000 | 0.998 | 0.216 | 0.864 | 16.385 | 13.705 |
| 1 | 0.5000 | 0.000 | 0.900 | 0.176 | 0.000 | 0.884 | 0.160 | 1.000 | 9.320 | 19.871 |
| 0.5 | 0.6667 | 0.000 | 0.950 | 0.168 | 0.000 | 0.424 | 0.160 | 1.000 | 6.540 | 21.458 |
| 0.2 | 0.8333 | 0.000 | 0.980 | 0.164 | 0.000 | 0.044 | 0.160 | 1.000 | 4.273 | 22.763 |
| 0.1 | 0.9091 | 0.000 | 0.994 | 0.160 | 0.000 | 0.002 | 0.160 | 1.000 | 2.596 | 23.562 |
| 0.05 | 0.9524 | 0.000 | 1.000 | 0.160 | 0.000 | 0.000 | 0.160 | 1.000 | 1.373 | 24.000 |
| 0.02 | 0.9804 | 0.000 | 1.000 | 0.160 | 0.000 | 0.000 | 0.160 | 1.000 | 0.603 | 24.257 |

Reference curve: at the hand-over step, does the nearest image of the network's guess D(x_s), or of the state x_s, already equal that of the learned endpoint? Compare with net->exact =L.

| s | step | net->exact =L | nearest of D(x_s) =L | nearest of x_s =L |
|---|---|---|---|---|
| 5 | 8 | 0.384 | 0.712 | 0.416 |
| 2 | 9 | 0.614 | 0.834 | 0.618 |
| 1 | 11 | 0.900 | 0.948 | 0.902 |
| 0.5 | 12 | 0.950 | 0.962 | 0.954 |
| 0.2 | 13 | 0.980 | 0.990 | 0.976 |
| 0.1 | 14 | 0.994 | 1.000 | 0.996 |
| 0.05 | 15 | 1.000 | 1.000 | 0.998 |
| 0.02 | 16 | 1.000 | 1.000 | 1.000 |
