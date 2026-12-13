# Proposal 2: denoiser swap at sigma = s

off = fraction off-atom (d1/d2 >= 1/3); =L, =E = fraction whose nearest training image equals that of the learned / exact endpoint; d1 = median endpoint distance to the nearest image; abs-L = median distance of the exact->net endpoint to the learned endpoint.

## . (n=500; learned off-atom 1.000, exact off-atom 0.000, learned and exact share the nearest image 0.138)

| s | t | net->exact off | =L | =E | d1 | exact->net off | =L | =E | d1 | abs-L |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0.1667 | 0.000 | 0.306 | 0.522 | 0.000 | 1.000 | 0.472 | 0.422 | 18.851 | 6.118 |
| 2 | 0.3333 | 0.000 | 0.560 | 0.278 | 0.000 | 1.000 | 0.216 | 0.832 | 16.200 | 11.869 |
| 1 | 0.5000 | 0.000 | 0.896 | 0.160 | 0.000 | 0.956 | 0.138 | 1.000 | 9.208 | 18.529 |
| 0.5 | 0.6667 | 0.000 | 0.956 | 0.150 | 0.000 | 0.492 | 0.138 | 1.000 | 6.455 | 20.168 |
| 0.2 | 0.8333 | 0.000 | 0.986 | 0.138 | 0.000 | 0.070 | 0.138 | 1.000 | 4.219 | 21.604 |
| 0.1 | 0.9091 | 0.000 | 0.996 | 0.138 | 0.000 | 0.002 | 0.138 | 1.000 | 2.569 | 22.359 |
| 0.05 | 0.9524 | 0.000 | 0.998 | 0.138 | 0.000 | 0.000 | 0.138 | 1.000 | 1.374 | 22.783 |
| 0.02 | 0.9804 | 0.000 | 1.000 | 0.138 | 0.000 | 0.000 | 0.138 | 1.000 | 0.606 | 23.013 |

Reference curve: at the hand-over step, does the nearest image of the network's guess D(x_s), or of the state x_s, already equal that of the learned endpoint? Compare with net->exact =L.

| s | step | net->exact =L | nearest of D(x_s) =L | nearest of x_s =L |
|---|---|---|---|---|
| 5 | 8 | 0.306 | 0.630 | 0.330 |
| 2 | 9 | 0.560 | 0.786 | 0.564 |
| 1 | 11 | 0.896 | 0.950 | 0.886 |
| 0.5 | 12 | 0.956 | 0.964 | 0.952 |
| 0.2 | 13 | 0.986 | 0.982 | 0.984 |
| 0.1 | 14 | 0.996 | 0.994 | 0.996 |
| 0.05 | 15 | 0.998 | 1.000 | 1.000 |
| 0.02 | 16 | 1.000 | 1.000 | 1.000 |
