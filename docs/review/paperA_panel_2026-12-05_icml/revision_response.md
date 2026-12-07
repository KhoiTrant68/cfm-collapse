# Paper A — response to the ICML panel of 2026-12-05

Source: `editorial_decision.md` (Major Revision, rule F2). Changes to `paper_theory/main.tex` are
Edit-tool edits only (no sed/python rewrites). Items S8, S20 and S21 (2026-12-06) also needed reruns
(CPU, and GPU 6 for SSCD); their scripts and outputs are listed in those rows. No theorem statement
was changed. One proof was rewritten by the author: App. C.7 Steps 4–5 (S5), with the same
statement and argument and the constants made explicit. The main-text statements added under R3
restate the appendix theorems, and the proof sketches were shortened, not altered. Nothing
committed. Table numbers below refer to the build of 2026-12-05; the current build (2026-12-07,
86 pp) renumbers some tables.

Status codes: **done**, **partly**, **not done** (with reason).

## Required revisions

| Item | Status | What changed (ICML layout = `\ificlr` branch; TMLR/arXiv branch updated in parallel) |
|---|---|---|
| R1 positive-prior regime, shared-label CFG, Thm B.7 | done | Intro, new paragraph: why the positive-prior exact field is studied (target of per-record noised conditioning; every endpoint determined, so interventions compare exactly), with no worst-case ordering; states that the results do **not** say shared-label CFG only reweights; summarises Thm B.7 (two-class hard conjunction gives a tie positive probability for every w ≥ 0; global endpoint unknown); presents the threshold as the soft-label counterpart (w_c → 0 as h → 0). The abstract and Conclusion say the same. |
| R2 what transfers to trained samplers | done | The ICML "What this means in practice" paragraph is replaced by **"What transfers to trained samplers"**, one passage covering: what transfers (reweighting leaves the target on the training set, so any copy reduction comes from the fit); what does not (Prop D.1 atomless law; the ε² boundary layer needs an ε⁻² Lipschitz constant; Table 2); trained label-noise networks produce blend-like outputs the exact field excludes; fixed-step samplers are no mitigation. §6, §7 and §9 now match it. TMLR: the same content is the first bullet of the practice block. |
| R3 self-contained pages 1–8 | done | §5: new framed **Notation and template** box (τ, β, 𝒜, 𝒞 ⊆ 𝒞′, Θ, (S1), (S2)), with the hypotheses of Lemmas C.2/C.3 named; compact italic statements of Thm 5.1 and Thm 5.2(a)–(c); one-sentence statement of Cor C.13 after Prop 5.5; §5.3 and §5.4 proof ideas cut to 4–5 lines. §7: new in-text **Table 3** (three rows from Table 8: triangle sink, rectangle saddle with tr Γ < 0, rectangle sink), and the paragraph now lists the checks that could fail. Main body still ends on p8 (Conclusion and both tables on p8). |
| R4 class of "only intervention" | done | The class is defined once ("combinations of exact fields of the unmodified data, with no added noise") and used in the Abstract, Intro, Contribution 1, the overview figure caption and §9. Table 1: endpoint noise moved below a rule as **"Outside the class"**, and the caption says so. |
| R5 "worst-case reference" | done | Replaced by "idealised, memorising-limit reference" in §1 (both layouts) and App A.1, each with "no result here orders the leakage of a trained sampler below that of the exact field"; A.1 adds that trained networks produce blend-like outputs the exact field excludes. |
| R6 headline = sign rule | done | Abstract, Contribution 1 (now "A sign rule for leaving the training set"), overview figure caption, §9 and the Impact Statement state: among such combinations, leaving the training set needs three or more fields, one subtracted, and at a two-atom tie the subtracted field is intermediate; the conjunction **and some negative-prompt recipes** qualify. The 0.316 recipe is named after Prop 5.5. |
| R7 App A.1 "conflict at a tie" | done | A.1 bullet renamed "A sign rule marks the boundary"; the conflict reading is restricted to the conjunction, and the same-direction negative-prompt recipe is given as a second blending combination. Matches §5.5 and Prop 5.5. |

## Suggested revisions

