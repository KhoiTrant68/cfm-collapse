# Paper A: where the exact flow ends

The extended version is on arXiv: [2612.47173](https://arxiv.org/abs/2612.47173).

Which sampling tricks move the exact flow of conditional flow matching off its training set? If every condition
leaves every training example some probability, label noise, positive averages, guidance and any other fixed pair of
fields do not: almost every starting point ends on a training example. Three or more fields, some of them subtracted,
can end on a blend of training examples. The exact flow can be tried on the
[project page](https://khoitrant68.github.io/cfm-collapse/#demo).

| Trick | Fields | Where the exact flow ends |
|:--|:-:|:--|
| Label noise | 1 | on a training image |
| Average over labels, positive weights | any number | on a training image |
| Guidance, negative prompt, any fixed pair | 2 | on a training image |
| Several prompts at once (conjunction) | 3 or more, one subtracted | on a training image or, above a threshold, **on a blend** |
| The same with plain class labels | 3 or more, one subtracted | **on a blend** at any strength |

In the first four rows, every condition leaves every training image some probability. The threshold is exact: take two
prompts that tell two training images apart by log-odds $\pm 2B$, and no third image as near to the midpoint of the two.
The flow for both prompts ends on that midpoint with positive probability exactly when the guidance strength is
$w > 1/\sinh^2 B$. With plain class labels there is no threshold: in our runs on 2,000 CIFAR-10 images, at four
strengths, at least 92% of 1,080 starting points ended halfway between one image of each class.

| File | Content |
|:--|:--|
| `main_conf.tex` | the short version: eight pages and an appendix |
| `main.tex` | the extended version, with every proof and check |
| `figures/` | the figures and the data they are drawn from |
| `refs.bib` | the references of both versions |

## Build

From the repository root, with LaTeX installed:

```bash
uv run python submit/build.py A_icml_conf A_icml      # short and extended version, into submit/pdf/
```

The two versions are parallel copies, so a change to the shared text goes into both. They cite each other by number.
A script writes these numbers into both files, from the labels of the last build:

```bash
uv run python submit/build.py A_icml_conf A_icml
uv run python scripts/checks/make_concordance_A.py    # with --check: test, change nothing
uv run python submit/build.py A_icml_conf A_icml supp_A
```

## Check the numbers

Each run reads the tables of one version, so run it for both:

```bash
PYTHONPATH=. uv run python scripts/checks/verify_paper_numbers.py
PAPER_A_TEX=paper_theory/main_conf.tex PYTHONPATH=. uv run python scripts/checks/verify_paper_numbers.py
```

## Main results and their scripts

The scripts are in `scripts/theory/` unless another folder is given. [`results/INDEX.md`](../results/INDEX.md) lists all
of them, and [`scripts/README.md`](../scripts/README.md#paper-figures-and-their-scripts) says which script draws which
figure.

| Result | Script | Output in `results/` |
|:--|:--|:--|
| Maps of the triangle: where each starting point ends | `theory_basin_map.py` | `theory_basin_map_20261121/` |
| Paths of the exact flows | `exact_flow_paths.py` | `exact_flow_paths_20261224/` |
| Signed combinations of fields at a tie | `signed_combinations_check.py`, `signed_combinations_probability.py` | `theory_signed_combinations_20261121/`, `theory_signed_probability_20261121/` |
| Blends of pairs of CIFAR-10 images | `cifar_composition_exact.py`, `replay_cifar_composition.py` | `cifar_composition_replay/` |
| Two CIFAR-10 classes at once, plain labels | `cifar_class_conjunction.py` | `cifar_class_conjunction_20261226/` |
| Copy filters applied to blends | `scripts/experiments/cifar_blend_filters.py` | `cifar_blend_filters_20261226/` |
| Networks trained on the same problems | `learned_composition.py`, `learned_composition_2d.py` | `learned_composition_20261021/`, `learned_composition_2d_20261021/` |

## Replay the CIFAR-10 midpoint figure

From the repository root or an extracted copy of `submit/supp_A.zip`, run these CPU
commands with NumPy, SciPy, Matplotlib and Pillow installed. With uv, write `uv run --with scipy python` for
`python`. The second command takes two to three minutes, the others a few seconds.

```bash
python -m scripts.theory.replay_cifar_composition
python scripts/theory/audit_cifar_handoffs.py --compare-replays results/cifar_composition_replay --sources-csv audit_sources.csv > audit.json
python scripts/figures/make_theory_cifar_composition_figure.py
```

The first command recomputes endpoint labels for eight selected pairs, twelve random
pairs and four sensitivity settings from the archived 2,000-image handoffs. It retains
decisions made before handoff. The second compares each label, including which atom
was reached, against independent backward integrations bracketing the basin boundary.
The dated input directories retain the original classification. Corrected per-source
labels, counts and summary tables are in `results/cifar_composition_replay/`.
The figure script reads the corrected selected-pair fractions and the native RGB training
images for all eight pairs. It outputs `paper_theory/figures/fig_cifar_composition.pdf` and
`paper_theory/figures/fig_cifar_curve.json`.

Working notes on how the paper was put together are in
[`docs/plan/paperA_working_notes.md`](../docs/plan/paperA_working_notes.md).
