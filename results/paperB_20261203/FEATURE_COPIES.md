# Feature-space (SSCD) seen/unseen readouts (paper B, panel 2026-12-03, R13)

Feature copy: cosine similarity > 0.5 to the nearest reference image of the class.

| model | arm | learned copy | f=L s=5 | f=L s=1 | f=L s=0.5 | f-land s=1 | f-land s=0.2 | half f-land |
|---|---|---|---|---|---|---|---|---|
| public | seen | 0.114 | 0.034 | 0.026 | 0.028 | 0.808 | 0.998 | =1.44 |
| public | unseen | 0.092 | 0.024 | 0.024 | 0.022 | 0.708 | 1.000 | =1.31 |
| sub2000 | seen | 0.820 | 0.518 | 0.798 | 0.822 | 1.000 | 1.000 | >=5 |
| sub2000 | unseen | 0.038 | 0.034 | 0.054 | 0.056 | 0.066 | 0.720 | =0.286 |
