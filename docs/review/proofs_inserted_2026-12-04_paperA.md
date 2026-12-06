# Paper A: drafted proofs inserted, 2026-12-04

Source: `docs/proofs/paperA_open_items_2026-12-03.md` (latest revision, after both audit rounds) and the
author decisions of 2026-12-04. File edited: `paper_theory/main.tex` (Edit tool only). Pre-edit copy:
`/tmp/claude-1006/-mnt-data-khoitm8-cfm-collapse/1f377fba-8038-41ad-9a32-b486a9b205b6/scratchpad/main_before_20261204.tex`
(scratch; may be cleaned). Nothing committed.

Numbers below are those of the ICLR build (A_iclr); ICML and TMLR use the same labels.

## 1. What was inserted

| item | where | new results (label) |
|---|---|---|
| R5 | new App. B.3 "The conjunction under hard conditioning" (`apx:pf-hardconj`), after Prop. `prop:uncond` | Eqs. `eq:hard-conjunction`, `eq:hard-conjunction-id`; **Thm B.5** `thm:hardconj` (identifying labels, (a)-(e), prox_{wg}((1+w)z), rate, H1(c) quantifiers as audited); remark on the N = 2 tie slope; **Rem B.6** `rem:hard-noncandidate` (atoms 0, 1.5, 2: limit not in C'); **Thm B.7** `thm:hardconj-class` stated as a LOCAL result (source law charging every nonempty open set; "does not classify the endpoint law"), Delta_S defined only for \|S\| >= 2; paragraph after the proof: no global convergence/classification, examples E1, E2, "every source ends at 2 or 7" labelled numerical; numerical check `paperA_hard_conjunction_check.py` |
| S7 / TODO 3 | App. C, after the proof of Thm 5.3(c) | **Rem C.6** `rem:two-atom-reduction` with proof, Eq. `eq:two-atom-reduction` |
| S5 | App. F.2: pointer sentence at the former TODO in "Spectral criterion"; new paragraph "A certified sink test" (`apx:certsink`) before "Orientation of the simplex configurations" | **Lemma F.1** `lem:sym-equilibrium` (M(0)=0 by symmetry; enclosure = cross-check only), **Lemma F.2** `lem:gamma-lip`, **Prop F.3** `prop:certsink` (G(xi*)=0 as hypothesis), **Prop F.4** `prop:certbasin`; three certification layers stated separately; certified numbers from `certificates_v2.json` (rounded down); per-source layer flagged floating point |
| S6 | App. F.2: the "Both rules are heuristics ..." sentences at the former TODO replaced by the a-posteriori justification; new paragraph "A bound after the two-atom handoff" (`apx:pf-handoff`) after the CIFAR-10 protocol | **Lemma F.5** `lem:logit-dynamics` (Lemma 0), **F.6** `lem:handoff-profile`, **F.7** `lem:handoff-prior` (Gaussian label-noise prior structure), **F.8** `lem:handoff-odds`, **Prop F.9** `prop:handoff` (envelope from (eps0, theta+eps0), Phi locally Lipschitz nondecreasing, kappa-hat Borel, bounded on bounded sets, monotone; existence of an a.c. envelope solution ASSUMED), **Cor F.10** `cor:handoff`, **Prop F.11** `prop:retention` (prior assumptions stated); per-source result with eps0 = 1e-12 worded "every stored handoff passes the post-handoff test", with the floating-point caveat |

Roadmap table (`tab:roadmap`) gained rows for all new results; "Organization of the appendix" mentions the
two new F.2 paragraphs.

## 2. Main-text changes (R5 and consistency)

* ICLR/ICML §5.1: "...there composition is not what moves the support, and our results, which assume positive
  priors, say nothing about that regime" -> "...already blends without composition; with identifying labels
  the hard conjunction sends every source to one point, at a two-atom tie the midpoint, for every w >= 0
  (Theorem B.5)". TMLR §5.1: same content plus the local statement for shared labels (Thm B.7).
* §1 (both layouts): "...is not covered (by our results)" -> "...is covered only by local results".
* Limitations: ICLR "hard conditioning ... beyond the conjunction (Appendix B.3) ... not covered"; TMLR bullet
  rewritten (identifying labels: Thm B.5; shared labels: open sets only, Thm B.7). ICLR conclusion: "Hard
  conditioning ... is analysed only for the conjunction." TMLR Table 1: the "not covered" row split into the two
  new rows.
* S5/S6 consistency: ICLR §7 "reduced heuristically" -> "reduced ..., checked a posteriori"; TMLR §7, the
  CIFAR sentence of numA, the TMLR numerics limitation and the tab:spectral-main paragraph now mention the
  certified lower bounds / the floating-point post-handoff bound. Table 14 (`tab:spectral`) caption: proxy
  "not itself a certified trapping test; certified lower bounds ... in Appendix F.2", plus the two simplex bounds.
* Title (R6) in `\title`, `\icmltitle`, `\icmltitlerunning` (ICML PDF metadata follows `\icmltitle`; supp
  README picks it up). TODO comment removed.
* cfm_x_a (TODOs 4, 9): App. F.2 d = 8/32 paragraph now states the extra inputs asinh(t(x -+ u)/eps^2) are
  centred at the atoms, cfm_x_s is the tie-centred network and finished in no run, so the runs do not contradict
  (or test) the d <= 2 result; cites `paperA_e7_learned_composition_nd.py`; both TODOs removed. Also points to
  Rem C.6 for the exact flow.
* TODO 5: "Where the off-support samples lie" now says the original script was not kept and that
  `paperA_e7_offsupport_sscd.py` reproduces the stored nearest-neighbour distances to within 5e-4 for all six
  networks (E7 REPORT). TODO removed.
* Remaining TODO: only the w = w_c one (App. F.2, R1-Q2), untouched.

## 3. The d-reduction (TODO 3): derivation and the extra hypothesis

Derived from the paper's own equations (cf. Example A.1, Step 1, and the positive control of App. F.2):
for two atoms a1, a2 in R^d, z midpoint, r = |a1 - a2|/2, e unit axis, u = x - tz, q = <u, e>:
posterior log-odds of a prior with half log-odds B_n are 2(B_n + r beta q), so m-bar = z + r F(r beta q) e and
du/dtau = r F(r beta q) e - u. Hence P_perp u = eps P_perp x0 exactly (linear, profile-free, decays like e^{-tau})
and q~ = q/r solves dq~/dtau = F(r^2 beta q~) - q~.

**Extra hypothesis found.** This is literally the d = k = 1 equation of Thm 5.3 only when r = 1 (atoms at
distance 2) and the query sits at the label midpoint (then B = <u0, y1 - y2>/2h^2). For r != 1 beta is replaced by
r^2 beta (equivalently the 1-D problem with source N(0, r^-2)), which Thm 5.3 as stated does not cover; I checked
that its proof carries over (barriers kappa eps^2/(r^2 t) in Step 4 and c_pm eps^2/(r^2 t) in (c) Step 2,
b0 = (kappa r^6 beta^3)^{-1/2} in Step 8; other steps unchanged), so (a)-(c) hold with the same w_c and an
r-dependent basin. Remark C.6 states exactly this. Earlier draft wording "reduces exactly to d=k=1" for any pair
would have been wrong for r != 1.

Numerical check (new): `scripts/theory/two_atom_reduction_check.py` -> 
`results/paperA_proofs_20261203/two_atom_reduction_check.json`. d = 8, k = 3, two random pairs (r = 1.99 and
r = 1), w/w_c in {0.5, 1.1, 2, 5}: field identity at 400 random (x, t), t <= 1 - 1e-4, to relative 1.6e-7 (logit
rounding); 12 LSODA trajectories (rtol 1e-11) per strength: |P_perp u - eps P_perp x0| <= 2.2e-10 and
|q/r - q~_1D| <= 3.2e-10 up to tau = 6; prior log-odds = +-2B to 1e-15. (A first version of the script had a
coding slip in the identity check, r^2 beta q instead of r beta q; corrected before the reported run.)

## 4. Deviations from / additions to the draft (all minor, flagged)

* Prop F.4 (S5.3) gets the explicit hypothesis L = R^d (true for all Table 14 configurations; the draft's proof
  writes xi = beta x, which presumes it).
* Prop F.9 last sentence: injected drift bound written with (theta + eps0)/kappa0, as the proof gives (draft:
  theta/kappa0).
* Notation renamed to avoid clashes: draft g(sigma) -> chi(sigma); unnormalised weights w_a -> e^{E_a};
  prox objective Phi -> phi_w; box half-lengths -> upsilon; A = max|a_j| -> R (paper's symbol).
* Numerical sentence for H1: "squared error at most 0.2501 x the bound" (JSON max 0.2500006; draft said "never
  exceeds 0.25").
* The theta x 1e3 / x 1e6 robustness runs were not quoted (they used eps0 = 0, not the statement's envelope).

## 5. Other files touched

* Docstring line 1 only, to pass the supplement leak scan (removed the words "paper A"): 
  `scripts/theory/paperA_certified_sink.py`, `paperA_simplex_sampling.py`, `paperA_handoff_bound.py`,
  `paperA_hard_conjunction_check.py`, `scripts/experiments/paperA_e7_learned_composition_nd.py`.
* `submit/build.py`: RES_OMIT entry for `results/paperA_proofs_20261203/cifar2000_seed0.npz` (36 MB,
  regenerated by `paperA_cifar_instance.py`); without it supp_A would be ~97 MB > 95 MB cap.
* `docs/review/paperA_panel_2026-12-03_iclr/revision_response.md`: title, update note, R5, R6, S3 (cfm_x_a),
  S5, S6, S7, S20, R1-W1/W2/Q3, R1 minor 1, R2-Q1, R3-Q2, DA M2, closing (copy of the previous version in the
  scratchpad).

## 6. Acceptance checks (final build)

* `submit/build.py A_icml A_iclr A_tmlr A_arxiv supp_A`: all ok (81/85/89/89 pages); 0 undefined references, no
  `??` in any PDF.
* A_icml: Conclusion ends on p.8, References start p.9. A_iclr: Conclusion on p.9 (ends on its last line).
* `check_notation.py A`: clean (the 2 pre-existing (1-t) warnings). `verify_paper_numbers.py`: 882 passed,
  8 failed (unchanged).
* supp_A: 88.4 MB (cap 95), leak scan passed; includes the new script and all cited proof scripts.
* Theorem/lemma/proposition/corollary/remark/example/fact/proof/restatable environments diffed against the
  pre-edit copy: all 56 old blocks present verbatim; 29 blocks added, none changed. AI use statement unchanged
  (diffed). No existing table numbers changed (only captions and new TMLR Table 1 rows).
* Pages read: ICML 1, 4, 8, 28-30, 51-52, 69-72, 74-78; ICLR 9; TMLR 3, 10, 21.
* Overfull boxes: the two new displays that overflowed in ICLR were broken with \iclrstart/\iclrqbr; the
  remaining ones (ICML 1, ICLR 9) are pre-existing.

## 7. For the author

* The abstract still says "Hard conditioning, the training regime of classifier-free guidance, is not
  covered" (both layouts). Left unchanged for the ICML/ICLR page budget; with Thm B.5 it could read "... is
  covered only for the conjunction".
* Table 1 caption "Shared class or text labels are not covered" now sits next to the TMLR row citing Thm B.7
  (local). ICLR/ICML limitations "Outside one dimension the numerics are uncertified proxies" predates the
  certified lower bounds.
* The proof text of the new results is transcribed from the audited draft; I rechecked each step (Section 3
  and the S5/S6/R5 algebra) but the proofs remain the author's to sign off, as the AI use statement says.
