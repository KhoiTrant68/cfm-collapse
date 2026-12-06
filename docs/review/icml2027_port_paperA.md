# ICML 2027 layout for paper A (target `A_icml`), 2026-12-04

Source: `paper_theory/main.tex`. Kit: `icml2027.sty`/`.bst` from the official ICML 2027 zip, copied
unchanged into `paper_theory/`. The kit's `algorithm.sty`, `algorithmic.sty` and `fancyhdr.sty` were
not copied: `algorithm` comes from the TeX distribution, the existing `paper_theory/fancyhdr.sty`
is kept, and `algorithmic` clashes with the paper's `algpseudocode` (see below).

Build: `python submit/build.py A_icml` writes `submit/A_icml/` and `submit/pdf/A_icml.pdf`
(same leak scan, comment stripping and pruning as `A_iclr`).

## Mechanism

- `submit/build.py`: new target `A_icml` (`edit_icml` prepends `\def\icmlversion{}`), layout
  `icml` with venue files `icml2027.*`.
- Preamble: `\icmlversion` loads `icml2027` (anonymous submission, no `[accepted]`), the Times
  clone under XeTeX as for ICLR, and sets `\iclrtrue` and the new `\icmltrue`. So every ICLR
  `\moveblock` move and every `\ificlr` short text applies to ICML as well.
  `ver@algorithmic.sty` is marked as loaded before `icml2027`, because the kit's
  `\RequirePackage{algorithmic}` conflicts with `algpseudocode` (Appendix algorithms).
- Title block: `\twocolumn[...]` with `\icmltitle`, `\icmlauthorlist` (one anonymous
  placeholder author and affiliation, as in the example), `\icmlcorrespondingauthor`,
  `\icmlkeywords`, `\printAffiliationsAndNotice{}`; `\icmltitlerunning` in the preamble.
  `\bibliographystyle{icml2027}`. The appendix starts with `\newpage\appendix\onecolumn`
  (as in the example), so the appendix keeps the one-column layout of the other versions.
- New ICML-only helpers (no effect on TMLR/ICLR/arXiv): `\icmlmoveblock`/`\icmlplaceblock`;
  `widefigure`/`widetable` (= `figure*`/`table*` under ICML, plain `figure`/`table` otherwise);
  `\icmlstart`, `\icmlqbr`, `\icmlend` (break a display in ICML only).

## Two-column adaptation

| Item | ICML change |
|---|---|
| Figure 1 (page-2 data teaser, `fig:unrolled`) | `figure*`; top of page 2 |
| Table 1 (`tab:interventions`) | `table*`; top of page 3 |
| Figure 2 (composition threshold, `fig:composition`) | `figure*`; top of page 6 |
| Table 2 (`tab:learned-main`) | `table*`; printed before Section 6 (via `\learnedmaintable`) so that it lands on top of page 8, inside the main body; TMLR/ICLR print it at its old place in Section 7 |
| Displays (1) `eq:sampling`, (3) `eq:prior-field`, (9) `eq:profile-mean` | broken over lines in ICML only (same math) |

TikZ figures (`hero_interventions`, `tie_mechanism`, `spectral_basins`) are all in the appendix
in the conference layout (already moved for ICLR), which is one column in ICML, so they print at
their natural size. Main body: no Overfull hbox from a figure or table. The only Overfull hbox in
the whole PDF is 3.65 pt at display (8) inside Theorem 5.3(c); it was left alone because it sits in
a theorem statement.

## Moves (beyond the ICLR moves, which ICML inherits)

ICML inherits every ICLR move to Appendix A (overview schematic, practice list, full related
work, Fact 4.1 / Thm 4.2 / Thms 5.1-5.2 statements with their numbers, proof template and its
table, Example A.1, rates, tie/phase/spectral figures, sign-rule table and signed-combinations
figure, the full numerical section); see Appendix A of `A_icml.pdf`. ICML-only moves:

1. **Reproducibility statement** -> start of Appendix A (`\icmlmoveblock{repro}`), since ICML
   exempts only the AI Use and Impact statements from the page limit. Text unchanged.
2. **Impact statement**: the ethics text is printed after the AI use text
   (`\icmlmoveblock{impact}`), under `\section*{Impact Statement}`, to follow the kit order
   (AI Use Statement, Impact Statement, References). Text unchanged.

No caption or paragraph was shortened beyond the existing ICLR short versions: with the ICLR
text the ICML main body already fits in 8 pages. Kept in the main body: abstract, introduction
with contributions and the page-2 data figure, Table 1, Thm 5.3, Thm 5.4, Prop 5.5 statements,
the proof ideas of Thms 5.3 and 5.4 (Prop 5.5 has none in any version), Figure 2 (composition
threshold), Table 2, limitations, conclusion.

## Headings

- `\section*{AI Use Statement}` (ICML) for the existing "AI use statement"; paragraph text unchanged.
- `\section*{Impact Statement}` (ICML) for the existing ethics / broader-impact text.
- The contributions list gets `beginpenalty=10000` in ICML only, so that "Contributions." is not
  left alone at the bottom of page 1.

## Page counts (A_icml, 71 pages)

- p1: title, abstract, introduction; p2: Figure 1, contributions, related work; p3: Table 1,
  setup, exact reference; p4-p7: Section 5 (Figure 2 on p6), Sections 6-7 start on p7.
- p8: Table 2 (top), end of Section 7, Limitations, **Conclusion ends in column 1 of page 8**;
  AI Use Statement and Impact Statement from column 2 of page 8; References from page 9;
  appendix (one column) from page 13.

## Checks

- `build.py A_icml A_iclr A_tmlr A_arxiv`: all ok (71 / 75 / 79 / 79 pages); no `??`; leak scan ok.
- A_iclr, A_tmlr, A_arxiv: `pdftotext -layout` text identical to the pre-port builds;
  `pdf_numbers.py compare` against pre-port snapshots: removed 0, added 0. A_iclr Conclusion
  still on page 9.
- A_icml vs A_iclr numbers: removed only ICLR margin line numbers 3905-4049, the ICLR header
  "2027", and `2404.07724`, `2511.05940` as split URLs in the narrow bibliography column (both
  still printed as `arXiv:2404.07724` and `arXiv:2511.05940`); nothing else removed.
- `check_notation.py A`: clean (the existing `(1-t)` warning is unchanged).
- `verify_paper_numbers.py`: 882 passed, 8 failed (as before).
- Fonts: all embedded, no Type 3.
