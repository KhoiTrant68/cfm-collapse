# w = w_c inserted into paper A (2026-12-05)

Source: `docs/proofs/wc_case_2026-12-04.md` (latest revision: corrected Corollary C, R1–R5 check, §10 passages,
N2 "No decay rate is claimed"). Author approval given for the insertion. Pre-edit copies (scratchpad):
`main_before.tex`, `rr_before.md`.

## New appendix subsection (all layouts)

`\subsection{The conjunction at the critical guidance}` `\label{apx:pf-wc}`, placed right after the proof of
Prop. `prop:twoatom` (App. "Two-atom ties"), which directly follows the spectral-classification appendix. Placed
there, not inside the proof of `thm:spectral`, so the proof is left unchanged and the new results can use the
two-atom reduction (Step 1) and Step 5 of the proof of `prop:twoatom`. ICLR/ICML numbering: App. C.9.

| Note | Paper (ICLR = ICML numbering) | Label |
|---|---|---|
| Lemma 1 | Lemma C.8, Lipschitz bound for the off-pair remainder (operator norm) | `lem:wc-lip` |
| Lemma 2 | Lemma C.9, at w = w_c the conjunction profile is increasing | `lem:wc-mono` |
| Lemma 3 | Lemma C.10, pinning of the profile | `lem:wc-pin` |
| Theorem A | Thm C.11, monotone profiles of a two-atom tie have null basins | `thm:wc-null` |
| Theorem B | Thm C.12, the conjunction at the critical guidance, in any training set | `thm:wc` |
| Corollary C (corrected) | Cor C.13, (a) null for w ≤ w_c; (b) open set for w > w_c; (c) source charging every nonempty open set (e.g. N(0,I_d)): Pr > 0 iff w > w_c | `cor:wc-exact` |

R1–R5 cited by label: R1 = `lem:handoff-profile` (its proof uses only Σc_k = 1, stated in the Setting) plus the
decomposition in Step 2 of the proof of `thm:spectral`; R2 = Step 2 and R3 = Step 3 of the proof of `thm:spectral`;
R4 = Step 7 of the proof of `thm:composition`; R5 = `lem:signedconv`. The constant in Lemma C.10 uses the bound
|⟨ω,e⟩| ≤ r(α_max+1)Σ|c_k|μ_k of `lem:handoff-profile` (instead of the note's D_A): p = r²(α_max+1)C_0 β e^{-βδ_min/8},
C_0 = N e^Λ Σ|c_k|. Lemma C.8 keeps the operator norm. Case O = ∅ handled in the Setting (ω ≡ 0). Paper notation:
`\eps`, ζ_⋆, η = P_{L⊥}(x−z); Step 2's radius r is called r_0; the note's D, α, b, Λ(σ) are Δ, α, γ, I(τ).
Proposition F not included; one sentence: folds (F = F' = 0 ≠ F'') are not treated in general. One sentence on N2,
qualitative (width → 0 for w ≤ w_c, positive at 1.5 w_c, floating point, no rate), citing
`results/paperA_proofs_20261203/wc_case/critical_tie_embedded_check_partial.json`.

## Other edits to `paper_theory/main.tex`

- §5.4 (all layouts): "…such as w = w_c, and only Theorem 5.3 resolves that critical case." → "…along w they occur
  at the thresholds themselves; at w = w_c the conjunction at a two-atom tie has probability 0 in every dataset
  (Theorem C.12)." (shortened in the same sentence; no extra line).
- Table `tab:signrule`, conjunction row: "yes: positive probability exactly when w > w_c (7), in every dataset
  (Gaussian source; Thm 5.4(a), Prop 5.5(c), Cor C.13)"; the "two-atom training set only" caveat is gone.
- Rem `rem:generic`: w = w_c is settled by Thm C.12; "other nonhyperbolic profiles, and faces through z, remain open".
- App. F.2 CIFAR-10 paragraph: "The critical-case proof for a dataset consisting of only two atoms does not
  establish the outcome at equality…" → "…and Theorem C.12 gives the midpoint probability 0 also in the full CIFAR field."
- Proof roadmap table: new row for Thms C.11, C.12, Cor C.13; appendix-organisation paragraph mentions the new part.
- Removed the last `% TODO(author)` (w = w_c). Limitations kept (nonhyperbolic profiles and degenerate faces in
  general, Prop 5.5 necessary only); they do not single out w = w_c.
- Not touched: existing theorem/lemma/proposition statements and proofs, numbers, figures, AI use statement,
  `paper_mechanism/`.

## `docs/review/paperA_panel_2026-12-03_iclr/revision_response.md`

New "Update 2026-12-05" paragraph at the top; R1-W3 and R1-Q2 updated (settled; Cor C.13 / Thm C.12); S9 row
records the new §5.4 wording; closing statement updated (no TODO(author) left; open: bridge to trained samplers,
d = 8/32 grid, other nonhyperbolic profiles).

## Checks (final build)

- `submit/build.py A_icml A_iclr A_tmlr A_arxiv supp_A`: all ok (84/88/92/92 pages; supp_A 88.4 MB, leak scan passed;
  the wc_case result files are in the supplement).
- No `??` in any PDF; no undefined references in the final logs; no overfull box in the new subsection (ICLR's 9
  and ICML's 1 overfull boxes are elsewhere).
- A_icml: §9 Conclusion on page 8, references from page 9. A_iclr: Conclusion on page 9, Ethics statement on page 10.
- `check_notation.py A`: clean. `verify_paper_numbers.py`: 882 passed, 8 failed (unchanged).
- Environment diff (theorem/lemma/proposition/corollary/proof/restatable) against the pre-edit copy: 0 removed or
  changed, 12 added (6 statements + 6 proofs).
- `grep TODO(author) paper_theory/main.tex`: none.
- Pages read: ICML 6, 8, 21, 61–63; ICLR 7, 9, 65–66.