| Item | Status | Note |
|---|---|---|
| S1 abstract for general reader | partly | Rewritten around the question, the sign rule and the two-atom threshold; appendix theorem numbers (B.5/B.7) removed. Still a theory-dense abstract. |
| S2 schedule classes in prior work | done | Contribution 3 names Liu–Zuazua's square-integrable-in-log-time class; new = jumps and slow approach. |
| S3 exact threshold only two-atom/symmetric | done | Contribution 2 and §5.4: elsewhere the matrix w_c is sufficient, not exact. The fold-case proof is the author's decision (not attempted). |
| S4 RK4 a sanity check | done | §7: "sanity check that cannot fail", introduced by "Apart from these" so it is not one of the checks that could fail (2026-12-07). |
| S5 Lyapunov–Perron constants | done | Author's revision of App. C.7 Steps 4–5: constants named ($K_0$, $C_N$, $C_\chi$, $C_{\mathrm{cut}}$), $\delta\le 1/(16C_NC_{\mathrm{cut}}K_0)$ fixed once before $\varrho,T$, contraction factor $q\le1/16$, fixed point $\le3\varrho/8$, graph Lipschitz constant $C_N/(1-q)$; Step 5 derives $\sup\|D_\eta f\|\le\delta/3$ from Step 2 via $C_K(\beta^{-1}+\beta^2e^{-c\beta})$. Theorem 5.4 unchanged. |
| S6 near-threshold law formal | done | Fig 2(b) caption (both layouts) and §7 say "formal". |
| S7 which checks could fail; CIFAR uncertified; certification of Γ(0) ≺ 0 | done | §7 Exact fields. |
| S8 reproducibility gaps (Table 14 orientation, d = 8/32 script, partial check, path map) | done (2026-12-06) | (a) Orientation fixed by construction: `simplex_fixed` (Helmert basis, triangle vertices at 30° + 120°k) in `spectral_criterion_check.py`; Table 14, the face masses, the per-source certified checks and the 65,536-source simplex sampling rerun on it (`results/theory_spectral_20261206/`). Changes: triangle 0.0010/0.1396/0.6865 → 0.0015/0.1406/0.6777, simplex 5w_c 0.0186 → 0.0205, edge midpoints 0.41 → 0.42, simplex blends 0.953/0.981/0.001 → 0.954/0.979/0.002; certified bounds unchanged; every reading unchanged; the old values and the orientation spread are kept in App. F.2, and the stale F.2 clause about SVD-rotated atoms is removed (2026-12-07). (b) `paperA_e7_learned_composition_nd.py` declared the script for the d = 8/32 grid; the table is computed by `paperA_e7_summarize_nd.py`, which reproduces every entry. (c) Critical-tie check finished by backward integration (`critical_tie_embedded_backward.py`); see the App. C.9 paragraph. (d) `submit/build.py` now ships every `results/` folder the paper names at the same relative path and fails the build if one is missing; the Artifacts paragraph says so and names the new folders. |
| S9 qualify "spectral test decides" | done | Abstract: "decide whether a hyperbolic profile attracts an open set of sources". |
| S10 Prop D.1(a) standard | done | Contribution 4 and App D call (a) a standard property of Lipschitz flows; (b) is the new part. App D cites Hartman (2002, Ch. V), already in refs.bib (2026-12-07). |
| S11 "analogous to" Pham et al. | done | Contribution 4, §3 Terms and the notation table (Table 4 in the current build) give both differences: of the exact field, and only under a signed combination of fields (§3 completed 2026-12-07). |
| S12 Hopfield mixture states | done | Related work ("Memorisation by the empirical optimum"; App. A.2 in the ICML/ICLR layouts, so no page cost): Amit, Gutfreund & Sompolinsky (1985) odd/even mixture states, Krotov & Hopfield (2016), Ambrogioni (2024); the analogy is stated as spectral, not mechanism-level. Three bib entries added. |
| S13 Benton et al. sufficient | done | §6, both layouts. |
| S14 product target is a positive prior | done | §2 adds that the blend arises because the conjunction does not sample its product target. |
| S15 SSCD 0.170 in the main text | done | §7 Learned fields: 0.168/0.276 off-support, 0.170 nearer a pair average in SSCD space. |
| S16 fixed-step not a mitigation | done | §1, App A.1 and Impact Statement cite both outcomes (logit coding lands on the blend, a rounding effect; blow-up coding leaves it). The ICML §1 paragraph now says the landing is by rounding (2026-12-07). |
| S17 deployed settings / B for CIFAR | partly | Per-record noised conditioning vs shared-label CFG named in §1; B for the CIFAR-10 kernel-tracking bandwidths not computed. |
| S18 ratio criteria cannot flag midpoints | done | §1 and App A.1 (97% of pair averages flagged as an endpoint copy by SSCD). |
| S19 ρ√(d/M) | done | App A.1, with the clustering step under label noise. |
| S20 SSCD threshold sweep | done (2026-12-06) | `paperA_sscd_threshold.py` (GPU 6): the 0.5 threshold is the 95% quantile of the held-out null (10,000 CIFAR-10 test images against each training draw: 5.3–5.6% exceed 0.5). At the 99% quantile (0.608) the off-support copy share is 0.560 / 0.571 (h = 4 / 6) against ≥ 0.998 on-support, the blend share 0.082 / 0.077. Sweep 0.30–0.95 reported. New App. F.1 paragraph "The copy threshold"; main text unchanged. |
| S21 regenerate Table 9 | done (2026-12-06) | `paperA_table9_offsupport_targets.py` recomputes every per-sample quantity from the stored samples and training draws; all 30 table fractions equal the original pass, per-sample distances within 6e-4, the stored pair is the nearest-segment pair (one tie in 4608). The original hull solver had stopped early for 63 samples; no entry changes. Table 9 is now this script's output (`results/paperA_table9_20261206/`). |
| S22 CIFAR blends per-pair B = 1 | done | Fig 1(d) caption and §7: mutual nearest neighbours, per-pair bandwidth with B = 1; illustrates the theorem in d = 3072, not a realistic label-noise setting. |

