# Paper B: GPU plan for the 2026-12-01 panel (ICLR/ICML/NeurIPS)

Purpose: close the items of `docs/review/paperB_panel_2026-12-01_mlconf/editorial_decision.md` that need new
runs, starting with the three that drive the blocks: R13 (DA C1, D3 block), R1 (D6) and R5 (D1).
Nothing below has run yet. The rules of `/mnt/data/khoitm8/env.sh` apply: GPU 6 only, never touch the NVIDIA driver
or CUDA, all files under `/mnt/data/khoitm8`.

## What is already here, and what is missing

- **Swap code is ready.** `scripts/mechanism/n3_swap.py` already takes `--seed` (latent seed), `--indices` (which
  training images form the exact field), `--data` (any npz with `X`, `labels`) and `--swap-sigmas`.
- **A swap run is cheap.** Recorded GPU times for 500 samples and 8 swap levels in both directions:
  255 s (public), 263 s (500 images) and 255 s (1000 images), from the `swap_run.json` files.
- **On this server (lab09):** the public model `models/edm/edm-cifar10-32x32-cond-vp.pkl`, the EDM code in
  `third_party/edm`, CIFAR-10 train and test in `datasets/cifar10`, and the `cfm` conda env.
- **Missing on this server:** the subset models. They were trained on the other host (`/home/jovyan/cfm-research/...`):
  - `results/n3_edm_sub500_20261115/train_sub500_s0/.../network-snapshot-010000.pkl`
  - `results/n3_edm_sub500s1_20261117/train_sub500_s1/.../network-snapshot-010000.pkl`
  - `results/n3_edm_sub2000_20261117/train_sub2000_s0/.../network-snapshot-010000.pkl`
  - `results/n3_edm_timing_20261110/train_sub1000_s0/.../network-snapshot-000500.pkl`
  - and their `data/edm_subsets/cifar10_sub*_indices.npy`.
  Each snapshot is about 0.2 GB. **The author must copy them to `/mnt/data/khoitm8/models/edm/subsets/`** (step E0),
  or run E1 and E2 on the other host.
- **The 2000-image model fits R5 well.** It was trained with the same recipe as the 500-image models (10 Mimg, no
  augmentation) and copies about half of its samples (off-atom 0.501, `results/n3_edm_sub2000_20261117/N3_SUMMARY.md`).
  It gives a contrast inside one recipe without any new training.
- **GPU 6 at planning time:** 31 GB of 80 GB used and 24% utilisation by another process. One EDM swap run needs a few
  GB, so it can run alongside.

## Experiments

### E0. Preparation (no GPU)
- Copy the four subset snapshots and their index files (see above). Write a CIFAR-10 test npz (`X` in [-1, 1],
  `labels`) for E1.
- Make disjoint reference index sets: for each subset model, 50 images per class from the training set that are not
  in its subset (seed 0).
- Add about 20 lines to `n3_swap.py`: in the `learned` run, record at each swap level the nearest reference image of
  D_θ(x_s). This gives the reference curve that R1 asked for in S6, "is =L more than a nearest-image proxy".
- **Register the predictions of E1 below before any run** (this file, dated 2026-12-01). This answers the earlier
  critique that predictions had no verifiable timestamp.

### E1. Disjoint reference set, R13 / DA C1 (blocking, about 30 GPU-min)
Rerun net→exact, but build the exact field from images the network never saw. Read out =L (does the exact field reach
the reference image nearest to the network's own output) and the S6 proxy curve.
- public model: reference = CIFAR-10 test set (10,000 images, 1000 per class), via `--data`.
- 500-image (seed 0) and 2000-image models: reference = the disjoint set from E0, via `--indices`.

The public model also gets a seen reference of the same size (1000 training images per class), so that its seen and
unseen references differ only in having been seen. The runs are packaged in
`revision_wip/paperB_gpu_bundle/` (`run_e1e2.sh`) for the host that holds the subset models (decided 2026-12-01).

Registered prediction and decision rule (=L at s = 1 and s = 0.5, unseen against seen):
- **If =L with the disjoint reference stays within 5 points of =L with the training set**, the "choice" is a
  geometric property of nearest-image order (C1 holds). Then the title claim "chosen early" is restated as what the
  network's state fixes, not as a decision about its own training images, and the "choice" paragraphs follow suit.
- **If =L drops by 10 points or more on the memorising model but not on the public model**, the network-specific
  reading holds. The paper reports both curves.
- Between 5 and 10 points: report both and do not claim either reading.

### E2. Replicates, R1 / R10 (blocking, about 40 GPU-min)
- Run swaps on the existing 500-image (seed 1) and 2000-image models, with the same settings as Table 1.
- Add latent seed 1 for all five models (public, 1000@0.5 Mimg, 500 s0, 500 s1, 2000).
- That makes 7 new runs, about 5 minutes each.
- Report between-model and between-seed spread. "On every model" becomes "on the k models swapped", with the range.

### E3. Recipe confound, R5 (D1 block)
- **E3a (free, part of E2):** the 2000-image model has the same recipe as the 500-image models and copies about 50%,
  against about 96% for the 500-image models. Its swap curves give a dose-response inside one recipe.
- **E3b (optional, the costly one):** train one model on all 50,000 images with the subset recipe (10 Mimg, no
  augmentation), then run N3 and the swaps on it. This separates training-set size from recipe at the non-memorising
  end.
  - Training time: about 6–10 h on one H100 (estimate, not measured).
  - Then about 1 h for the copy-rate evaluation and the swaps.
  - Decide after E1–E2.

### E4. Preconditioning null control, R11 (about 10 min, CPU or GPU)
Compute the relative error and the radial ratio of the null denoiser D = x along the stored trajectories, next to
D_θ. If the null denoiser also tends to one near σ = 0, say in Section 5.4 which part of the "mechanism" reading comes
from the parameterisation.

### E5. A second dataset, R2 (optional)
- **E5a (about 1 h):** the public EDM AFHQv2-64 model (unconditional) with the exact field over the AFHQv2 training set
  (about 15,000 images). Run the net→exact and exact→net swaps.
  - Needs a download of the dataset and checkpoint, about 1 GB.
  - Gives a second dataset and resolution for the non-memorising side only.
- **E5b (costly):** a memorising AFHQ subset model at 64×64. It needs a training run of roughly a day; decide after E5a.

### E6. Re-analysis (CPU, after E1–E2)
- R7: give the half-landing level as a range across criteria.
- R8: report the "≥97%" figure with its subgroup size and Wilson intervals.
- R10: rewrite the abstract numbers from the replicated runs.
- R9: write down compute and the release plan for checkpoints and per-sample outputs.

## Order and total cost

| Step | GPU time | Blocks it addresses | Needs |
|---|---|---|---|
| E0 | none | (enables E1/E2) | author copies checkpoints |
| E1 | ~30 min | D3 (R13) | E0 |
| E2 (+E3a) | ~40 min | D6 (R1), part of D1 (R5) | E0 |
| E4 | ~10 min | R11 | none |
| E6 | none | R7, R8, R10 | E1, E2 |
| E3b | ~7–11 h | D1 (R5) fully | decision after E2 |
| E5a | ~1 h + download | R2 (partly) | decision |
| E5b | ~1 day | R2 | decision after E5a |

The core (E0–E2, E4, E6) costs about 1.5 GPU-hours on GPU 6 once the checkpoints are here. E3b and E5 are the two
large decisions. Every run writes to a new dated folder under `results/`, so no stored result is overwritten.
