# Paper B: cut to a 9-page ICLR main text (2026-12-01)

Source: the panel of 2026-12-01 (`docs/review/paperB_panel_2026-12-01_mlconf/editorial_decision.md`). Must-fix items
used here:
- R6: a 9-page main text led by the result. Section 5.1, Theorem 4.2, Algorithm 2 and the Heun certificate move to
  the appendix, and so does most of Section 5.4.
- R3: sharpen the delta over collapse-time and hybrid-sampler work.
- R4: Theorem 4.1 is no longer "the main result"; the swap measurement leads.
- R7: give the half-landing level as a range across the copy criteria (Table 13), not as σ ≈ 0.5.
- R8: the "≥ 97%" figure states its subgroup (23 of 500 public-model samples).
- R10: "on every model" becomes "on the three models swapped".
- R12: the deployer sentence in §7 is restricted to swapping in the exact field.
- R13 (DA C1): until the disjoint-reference control (E1) has run, the main text names the rival geometric explanation
  in Limitations, says the control is planned, and does not claim the choice is the network's own beyond what the
  current data show.

Not done here, because they need runs: R1, R2, R5 (data), R9 (release) and R11 (the null control).

## Mechanism (as in paper A)

Add to the preamble of `paper_mechanism/main.tex` the same `\ificlr` / `\moveblock{name}{...}` /
`\placeblock{name}` machinery that paper A has. In ICLR mode an appendix section "Material moved from the main text"
places every moved block. **The TMLR output (`B_neurips`) must not change.**

## What stays in the ICLR main text (target: Conclusion ends on page 9)

| Part | ICLR main text | To the appendix |
|---|---|---|
| Abstract | ICLR version of at most about 170 words: the swap measurement first, numbers stated with their scope (R7, R8, R10), and the theorem as what the measurement requires | — |
| Introduction | the result figure (the swap figure, or Figure 1 if it already shows choice and landing); short motivation; at most 4 contributions, measurement first | the second introductory figure if it does not carry the result |
| Related work | about half a page: the exact field and trained networks; collapse and speciation times; hybrid samplers, with the delta (R3) | the full section, as "Extended related work" |
| Section 3 | the training law and the three facts in brief (statements kept); the overlap-with-companion paragraph | details not used later |
| Section 4 | Theorem 4.1 with its hypotheses, presented as the condition the measurement points to (R4); one figure at most | Theorem 4.2, "the size of the miss", the second figure, the long "what the statements say" |
| Section 5 | the setup in brief; §5.3 (swaps): the swap figure and Tables 1–2, with "the image is chosen early", the reverse and window swaps, and "Reading" with the R7/R8/R10 wording; one paragraph from §5.4 on "not a better detector" | §5.1 collapse in trained networks; §5.2 algorithms; most of §5.4 (relative-error figure, tables, the certificate) |
| Limitations | scope of theory and experiments, the training-recipe confound, the rival geometric explanation of the choice readout (R13) with its planned control | "Planned experiments" (as a list in the appendix) |
| Conclusion | short | — |

Proposition, theorem and lemma statements and all proofs are the author's and are not changed. The statements after
the Conclusion (broader impact, use of LLMs, reproducibility) stay; the LLM paragraph is never edited.