Seat minor items: Fig 1 caption now "w = 2w_c = 2.32" (done); Fig 2(b) caption names the plotted
quantity (done); autoguidance as practised marked not covered in Table 1 (done); β, Θ, 𝒞′ defined
before §5.1 (done, R3 box). Not changed: the Liu & Zuazua v1-title note in `refs.bib` (author to
confirm against arXiv v1) and the placement of the AI-use statement (ICML 2027 call not checked).
R3 minor (SSCD numbers concern label-noise sampling, not composition): done in §7.

## After the re-review of 2026-12-07 (Minor Revision, rule B5)

The re-review (`docs/review/paperA_rereview_2026-12-07_icml/`) found four regressions; all fixed:

- NEW-1: §9 says "the two-atom conjunction" again.
- NEW-2: Contribution 2 states the hypotheses of Cor. C.13 (the two examples are the nearest
  neighbours of their midpoint; log-odds B, 0, −B in the ICML layout, "set by the conditions'
  log-odds" in the TMLR layout).
- NEW-3: App. A.1 points to the §1 paragraph "What transfers to trained samplers".
- NEW-4: the SSCD blend share is defined with its threshold everywhere (nearer the pair average
  than either endpoint, with cosine to it above 0.5), in §7, App. F.1 (both the definition and the
  0.608 calibration sentence) and the TMLR practice bullet. Numbers unchanged; §7 now points to
  App. F.1 instead of the table.

Open, author's call: S1 abstract glosses; Fig. 2(b) panel title "starts linearly"; S17 B value;
Liu & Zuazua title; AI-use placement.

Builds (2026-12-07): A_icml 86 pp, Conclusion ends on the last line of p8, AI Use from p9;
A_iclr 91, A_tmlr 95, A_arxiv 95; supp_A 88.8 MB; no `??`; `verify_paper_numbers.py` 976 passed;
notation lint clean.

## Builds and gates (2026-12-05)

- A_icml 84 pp: main body ends on p8 (Tables 2 and 3 on p8); AI Use and Impact Statements and the references from p9. No `??`.
- A_tmlr 93 pp, A_arxiv 93 pp: no `??`.
- A_iclr 89 pp: **Limitations and Conclusion now on p10** (over the 9-page limit by about a third of a page). Not fixed, because the ICLR 2027 deadline has passed and A targets ICML.
- supp_A: 1533 files, 88.4 MB.
- `verify_paper_numbers.py`: 950 passed, 0 failed. `check_notation.py`: clean (two pre-existing `(1-t)` warnings).
