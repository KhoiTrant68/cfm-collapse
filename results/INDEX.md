# results/: folder index

Which paper each folder serves and which scripts write or read it (paths under `scripts/`).
Dated folders (`_YYYYMMDD`) are written once and not overwritten; a rerun goes to a new date.
`RESULTS.md` is the running log of the first experiments (EXP-1 to EXP-3).

## Paper A (`paper_theory/`)

| Folder | Content | Scripts |
|---|---|---|
| `theory_composition_20261019` | exact two-atom composition checks | `theory/composition_counterexample.py`; figures `make_composition_figure.py`, `make_signed_combinations_figure.py` |
| `composition_threshold_scaling_20261107` | midpoint basin just above the threshold | `theory/composition_threshold_scaling.py`, `figures/make_composition_figure.py` |
| `theory_spectral_20261020` | spectral sink/saddle criterion | `theory/spectral_criterion_check.py`, `theory/theory_basin_map.py` |
| `theory_basin_map_20261121` | endpoint basin maps on the triangle | `theory/theory_basin_map.py`, `figures/make_theory_hero_figure.py` |
| `exact_flow_paths_20261224` | paths of the exact flows drawn in the figures: two atoms, triangle, one CIFAR-10 pair | `theory/exact_flow_paths.py`, `figures/make_exact_flow_figures.py` |
| `cifar_midpoint_pairs_20261225` | pairs of the 2000 CIFAR-10 images whose midpoint has only those two as nearest images, with the class of each image | `theory/cifar_midpoint_pairs.py` |
| `cifar_class_conjunction_20261226` | where the exact conjunction of two CIFAR-10 classes ends: 1080 sources at each of four guidance strengths | `theory/cifar_class_conjunction.py` |
| `cifar_blend_filters_20261226` | how often the ratio test and the SSCD copy filter flag blends of CIFAR-10 images: selected, random and cross-class pairs, and the endpoints of the row above | `experiments/cifar_blend_filters.py` |
| `theory_signed_combinations_20261121`, `theory_signed_probability_20261121` | signed combinations at a tie | `theory/signed_combinations_{check,probability}.py`, `figures/make_signed_combinations_figure.py` |
| `learned_composition_20261021`, `learned_composition_2d_20261021` | learned guided label averaging, 1-D and triangle | `theory/learned_composition{,_2d,_exact}.py`, `figures/make_learned_composition_figure.py` |
| `composition_ablation_20261105`, `composition_ablation_2d_20261105`, `bottleneck_2d_20261107`, `composite_solver_checks_20261108.json` | ablations and solver checks of the learned runs | `infra/server_composition_ablation*.sh`, `infra/server_bottleneck_2d_cpu.sh`, `theory/summarize_composite_solver_checks.py` |
| `cifar_composition_exact_20261105`, `cifar_composition_random_20261108`, `cifar_composition_replay` | exact composition on CIFAR-10 pairs, and the corrected replay | `theory/cifar_composition_exact.py`, `theory/replay_cifar_composition.py`, `theory/audit_cifar_handoffs.py`, `figures/make_theory_cifar_composition_figure.py` |
| `novelty_interventions_20261016` | exact-intervention stress and tie diagnosis | `theory/novelty_interventions.py`, `theory/summarize_novelty_interventions.py`, `figures/make_intervention_validation_figure.py` |
| `stress_positive_control_20261121`, `stress_positive_control_20261125` | positive control of the stress test | `theory/stress_positive_control.py` |
| `kernel_tracking_20261121` | intervals of the label-noise comparisons | `theory/kernel_tracking_uncertainty.py` |

## Paper B (`paper_mechanism/`)

| Folder | Content | Scripts |
|---|---|---|
| `n3_edm_sub500_20261115`, `n3_edm_sub2000_20261117`, `n3_edm_sub500s1_20261117`, `n3_anchor_20261117`, `n3_robust_20261117`, `n3_t3_20261117` | field error of EDM denoisers (N3) | `mechanism/n3_edm_memorization.py`, `mechanism/n3_robustness.py`, `infra/server_n3_*.sh` |
| `n3_q_20261117`, `n3_rho_20261117`, `n3_rho2_20261118`, `n3_steps_20261117`, `n3_strips_20261118` | contraction, relative error, step counts, image strips | `mechanism/n3_directional_q.py`, `mechanism/n3_image_strips.py`, `figures/make_paperB_figures{,_v2}.py` |
| `n3_followup_20261111`, `n3_followup_sub500_20261111` | denoiser swaps | `mechanism/n3_swap.py`, `mechanism/paperB_swap.py`, `figures/make_swap_figure.py` |
| `paperB_20261121` | certificate, incremental, radial, transfer, uncertainty, window swaps, collapse level | `mechanism/paperB_*.py`, verifiers `checks/paperB_verify_*.py` |
| `paperB_20261130` | robustness re-analyses for the 2026-11-30 review | `mechanism/paperB_robustness_20261130.py` |
| `exp_b_transfer_20261022`, `exp_c_cifar_transfer_20261022` | loss-to-trajectory transfer (EXP-B, EXP-C) | `mechanism/exp_b_transfer_exp1.py`, `mechanism/exp_c_cifar_transfer.py` |
| `threshold_auc_r2_20261121` | off-atom thresholds of the detector comparison | `mechanism/threshold_auc_r2.py` |
| `s10_cifar_transfer_20261108` | retrained EXP-3 CIFAR-10 U-Nets (also cited by A) | `infra/server_s10_cifar.sh`, `theory/summarize_s10_cifar.py`, `mechanism/paperB_transfer.py` |

## First experiments (both papers' appendices)

| Folder | Content | Scripts |
|---|---|---|
| `exp1` | EXP-1, linear-Gaussian, all seeds and sweeps | `infra/run_exp1.sh`, `experiments/run_sweeps.py`, `experiments/analyze_exp1*.py` |
| `exp2` | EXP-2, Gaussian mixture | `experiments/analyze_exp2.py`, `figures/visualize_gmm_2d.py` |
| `exp3` | EXP-3, MNIST and CIFAR-10 inpainting (DDPM U-Net) | `infra/run_exp3_*.sh`, `infra/server_cifar_queue.sh`, `experiments/analyze_exp3*.py`, `theory/reeval_exp3_cifar_ddpm.py` |
| `theory` | numerical checks of the theory (T1--T3, Theorem B, NTK; JSON and CSV) | `theory/theory_*.py`, `theory/ntk_label_spectrum.py`, `theory/t3_coverage_uncertainty.py` |
| `_heff_law.json` | effective-bandwidth law fit | `experiments/heff_law.py` |

`checks/verify_paper_numbers.py` checks the numbers both papers print against these folders.
