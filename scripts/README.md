# scripts/

Every script reads or writes under `results/` and is run from the repository root. Folders are by role:

| Folder | What is in it |
|---|---|
| `figures/` | `figstyle.py` (the shared style) and the scripts that draw figures. `build_all.sh` redraws every figure the two papers include. |
| `theory/` | Experiments and analyses behind paper A (`paper_theory/`): exact-field composition, signed combinations, learned composition, kernel tracking, the CIFAR-10 pairs. |
| `mechanism/` | Experiments and analyses behind paper B (`paper_mechanism/`): EDM field error (`n3_*`), denoiser swaps, landing certificate, robustness re-analyses (`paperB_*`). |
| `experiments/` | The first experiments, EXP-1 to EXP-3 (linear-Gaussian, GMM, image inpainting), and the effective-bandwidth and calibration studies. |
| `checks/` | Gates and tests: notation lint, PDF number snapshot, `verify_paper_numbers.py`, independent verifiers `paperB_verify_*`, unit tests `test_*`, numerical `verify_*` checks. |
| `infra/` | Launchers: server queues (`server_*.sh`, `run_*.sh`), Kaggle sessions, `build_papers.sh`, throughput benchmark. |

A script's name is unique across folders, so an old path `scripts/<name>` is found with
`find scripts -name <name>`.

## Running

```bash
PYTHONPATH=. python scripts/theory/learned_composition.py --help      # as a file
PYTHONPATH=. python -m scripts.mechanism.paperB_swap                     # or as a module
```

Scripts import each other as `scripts.<folder>.<name>` and the shared code as `src.<...>`. Figure
scripts import `figstyle` as a sibling, so run them as files.

## Paper figures and their scripts

Each figure the papers include is written by exactly one script (`bash scripts/figures/build_all.sh`
redraws all of them; CPU only, a few minutes).

| Paper | Figure (`<paper>/figures/`) | Script (`scripts/figures/`) |
|---|---|---|
| A | `fig_unrolled_exact.pdf` | `make_theory_hero_figure.py` |
| A | `fig_composition.pdf` | `make_composition_figure.py` |
| A | `fig_signed_combinations.pdf` | `make_signed_combinations_figure.py` |
| A | `fig_learned_composition.pdf` | `make_learned_composition_figure.py` |
| A | `fig_kernel_tracking.pdf` | `make_theory_kernel_tracking_figure.py` |
| A | `fig_intervention_validation.pdf` | `make_intervention_validation_figure.py` |
| A | `fig_cifar_composition.pdf` | `make_theory_cifar_composition_figure.py` (`make_cifar_composition_figure.py` first rebuilds its data from the full instance) |
| B | `fig_teaser.pdf`, `fig_mechanism.pdf`, `fig_landing.pdf`, `fig_collapse.pdf`, `fig_collapse_details.pdf` | `make_paperB_figures_v2.py` |
| B | `fig_swap.pdf` | `make_swap_figure.py` |
| B | `fig_posterior_choice.pdf` | `make_collapse_choice_figure.py` |
| B | `fig_heun.pdf`, `fig_image_training.pdf`, `fig_image_class.pdf` | `make_paperB_figures.py` (its other, superseded figures go to `figures_out/` when named) |

The TikZ schematics live as `.tex` files in `<paper>/figures/tikz/`. The other scripts in
`figures/` draw the README animations (`make_project_animations.py`, `make_collapse_animation.py`)
or older figures into `figures_out/` (ignored by git).
