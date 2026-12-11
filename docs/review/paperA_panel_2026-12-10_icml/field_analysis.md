# Field Analysis Report (2026-12-10)

Scope: Phase 0 only. The fifth seat, the Devil's Advocate, is fixed and is not configured here.

## Manuscript under review
- **Build**: `submit/pdf/A_icml_conf.pdf`, built from `paper_theory/main_conf.tex`. This is the shortened conference version after the three appendix-cut passes of 2026-12-09. The ICML template is used, with anonymous authors.
- **Title**: Which Interventions Keep the Exact Conditional Flow on Its Training Set?
- **Length**: 81 pages.
  - Main text: pp. 1–8, about 7,150 tokens.
  - pp. 9–13: AI Use Statement, Impact Statement and references, about 3,050 tokens.
  - Appendix: pp. 14–81, about 53,600 tokens.
  - 9 figures, 19 tables, 79 references.
  - Token counts are whitespace-delimited and inflated by notation.
- **Supplementary**: `extended_version.pdf` carries the full proofs that the conference appendix gives as sketches. It is the full ICML build of `main.tex`.

## Field Analysis

| Dimension | Result |
|---|---|
| Primary discipline | Machine learning theory: dynamics of the exact conditional flow-matching field under guidance, label noise and composition, and memorisation of the training set |
| Secondary disciplines | Applied mathematics (nonautonomous ODE dynamics, invariant manifolds, validated numerics); probability (posteriors over atoms, kernel regression); ML privacy (training-data replication) |
| Research paradigm | Theoretical/conceptual analysis, so the edge case for theoretical papers applies. A computational component (exact-flow computations, interval-certified bounds, learned-model and CIFAR-10 experiments) checks the theory. |
| Methodology type | Statistical modelling / ML in theoretical form (ODE arguments on the minimiser), plus supporting computational experiments |
| Target | Author-confirmed: ICML 2027, main track, full research paper, 8-page main text. criteria_binding_unavailable: there is no formal criteria binding, so the cards use only the venue's general standards. |
| Maturity | Pre-submission. Structure is complete and the main text ends on p. 8. This is the first panel on the shortened conference package. |

## Cards
The four cards are those the author accepted on 2026-12-08 (`docs/review/paperA_panel_2026-12-08_icml/`). Keeping them makes this panel comparable with that one. Two additions cover the shortened package, both written without manuscript-specific content because Phase 1 is paper-blind:
- card #1, focus 4 (the package as a whole: sketches plus a supplementary extended version);
- card #2, focus 3 (whether proof sketches are faithful summaries).

The files are card_eic.md, card_methodology.md, card_domain.md and card_perspective.md.

## Review strategy
- The 2026-12-08 panel's decision and the response letter are **not** given to the seats. This is a fresh full review of the submission package, not a re-review.
- Tension to watch: card #1 (focus 4) and card #2 (focus 3) both look at the sketches, from the venue side and the proof side respectively.
