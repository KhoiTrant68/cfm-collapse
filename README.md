<div align="center">

# Conditional flows copy their training set

### When do they stop, and what stops them?

**Khoi Tran** &middot; **Khang Tran**

[**Project page**](https://khoitrant68.github.io/cfm-collapse/) &nbsp;&middot;&nbsp; [**Try the exact flow**](https://khoitrant68.github.io/cfm-collapse/#demo) &nbsp;&middot;&nbsp; [**Reproduce**](#reproduce) &nbsp;&middot;&nbsp; [**Cite**](#citation)

[![Python](https://img.shields.io/badge/Python-3.10--3.12-3776AB.svg)](https://www.python.org)
[![PyTorch](https://img.shields.io/badge/PyTorch-2.2+-EE4C2C.svg)](https://pytorch.org)
[![License](https://img.shields.io/badge/License-Apache_2.0-555555.svg)](LICENSE)

<img src="docs/figures/anim_exact_flow.gif" width="100%" alt="The same random starting points under three exact flows. With one field and with guidance they all end on one of three training points. With four combined fields, 54% end on blends between the training points."/>

</div>

The same starting points under three exact flows. One field and guidance take them all to a training point (triangles). Four combined fields take 54% of them to a blend (orange).

## In short

Train a flow or diffusion model on a finite set of images, and the network that fits them perfectly is known exactly: it hands the training images back. Real networks do not always do so. This repository holds the code and the results behind two papers in preparation.

| | Question | Answer |
|:-:|:--|:--|
| [**A**](#a-where-the-exact-flow-ends) | Which sampling tricks move the exact flow off its training set? | Label noise, guidance and any other fixed pair of fields do not. Three or more fields, some of them subtracted, can: the flow then ends on a **blend** of training images. |
| [**B**](#b-what-a-real-network-owes-to-its-training-images) | How much of what a real network does is specific to the images it was trained on? | A lot with 500 or 2,000 training images. **A few percentage points at most** for the public CIFAR-10 model, trained on 50,000. |

## A. Where the exact flow ends

If the condition singles out one training image $x_i$, the velocity field that minimises the training loss is

$$v(x,t)=\frac{x_i-x}{1-t},$$

and its flow takes every starting point to $x_i$. Samplers rarely use this field as it is: they combine several. What counts is how many, and with which signs.

| Trick | Fields | Where the exact flow ends |
|:--|:-:|:--|
| Label noise | 1 | on a training image |
| Average over labels, positive weights | any number | on a training image |
| Guidance, negative prompt, any fixed pair | 2 | on a training image |
| Several prompts at once (conjunction) | 3 or more, one subtracted | on a training image or, above a threshold, **on a blend** |
| The same with plain class labels | 3 or more, one subtracted | **on a blend** at any strength |

In the first four rows, every condition leaves every training image some probability, and "on a training image" means from almost every starting point.

The threshold is exact. Take two prompts that tell two training images apart by log-odds $\pm 2B$, and no third image as near to the midpoint of the two. The flow for both prompts ends on that midpoint with positive probability exactly when the guidance strength is $w > 1/\sinh^2 B$. It happens with real images:

<img src="docs/figures/readme_blends.png" width="100%" alt="Eight pairs of CIFAR-10 training images with their blend between them, and the share of starting points that end on the blend: 18, 32, 33, 54, 85, 95, 95 and 97%."/>

Eight pairs of CIFAR-10 training images, their blends, and the share of 512 starting points that end there. This is the exact flow for both prompts over 2,000 training images, at ten times the threshold.

With plain class labels there is no threshold. In our runs on 2,000 CIFAR-10 images, at four strengths, at least 92% of 1,080 starting points ended halfway between one image of each class, and none on a training image.

## B. What a real network owes to its training images

A real network only approximates the exact field, and only its errors can make an image new. A sample that ends on a training image can be a sign of memory. It can also mean less: close to many images, any denoiser drifts to the nearest one. We add a control that tells the two apart. The exact field steers the first part of sampling, then the network takes over. We do this once with the exact field of the network's training images, and once with the exact field of as many images it never saw.

<img src="docs/figures/readme_held_out_test.png" width="100%" alt="The held-out test and its result. Models trained on 500 or 2,000 images end on their training images from every takeover level, but on unseen images only when little noise is left. For the public model the two curves agree within 4 points."/>

Class-conditional EDM models of CIFAR-10, 500 samples per point. Only the orange gap between seen and unseen images is specific to the training set.

| Trained on | New samples | Seen images: half end there from | Unseen images: half end there from |
|:--|:-:|:-:|:-:|
| 500 images | 4% | every level | 0.15 |
| 500 images, second run | 4% | every level | 0.14 |
| 1,000 images, stopped early | 100% | 1.33 | 0.39 |
| 2,000 images | 47% | every level | 0.23 |
| 2,000 images, second run | 47% | every level | 0.22 |
| 50,000 images, same recipe | 100% | 0.53 | 0.54 |
| 50,000 images, public model | 100% | 0.56 | 0.56 |

The last two columns give the noise level from which at least half of the samples end on a reference image; we tried levels from 5 down to 0.02. "New" means not a near-exact copy: not three times closer to one training image than to the next. For the public model, a larger run with margins fixed in advance puts the gap at 6 points or less.

## Quick start

```bash
git clone https://github.com/KhoiTrant68/cfm-collapse.git
cd cfm-collapse
uv sync          # CPU build of PyTorch
uv run python -m src.train --config configs/exp1_linear_gaussian.yaml --smoke-test
```

The last command trains a small conditional flow and takes under two minutes on a CPU. On Windows, if `import torch` fails with `c10.dll`, run `uv pip install msvc-runtime`.

## Reproduce

The saved outputs are in `results/`, so most checks need no training. Run everything from the repository root.

| Goal | How | Needs |
|:--|:--|:--|
| Check the numbers printed in both papers against the saved outputs | `PYTHONPATH=. uv run python scripts/checks/verify_paper_numbers.py` | CPU |
| Redraw the figures of the papers | `uv run bash scripts/figures/build_all.sh` ([which script draws which](scripts/README.md#paper-figures-and-their-scripts)) | CPU, a few minutes |
| Recompute the CIFAR-10 blends from saved states | [three commands](paper_theory/README.md#replay-the-cifar-10-midpoint-figure) | CPU, SciPy, a few minutes |
| Run the held-out test | [`scripts/mechanism/n3_swap.py`](scripts/mechanism/n3_swap.py) ([steps](paper_mechanism/README.md#run-the-held-out-test)) | GPU, EDM code, CIFAR-10 |
| Build the PDFs and supplements | `uv run python submit/build.py` ([targets](submit/README.md)) | LaTeX |

One figure of paper B, `fig_test_idea.pdf`, needs samples that are too large for git; [`scripts/README.md`](scripts/README.md#paper-figures-and-their-scripts) says how to make them.

<details>
<summary>The first experiments, EXP-1 to EXP-3</summary>

```bash
uv run python -m src.train --config configs/exp1_linear_gaussian.yaml \
    --set run_name=exp1_cond_seed0 seed=0 model.conditional=true
uv run python scripts/experiments/analyze_exp1.py --cond "results/exp1/exp1_cond_seed*" \
    --uncond "results/exp1/exp1_uncond_seed*" --out results/exp1/_analysis
```

- **EXP-1** (linear-Gaussian, CPU): `scripts/infra/run_exp1.sh` runs all seeds, `scripts/experiments/run_sweeps.py` the sweeps.
- **EXP-2** (Gaussian mixture) and **EXP-3** (MNIST and CIFAR-10 inpainting): `src/train_exp2.py` and `src/train_exp3.py`, with configurations in `configs/`.
- **Long runs:** `--max-hours H` and `--resume CKPT`; `scripts/infra/kaggle_run.py` chains sessions.
- Findings per experiment: [`results/RESULTS.md`](results/RESULTS.md).

</details>

<details>
<summary>Animations</summary>

<img src="docs/figures/anim_cifar_training.gif" width="80%" alt="Six completions of one half-hidden CIFAR-10 photo during training. They start different and end identical to one training photo."/>

Six completions of the same half-hidden CIFAR-10 photo at growing training iterations. They start different and end identical to one training photo (last column).

<img src="docs/figures/anim_collapse.gif" width="80%" alt="Three exact flows from the same sources: exact labels, noisy labels and noisy endpoints."/>

Three exact flows from the same sources. Left: exact labels, all end on one image. Middle: noisy labels, the ends are still training images. Right: noise on the endpoint, the only one of the three that leaves the training set.

They are drawn by [`make_project_animations.py`](scripts/figures/make_project_animations.py) and [`make_collapse_animation.py`](scripts/figures/make_collapse_animation.py); more are in [`docs/figures/`](docs/figures/).

</details>

## Repository

| Folder | Content |
|:--|:--|
| [`src/`](src/) | problems, models, flows (interpolant, loss, ODE solver), metrics and `train.py` |
| [`configs/`](configs/) | YAML configurations; `--set a.b=c` overrides a value |
| [`scripts/`](scripts/README.md) | experiments, analyses, figures and checks, by role |
| [`results/`](results/INDEX.md) | saved outputs, with an index of folders and scripts |
| [`paper_theory/`](paper_theory/README.md) | sources of paper A |
| [`paper_mechanism/`](paper_mechanism/README.md) | sources of paper B |
| [`docs/`](docs/) | [theory notes](docs/THEORY.md), notation, plans and pictures |
| [`submit/`](submit/README.md) | builds the PDFs and their supplements |
| [`website/`](website/) | the project page |

## Scope and limits

- Part A is about the exact field. Our standard networks in one and two dimensions, trained with label noise, did not reproduce the threshold. Whether deployed samplers that combine prompts reach blends is open.
- Part B uses one dataset, CIFAR-10, and one deterministic sampler, with no training-set sizes between 2,000 and 50,000.
- Part B counts near-exact copies, pixel by pixel. Read with a network made to detect copies, the public model keeps a small gap: 10 points when it takes over at level 1, against 93 for the 2,000-image model.

## Related work

That the exact flow returns its training set is known; see [Gu et al. (2025)](https://arxiv.org/abs/2310.02664), [Bertrand et al. (2025)](https://arxiv.org/abs/2506.03719) and [Wan et al. (2025)](https://arxiv.org/abs/2412.18730). Asking for several prompts at once by adding guidance terms is due to [Liu et al. (2022)](https://arxiv.org/abs/2206.01714). Running the exact field first and the network afterwards follows the hybrid samplers of Bertrand et al. (2025) and [Liu et al. (2026)](https://arxiv.org/abs/2512.02826). The image models use [EDM](https://github.com/NVlabs/edm) (Karras et al., 2022).

## Citation

The two papers are in preparation. Until then, please cite the repository:

```bibtex
@misc{tran2026cfmcollapse,
  title  = {Conditional Flows Copy Their Training Set: When Do They Stop, and What Stops Them?},
  author = {Tran, Khoi and Tran, Khang},
  year   = {2026},
  howpublished = {\url{https://github.com/KhoiTrant68/cfm-collapse}}
}
```

## License

[Apache License 2.0](LICENSE). The photos are from [CIFAR-10](https://www.cs.toronto.edu/~kriz/cifar.html).
