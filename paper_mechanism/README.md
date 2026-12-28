# Paper B: what a sampler owes to its training images

A diffusion sampler can end on a training image because it remembers it, or because any denoiser drifts to the nearest
of many nearby images. To tell the two apart, we swap the network and the exact field partway through sampling, once
with the exact field of the network's training images and once with that of as many images it never saw. Only the
difference is specific to the training set. On CIFAR-10 it is large for models trained on 500 or 2,000 images, and a
few percentage points at most for the public model trained on 50,000.

| Trained on | New samples | Seen images: half end there from | Unseen images: half end there from |
|:--|:-:|:-:|:-:|
| 500 images | 4% | every level | 0.15 |
| 500 images, second run | 4% | every level | 0.14 |
| 1,000 images, stopped early | 100% | 1.33 | 0.39 |
| 2,000 images | 47% | every level | 0.23 |
| 2,000 images, second run | 47% | every level | 0.22 |
| 50,000 images, same recipe | 100% | 0.53 | 0.54 |
| 50,000 images, public model | 100% | 0.56 | 0.56 |

"New" means not a near-exact copy: not three times closer to one training image than to the next. The last two columns
give the noise level from which at least half of the samples end on a reference image; we tried levels from 5 down to
0.02. The curves can be read off on the [project page](https://khoitrant68.github.io/cfm-collapse/#networks).

| File | Content |
|:--|:--|
| `main.tex` | the paper: nine pages, the proofs and the details of every run |
| `neurips_checklist.tex` | the reproducibility checklist |
| `figures/` | the figures and the data they are drawn from |
| `refs.bib` | the references |

## Build

From the repository root, with LaTeX installed:

```bash
uv run python submit/build.py B_neurips                              # into submit/pdf/
PYTHONPATH=. uv run python scripts/checks/verify_paper_numbers.py    # check the numbers
```

## Run the held-out test

This needs a GPU, a CUDA build of PyTorch (`uv sync` installs the CPU build), the
[EDM code](https://github.com/NVlabs/edm), its class-conditional CIFAR-10 model (`edm-cifar10-32x32-cond-vp.pkl`) and
the Python version of CIFAR-10. The outputs of our runs are in `results/`, so the last step also works without the
others, on a CPU.

```bash
# 1. Reference sets: the test images, and as many training images per class
python scripts/mechanism/prepare_e1.py --cifar-root <cifar> --out <refs>

# 2. Swap the network and the exact field at eight noise levels, for seen and for unseen images
python -m scripts.mechanism.n3_swap --network <model.pkl> --edm-repo <edm> --cifar-root <cifar> \
    --indices <refs>/public_seen1000_indices.npy --out <runs>/public_seen
python -m scripts.mechanism.n3_swap --network <model.pkl> --edm-repo <edm> \
    --data <refs>/cifar10_test.npz --out <runs>/public_unseen

# 3. Paired differences and intervals, from the runs stored in results/
PYTHONPATH=. python -m scripts.mechanism.paperB_seen_unseen_stats
```

One run of step 2 took about a minute on an H100. The subset models were trained with EDM's `train.py` on the
files that `scripts/mechanism/make_edm_cifar_subset.py` writes.

## Main results and their scripts

The scripts are in `scripts/mechanism/`. [`results/INDEX.md`](../results/INDEX.md) lists the older folders, and
[`scripts/README.md`](../scripts/README.md#paper-figures-and-their-scripts) says which script draws which figure.

| Result | Script | Output in `results/` |
|:--|:--|:--|
| Swaps on every model, seen and unseen images | `n3_swap.py`, `paperB_seen_unseen_stats.py` | `paperB_20261201/`, `paperB_20261203/` |
| Confirmatory run with margins fixed in advance | `paperB_r7_prereg.py`, `paperB_r7_confirm.py` | `paperB_rr_20261207/` |
| The same test in a copy-detection feature space | `paperB_feature_copies.py`, `paperB_feature_copies_paired.py` | `paperB_20261203/`, `paperB_rr_20261205/` |

Working notes on how the paper was put together are in
[`docs/plan/paperB_working_notes.md`](../docs/plan/paperB_working_notes.md).
