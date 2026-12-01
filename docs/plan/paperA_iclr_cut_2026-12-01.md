# Paper A: cut to a 9-page ICLR main text (2026-12-01)

Source: the panel of 2026-12-01 (`docs/review/paperA_panel_2026-12-01_mlconf/editorial_decision.md`). Must-fix items
used here: R1 (restructure to 8–9 pages, led by the composition results), R2 (delta of Contribution 1 over the 2026 works,
lead with the three-field result), R3 (state the positive-prior regime in the headline), R5 (keep each theorem's
hypotheses and caveats in the main text), R6 (drop the d = 8/32 sentence from abstract and contributions), R8 (qualify
"guidance strengths used in practice exceed it"), R9/R10 (one sentence each on product of experts and on
locality/creativity accounts).

## Mechanism: one source, two layouts

`paper_theory/main.tex` already switches layout with `\iclrversion` (build target `A_iclr`):
- `\ificlr <ICLR text>\else <TMLR text>\fi` gives an ICLR-only version of a passage.
- `\moveblock{name}{...}` prints a block in place for TMLR and stores it for ICLR.
- `\placeblock{name}` prints the stored block in the appendix (ICLR only).

**The TMLR output must not change**: `pdftotext` of `A_tmlr` and `A_arxiv` must stay identical to the PDFs in
`revision_wip/pdf/`. Every change is therefore inside an ICLR branch or a `\moveblock`.

## What stays in the ICLR main text (target: Conclusion ends on page 9)

| Part | ICLR main text | To the appendix (via `\moveblock`/`\placeblock`) |
|---|---|---|
| Abstract | new ICLR version, at most about 150 words: three-field blend first, the positive-prior regime stated, two-field results as an extension, the trained-network caveat; no d = 8/32 sentence | — |
| Introduction | Figure 1 (hero TikZ); a shortened motivation; 4 contributions led by the three-field blend and the sign rule, with a one-sentence delta for the two-field results; Table 1 (scope map); "What this means in practice" cut to its caveat, the composition-boundary bullet with R8 qualified, and the leak sentence | Figure `fig:unrolled`; the other practice bullets; the Organisation paragraph is dropped |
| Related work | short version (about half a page): empirical optimum and memorisation; the 2026 two-field results and what is new here; guidance and composition (product-of-experts contrast, R9); locality, creativity and smoothed closed-form samplers (R10) | full TMLR section as "Extended related work" |
| Setup, Section 4 | definitions, Fact, Theorem `thm:endpoint` and everything later sections use | the label-noise / kernel discussion not needed later |
| Section 5 | all theorem and proposition statements (posmix, twofields, composition, spectral, twoatom) and the tables of the sign rule; one short paragraph per result with its hypotheses | the proof-template table, Example `ex:hyperplane` (keep a one-line pointer), the composition and spectral figures, the signed-combinations figure, longer discussions |
| Section 6 | Proposition `prop:regular` and two sentences | the rest |
| Section 7 | one short "Numerical evidence" summary of about two-thirds of a page | the full TMLR section |
| Limitations, Conclusion | shortened, keeping the scope caveats (R5) | — |

Theorem statements and proofs are the author's and are not changed. The statements after the Conclusion (broader
impact, use of LLMs, reproducibility) stay as they are; the LLM paragraph is never edited.
