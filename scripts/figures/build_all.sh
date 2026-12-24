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
# FIGCHECK=1: also check each figure for overlapping text, legends on data and text off the canvas
# (scripts/figures/figcheck.py); a hit stops the build.
check() { if [[ ${FIGCHECK:-0} == 1 ]]; then echo "== figcheck $*"; "$PY" -m scripts.figures.figcheck "$@"; else run "$@"; fi; }

if [[ $which == *A* ]]; then
  check scripts/figures/make_theory_hero_figure.py               # fig_unrolled_exact
  LAYOUT=iclr check scripts/figures/make_theory_hero_figure.py    # fig_unrolled_exact_iclr
  LAYOUT=icmlcol check scripts/figures/make_theory_hero_figure.py  # fig_unrolled_exact_col (title page)
  check scripts/figures/make_exact_flow_figures.py               # fig_flow_line fig_tie_potential fig_flow_plane fig_flow_cifar
  check scripts/figures/make_composition_figure.py               # fig_composition fig_composition_cifar
  check scripts/figures/make_signed_combinations_figure.py       # fig_signed_combinations
  LAYOUT=iclr check scripts/figures/make_signed_combinations_figure.py  # fig_signed_combinations_iclr
  LAYOUT=icml check scripts/figures/make_signed_combinations_figure.py  # fig_signed_combinations_icml
  check scripts/figures/make_phase_diagram_figure.py             # fig_phase_diagram
  LAYOUT=icml check scripts/figures/make_phase_diagram_figure.py  # fig_phase_diagram_icml
  check scripts/figures/make_learned_composition_figure.py       # fig_learned_composition
  check scripts/figures/make_theory_kernel_tracking_figure.py    # fig_kernel_tracking
  check scripts/figures/make_intervention_validation_figure.py   # fig_intervention_validation
  check scripts/figures/make_theory_cifar_composition_figure.py  # fig_cifar_composition
fi
if [[ $which == *B* ]]; then
  check scripts/figures/make_paperB_figures_v2.py   # fig_teaser fig_mechanism fig_landing fig_collapse fig_collapse_details
  check scripts/figures/make_swap_figure.py         # fig_swap
  check scripts/figures/make_collapse_choice_figure.py  # fig_posterior_choice
  check scripts/figures/make_paperB_figures.py      # fig_heun fig_image_training fig_image_class
  check scripts/figures/make_seen_unseen_figure.py   # fig_seen_unseen fig_seen_unseen_all
  check scripts/figures/make_handover_figure.py      # fig_handover
  check scripts/figures/make_test_idea_figure.py     # fig_test_idea
fi
# FIGCHECK=1: then check the finished PDFs themselves (scripts/figures/pdf_textcheck.py): word boxes
# against each other and against the drawn marks, for matplotlib and TikZ figures alike. 13% is the
# label inside its own bar of fig_unrolled_exact, 12 the stacked 1/2 of the phase-diagram title.
if [[ ${FIGCHECK:-0} == 1 ]]; then
  "$PY" -m scripts.figures.pdf_textcheck --allow '^(13%|12)$' paper_theory/figures/fig_*.pdf paper_mechanism/figures/fig_*.pdf
fi
