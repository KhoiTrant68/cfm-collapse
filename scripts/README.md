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

## The first experiments, EXP-1 to EXP-3

```bash
uv run python -m src.train --config configs/exp1_linear_gaussian.yaml \
    --set run_name=exp1_cond_seed0 seed=0 model.conditional=true
uv run python scripts/experiments/analyze_exp1.py --cond "results/exp1/exp1_cond_seed*" \
    --uncond "results/exp1/exp1_uncond_seed*" --out results/exp1/_analysis
```

- **EXP-1** (linear-Gaussian, CPU): `scripts/infra/run_exp1.sh` runs all seeds, `scripts/experiments/run_sweeps.py` the sweeps.
- **EXP-2** (Gaussian mixture) and **EXP-3** (MNIST and CIFAR-10 inpainting): `src/train_exp2.py` and `src/train_exp3.py`, with configurations in `configs/`.
- **Long runs:** `--max-hours H` and `--resume CKPT`; `scripts/infra/kaggle_run.py` chains sessions.
- Findings per experiment: [`results/RESULTS.md`](../results/RESULTS.md).

## Paper figures and their scripts

Each figure the papers include is written by exactly one script (`bash scripts/figures/build_all.sh`
redraws all of them; CPU only, a few minutes). With `FIGCHECK=1` it also runs `figcheck.py` on each
script: text that overlaps other text, a legend or label on plotted data, or text off the canvas
fails the build; then `pdf_textcheck.py` checks the finished PDFs (word boxes from
`pdftotext -bbox-layout` against each other and against a text-free Ghostscript rendering), which
also covers the TikZ figures; run it with `--figures-only` on a built paper
(`submit/pdf/*.pdf`) to check every figure as printed, in the host class's fonts. Figures are drawn at a fixed width (5.5 in, the phase diagram 2.625 in, the title-page column figure 3.25 in,
the flow figures and the ICML layout of the composition figure 6.75 in, the tie potentials 4.05 in) without a
tight bounding box, so they print at the size they are drawn.

| Paper | Figure (`<paper>/figures/`) | Script (`scripts/figures/`) |
|---|---|---|
| A | `fig_unrolled_exact_col.pdf` (one column, title page) | `make_theory_hero_figure.py` |
| A | `fig_phase_diagram_icml.pdf` (beside `fig_tie_potential.pdf`) | `make_phase_diagram_figure.py` |
| A | `fig_flow_line.pdf`, `fig_tie_potential.pdf`, `fig_flow_plane.pdf`, `fig_flow_cifar.pdf` | `make_exact_flow_figures.py` (paths from `theory/exact_flow_paths.py`) |
| A | `fig_composition.pdf` | `make_composition_figure.py` |
| A | `fig_composition_cifar.pdf` (ICML layout, with the CIFAR-10 panel) | `make_composition_figure.py` |
| A | `fig_network_samples.pdf` | `make_network_samples_figure.py` |
| A | `fig_signed_combinations.pdf` | `make_signed_combinations_figure.py` |
| A | `fig_learned_composition.pdf` | `make_learned_composition_figure.py` |
| A | `fig_kernel_tracking.pdf` | `make_theory_kernel_tracking_figure.py` |
| A | `fig_intervention_validation.pdf` | `make_intervention_validation_figure.py` |
| A | `fig_cifar_composition.pdf` | `make_theory_cifar_composition_figure.py` (`make_cifar_composition_figure.py` first rebuilds its data from the full instance) |
| B | `fig_teaser.pdf`, `fig_mechanism.pdf`, `fig_landing.pdf`, `fig_collapse.pdf`, `fig_collapse_details.pdf` | `make_paperB_figures_v2.py` |
| B | `fig_test_idea.pdf` | `make_test_idea_figure.py` |
| B | `fig_seen_unseen.pdf`, `fig_seen_unseen_all.pdf` | `make_seen_unseen_figure.py` |
| B | `fig_handover.pdf` | `make_handover_figure.py` |
| B | `fig_swap.pdf` | `make_swap_figure.py` |
| B | `fig_posterior_choice.pdf` | `make_collapse_choice_figure.py` |
| B | `fig_heun.pdf`, `fig_image_training.pdf`, `fig_image_class.pdf` | `make_paperB_figures.py` |

`fig_test_idea.pdf` needs the samples of four runs in `results/paperB_20261203/` (`endpoints.npz`, 39 MB each), which are
not in git; `mechanism/n3_swap.py --save-endpoints` writes them. `build_all.sh` draws this figure last.

The TikZ schematics live as `.tex` files in `<paper>/figures/tikz/`; paper A keeps `hero_interventions.tex` and
`tie_mechanism.tex` there, but prints `fig_flow_line.pdf` and `fig_tie_potential.pdf` instead since 2026-12-24. The other scripts in
`figures/` draw the pictures and data of the main README and of the project page (`make_readme_figures.py`), its older
animations (`make_project_animations.py`, `make_collapse_animation.py`) and pictures of single runs (`visualize_gmm_2d.py`).
