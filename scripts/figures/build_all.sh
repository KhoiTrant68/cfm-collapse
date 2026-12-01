#!/usr/bin/env bash
# Redraw every matplotlib figure that paper_theory/ (A) and paper_mechanism/ (B) include.
# Each figure has exactly one owner script (table in scripts/README.md). CPU only; reads results/.
#
#   bash scripts/figures/build_all.sh          # both papers
#   bash scripts/figures/build_all.sh A        # paper A only (or B)
#   PYTHON=/path/to/python bash scripts/figures/build_all.sh
set -euo pipefail
cd "$(dirname "$0")/../.."
PY=${PYTHON:-python}
export PYTHONPATH=.
which=${1:-AB}
run() { echo "== $*"; "$PY" "$@"; }

if [[ $which == *A* ]]; then
  run scripts/figures/make_theory_hero_figure.py               # fig_unrolled_exact
  run scripts/figures/make_composition_figure.py               # fig_composition
  run scripts/figures/make_signed_combinations_figure.py       # fig_signed_combinations
  run scripts/figures/make_learned_composition_figure.py       # fig_learned_composition
  run scripts/figures/make_theory_kernel_tracking_figure.py    # fig_kernel_tracking
  run scripts/figures/make_intervention_validation_figure.py   # fig_intervention_validation
  run scripts/figures/make_theory_cifar_composition_figure.py  # fig_cifar_composition
fi
if [[ $which == *B* ]]; then
  run scripts/figures/make_paperB_figures_v2.py   # fig_teaser fig_mechanism fig_landing fig_collapse fig_collapse_details
  run scripts/figures/make_swap_figure.py         # fig_swap
  run scripts/figures/make_collapse_choice_figure.py  # fig_posterior_choice
  run scripts/figures/make_paperB_figures.py      # fig_heun fig_image_training fig_image_class
fi
