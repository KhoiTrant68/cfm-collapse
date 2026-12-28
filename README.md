<div align="center">

# Conditional flows copy their training set

### When do they stop, and what stops them?

**Khoi Tran** &middot; **Khang Tran**

[![Project page](https://img.shields.io/badge/Project-page-2b2b2b.svg)](https://khoitrant68.github.io/cfm-collapse/)
[![Demo](https://img.shields.io/badge/Demo-exact_flow-d55e00.svg)](https://khoitrant68.github.io/cfm-collapse/#demo)
[![License](https://img.shields.io/badge/License-Apache_2.0-555555.svg)](LICENSE)

<img src="docs/figures/anim_exact_flow.gif" width="100%" alt="The same random starting points under three exact flows. With one field and with guidance they all end on one of three training points. With four combined fields, 54% end on blends between the training points."/>

The same starts under three exact flows. One or two fields lead to a training point (triangles), four fields lead 54% of them to a blend (orange).

</div>

It is known that a flow or diffusion model that fits a finite set of images perfectly hands those images back. This repository holds the code and results of two papers in preparation.

## Results

**A. Which sampling tricks change that?** If no condition rules an image out, label noise, guidance and negative prompts only change which training image this exact flow ends on. Three or more fields, some of them subtracted, can send it to a blend instead. [More](paper_theory/README.md)

<img src="docs/figures/readme_blends.png" width="100%" alt="Eight pairs of CIFAR-10 training images with their blend between them, and the share of starting points that end on the blend: 18, 32, 33, 54, 85, 95, 95 and 97%."/>

<p align="center">Two prompts at once: the share of random starts that the exact flow takes to the blend. 2,000 CIFAR-10 images, ten times the threshold.</p>

**B. Do real networks copy too?** Trained on 500 or 2,000 images, they return to their own images where they miss unseen ones. For a public model trained on 50,000 images, seen and unseen images differ by 6 percentage points at most. [More](paper_mechanism/README.md)

<img src="docs/figures/readme_held_out_test.png" width="100%" alt="The held-out test and its result. Models trained on 500 or 2,000 images end on their training images from every takeover level, but on unseen images only when little noise is left. For the public model the two curves agree within 4 points."/>

<p align="center">EDM models of CIFAR-10, 500 samples per point. A larger run, with margins fixed in advance, bounds the last gap by 6 points.</p>

## Setup

```bash
git clone https://github.com/KhoiTrant68/cfm-collapse.git
cd cfm-collapse
uv sync    # CPU build of PyTorch

# Train a small conditional flow: under two minutes on a CPU
uv run python -m src.train --config configs/exp1_linear_gaussian.yaml --smoke-test
```

On Windows, if `import torch` fails with `c10.dll`, run `uv pip install msvc-runtime`.

## Reproduce

The saved outputs are in [`results/`](results/INDEX.md), so most of this needs no training.

| Goal | How | Needs |
|:--|:--|:--|
| Check the numbers of both papers | `PYTHONPATH=. uv run python scripts/checks/verify_paper_numbers.py` | CPU |
| Redraw the figures | `uv run bash scripts/figures/build_all.sh` ([all but one](scripts/README.md#paper-figures-and-their-scripts)) | CPU |
| Recompute the blends above | [three commands](paper_theory/README.md#replay-the-cifar-10-midpoint-figure) | CPU, SciPy |
| Run the held-out test | [three steps](paper_mechanism/README.md#run-the-held-out-test) | GPU, EDM, CIFAR-10 |
| Build the PDFs | `uv run python submit/build.py` ([targets](submit/README.md)) | LaTeX |

## Scope and limits

- **A** is about the exact field. Our networks in one and two dimensions, trained with label noise, did not reproduce the threshold, and whether deployed samplers reach blends is open.
- **B** uses one dataset and one deterministic sampler, and counts near-exact copies, pixel by pixel. Read with a network made to detect copies, the public model keeps a gap of 10 points when it takes over at level 1, against 93 for the 2,000-image model.

## Related work

That the exact flow returns its training set is known from [Gu et al. (2025)](https://arxiv.org/abs/2310.02664), [Bertrand et al. (2025)](https://arxiv.org/abs/2506.03719) and [Wan et al. (2025)](https://arxiv.org/abs/2412.18730). Combining prompts by adding guidance terms is due to [Liu et al. (2022)](https://arxiv.org/abs/2206.01714). Running the exact field first and the network afterwards follows the hybrid samplers of Bertrand et al. (2025) and [Liu et al. (2026)](https://arxiv.org/abs/2512.02826). The image models use [EDM](https://github.com/NVlabs/edm), the photos are from [CIFAR-10](https://www.cs.toronto.edu/~kriz/cifar.html).

## Citation

```bibtex
@misc{tran2026cfmcollapse,
  title  = {Conditional Flows Copy Their Training Set: When Do They Stop, and What Stops Them?},
  author = {Tran, Khoi and Tran, Khang},
  year   = {2026},
  howpublished = {\url{https://github.com/KhoiTrant68/cfm-collapse}}
}
```
