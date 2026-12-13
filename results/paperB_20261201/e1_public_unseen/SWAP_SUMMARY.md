# Proposal 2: denoiser swap at sigma = s

off = fraction off-atom (d1/d2 >= 1/3); =L, =E = fraction whose nearest training image equals that of the learned / exact endpoint; d1 = median endpoint distance to the nearest image; abs-L = median distance of the exact->net endpoint to the learned endpoint.

## . (n=500; learned off-atom 1.000, exact off-atom 0.000, learned and exact share the nearest image 0.188)

| s | t | net->exact off | =L | =E | d1 | exact->net off | =L | =E | d1 | abs-L |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0.1667 | 0.000 | 0.396 | 0.506 | 0.000 | 1.000 | 0.452 | 0.554 | 19.800 | 8.335 |
| 2 | 0.3333 | 0.000 | 0.608 | 0.306 | 0.000 | 1.000 | 0.248 | 0.896 | 16.574 | 13.508 |
| 1 | 0.5000 | 0.000 | 0.896 | 0.200 | 0.000 | 0.924 | 0.188 | 1.000 | 9.564 | 20.121 |
| 0.5 | 0.6667 | 0.000 | 0.956 | 0.192 | 0.000 | 0.420 | 0.188 | 1.000 | 6.614 | 21.895 |
| 0.2 | 0.8333 | 0.000 | 0.988 | 0.188 | 0.000 | 0.072 | 0.188 | 1.000 | 4.342 | 23.180 |
| 0.1 | 0.9091 | 0.000 | 0.992 | 0.190 | 0.000 | 0.002 | 0.188 | 1.000 | 2.613 | 23.981 |
| 0.05 | 0.9524 | 0.000 | 0.998 | 0.188 | 0.000 | 0.000 | 0.188 | 1.000 | 1.391 | 24.475 |
| 0.02 | 0.9804 | 0.000 | 0.998 | 0.188 | 0.000 | 0.000 | 0.188 | 1.000 | 0.608 | 24.719 |

Reference curve: at the hand-over step, does the nearest image of the network's guess D(x_s), or of the state x_s, already equal that of the learned endpoint? Compare with net->exact =L.

| s | step | net->exact =L | nearest of D(x_s) =L | nearest of x_s =L |
|---|---|---|---|---|
| 5 | 8 | 0.396 | 0.652 | 0.424 |
| 2 | 9 | 0.608 | 0.810 | 0.634 |
| 1 | 11 | 0.896 | 0.942 | 0.908 |
| 0.5 | 12 | 0.956 | 0.982 | 0.952 |
| 0.2 | 13 | 0.988 | 0.996 | 0.986 |
| 0.1 | 14 | 0.992 | 0.998 | 0.992 |
| 0.05 | 15 | 0.998 | 0.998 | 0.998 |
| 0.02 | 16 | 0.998 | 0.998 | 0.998 |
