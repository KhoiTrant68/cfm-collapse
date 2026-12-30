<div align="center">

# Conditional flows copy their training set

**What makes a flow model stop copying its training images, and do real networks copy them?**

**Khoi Tran**<sup>1*</sup> &middot; **Minh-Khang Tran**<sup>2*</sup> &middot; **Minh-Hieu Duong**<sup>3</sup>

<sup>1</sup>FPT Smart Cloud &ensp; <sup>2</sup>NTNU, Gj&oslash;vik &ensp; <sup>3</sup>Viettel Networks &ensp; <sup>*</sup>Equal contribution

[![Paper](https://img.shields.io/badge/Paper-arXiv_2612.47173-A34730.svg)](https://arxiv.org/abs/2612.47173)
[![Project page](https://img.shields.io/badge/Project-page-292724.svg)](https://khoitrant68.github.io/cfm-collapse/)
[![Demo](https://img.shields.io/badge/Demo-exact_flow-A34730.svg)](https://khoitrant68.github.io/cfm-collapse/#demo)
[![License](https://img.shields.io/badge/License-Apache_2.0-625C56.svg)](LICENSE)

<img src="docs/figures/anim_exact_flow.gif" width="100%" alt="The same random starting points under three exact flows. With one field and with guidance they all end on one of three training points. With four combined fields, 54% end on blends between the training points."/>

**Figure 1.** The same starting points under three exact flows. One or two fields lead to a training point (triangles); four fields lead 54% of them to a blend (orange).

</div>

## In short

| | |
|:--|:--|
| **Problem** | A flow or diffusion model that fits a finite set of images perfectly hands those images back. |
| **Goal** | Find which sampling tricks change that, and separate what a network remembers from what any denoiser would do. |
| **Idea** | Prove it for the perfect (exact) field first, then test real networks against images they have never seen. |
| **Result** | If every condition assigns positive probability to every training image, a blend needs three or more fields, some subtracted. Networks trained on 500 or 2,000 images return to their own images. |

## How it works

A flow model starts from random noise and follows a velocity field until the noise is an image. For a finite training set the perfect ("exact") field can be written down, so where it ends can be proved. Deployed image models have been caught repeating training pictures ([Carlini et al., 2023](https://arxiv.org/abs/2301.13188)), so it helps to know which knobs can move the endpoint at all.

For real networks we let the exact field of a set of reference images steer first and the network finish. We run this with seen and with unseen images; only the difference is specific to the training set.

This repository holds the code and results of two papers. [Paper A](paper_theory/README.md), on the exact field, is on [arXiv](https://arxiv.org/abs/2612.47173). [Paper B](paper_mechanism/README.md), on trained networks, is in preparation; the held-out test comes from it. Neither has been peer reviewed.

## Results

**Table 1.** Where the exact flow ends. In the first four rows every condition assigns positive probability to every training image.

| Sampling trick | Fields | Endpoint |
|:--|:-:|:--|
| Label noise | 1 | a training image |
| Average over labels, positive weights | any | a training image |
| Guidance, negative prompt, any fixed pair | 2 | a training image |
| Several prompts at once | 3+, one subtracted | a training image, or a **blend** above a threshold |
| The same with plain class labels | 3+, one subtracted | a **blend** at any strength |

<img src="docs/figures/readme_blends.png" width="100%" alt="Eight pairs of CIFAR-10 training images with their blend between them, and the share of starting points that end on the blend: 18, 32, 33, 54, 85, 95, 95 and 97%."/>

**Figure 2.** Two prompts at once: the share of random starts that the exact flow takes to the blend of two photos. 2,000 CIFAR-10 images, ten times the threshold.

<img src="docs/figures/readme_held_out_test.png" width="100%" alt="The held-out test and its result. Models trained on 500 or 2,000 images end on their training images from every takeover level, but on unseen images only when little noise is left. For the public model the two curves agree within 4 points."/>

**Figure 3.** The held-out test on EDM models of CIFAR-10, 500 samples per point. A larger run, with margins fixed in advance, bounds the public model's gap by 6 points.

1. For two prompts that each favour one image, with no third image as near to the midpoint, the blend appears exactly above a strength threshold.
2. When the network takes over at noise level 1, the 2,000-image model ends on a reference image for 100% of samples with seen images and 0.2% with unseen ones.
3. For a public model trained on 50,000 images, seen and unseen differ by 6 percentage points at most.

## Limitations

- The proofs are about the exact field. Our networks in one and two dimensions, trained with label noise, did not reproduce the threshold.
- The network test uses one dataset and one deterministic sampler, and counts near-exact copies pixel by pixel. Read with a network made to detect copies, the public model keeps a gap of 10 points at takeover level 1, against 93 for the 2,000-image model.

## Next

Whether trained networks and deployed samplers reach these blends is still open. So is whether guidance towards a single class can reach one.

## Use it

```bash
git clone https://github.com/KhoiTrant68/cfm-collapse.git
cd cfm-collapse
uv sync    # CPU build of PyTorch

# Train a small conditional flow: under two minutes on a CPU
uv run python -m src.train --config configs/exp1_linear_gaussian.yaml --smoke-test
```

On Windows, if `import torch` fails with `c10.dll`, run `uv pip install msvc-runtime`.

<details>
<summary><b>Reproduce the results</b></summary>

The saved outputs are in [`results/`](results/INDEX.md), so most of this needs no training.

| Goal | How | Needs |
|:--|:--|:--|
| Check the numbers of both papers | `PYTHONPATH=. uv run python scripts/checks/verify_paper_numbers.py` | CPU |
| Redraw the figures | `uv run bash scripts/figures/build_all.sh` ([all but one](scripts/README.md#paper-figures-and-their-scripts)) | CPU |
| Recompute the blends above | [three commands](paper_theory/README.md#replay-the-cifar-10-midpoint-figure) | CPU, SciPy |
| Run the held-out test | [three steps](paper_mechanism/README.md#run-the-held-out-test) | GPU, EDM, CIFAR-10 |
| Build the PDFs | `uv run python submit/build.py` ([targets](submit/README.md)) | LaTeX |

</details>

## Related work

<details>
<summary><b>What this builds on</b></summary>

That the exact flow returns its training set is known from [Gu et al. (2025)](https://arxiv.org/abs/2310.02664), [Bertrand et al. (2025)](https://arxiv.org/abs/2506.03719) and [Wan et al. (2025)](https://arxiv.org/abs/2412.18730). Combining prompts by adding guidance terms is due to [Liu et al. (2022)](https://arxiv.org/abs/2206.01714). Running the exact field first and the network afterwards follows the hybrid samplers of Bertrand et al. (2025) and [Liu et al. (2026)](https://arxiv.org/abs/2512.02826). The image models use [EDM](https://github.com/NVlabs/edm), the photos are from [CIFAR-10](https://www.cs.toronto.edu/~kriz/cifar.html).

</details>

## Citation

```bibtex
@misc{tran2026interventions,
  title         = {Which Interventions Leave the Training Set? Guidance and Composition in Exact Conditional Flow Matching},
  author        = {Tran, Khoi and Tran, Minh-Khang and Duong, Minh-Hieu},
  year          = {2026},
  eprint        = {2612.47173},
  archivePrefix = {arXiv},
  primaryClass  = {cs.LG},
  url           = {https://arxiv.org/abs/2612.47173}
}
```
