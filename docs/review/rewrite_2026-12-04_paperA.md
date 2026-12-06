# Paper A: coherence rewrite pass, 2026-12-04

Scope: `paper_theory/main.tex` only, prose only. No theorem, lemma or proposition statement or proof,
no number, table cell, figure, `% TODO(author)` comment or AI use statement was changed. The ICLR
layout gets more editing than TMLR/arXiv, which share the rest of the source.

## Gates (after the pass)
- Builds: A_iclr 75 pp, A_tmlr 79 pp, A_arxiv 79 pp, the same as before. No `??`, no undefined references.
- ICLR: the Conclusion still ends on page 9 (line 485), and the Ethics statement starts on page 10.
- `pdf_numbers.py compare` against snapshots taken before editing: removed 0 and added 0 in all three layouts, including the ICLR line numbers.
- `check_notation.py A`: clean. The pre-existing `(1-t)` warning is unchanged.
- `verify_paper_numbers.py`: 882 passed, 8 failed, the same as the baseline.
- Overfull \hbox: the per-layout list is identical to the baseline, so the pass added none.

## Changes by section
**Abstract (ICLR).** The blend sentence is rewritten to match Contribution 1: "exactly above w_c" for
two examples, and "a spectral test decides at hyperbolic profiles, with a sufficient threshold when
the fields share an equilibrium". The old sentence, "midpoint ... in any dimension above a sufficient
spectral threshold at hyperbolic profiles with a common equilibrium", was garbled and implied a
midpoint in any dimension. **(TMLR)** The question now uses "sampling interventions", and the
regime is worded "priors strictly positive on a common support".

**Introduction (ICLR).** The sentence "so the answer says ... as opposed to how well a network fits
it, not what a trained sampler produces" is untangled. The transfer statement keeps Prop. D.1 and
"no bound for fields near the exact one", but no longer repeats "neither at training examples nor
at blends", which Contribution 4 and §6 already say. P2 introduces *positive prior* and *blend* as
terms, and Figure 1 is now cited in the claim it illustrates ("Table 1; Figure 1 on three atoms").
**(TMLR)** The single long paragraph is split into question/audience/transfer and answer/regime.
"Intervention", "positive prior" and "blend" are introduced there, and the page-2 Figure
(fig:unrolled), which no TMLR body text cited before, is now cited.

**Contributions.** ICLR: the "Under hard conditioning a two-field average already blends (5)" sentence is dropped from item 1, because P2 states it just above, together with Eq. (5).
The qualified headline itself is unchanged. Item 4 opens "A regular network has no endpoint atom",
because the intro has just stated Prop. D.1. TMLR: the items are reordered to the ICLR order
(headline, sign rule, "By contrast ... only reweight", transfer). Item 2's heading is now the exact R2
wording ("With positive priors, composition is the only intervention in this map that leaves the
training set"), as revision_response promised. "A diagnostic for learned fields" is renamed to
"What transfers to a learned field", as in ICLR. "record i" becomes "example i".

**Fig. overview caption (TMLR main / ICLR App. A.1).** The caption used the qualifier twice; it now
uses it once, with the R2 headline wording. **Fig. 1 (page-2 teaser) caption.** "every source"
becomes "almost every source", which matches the a.s. theorems.

**Practice paragraph and bullet.** "The conjunction blends exactly when B > asinh(1/sqrt w)"
becomes "The two-atom conjunction ...". This matches S7, which restricts "exactly when" to two
atoms.

**§5 opening (both).** "guidance applied to an average ... does not" (keep the atoms) becomes "need
not". The old wording overstated Thm 5.3, which blends only above w_c. "With positive priors" is
added to the keep-the-atoms half. P_N^+ is named "the positive priors" where it is defined.
**§5.1 (ICLR).** The hard-conditioning sentence is tightened ("our results, which assume positive
priors, say nothing about that regime"). **§5.2 end.** "strictly positive priors" becomes
"positive priors", and "training examples" becomes "training atoms". TMLR keeps "under hard
conditioning they can".

**§5.3.** The proof idea cites "appendix Figure 4", consistent with "appendix Figure 6" in §5.4.
The pitchfork sentence now cites Figure 2(a), the main-text threshold figure, which shows cosh
zeta_u = sqrt(w/w_c). The old "(Figure 2)" reference sat on "exponentially small", which Figure 2
does not show; TMLR still cites the phase diagram there. ICLR also gets a paragraph break between
the proof idea and the discussion.

**§7.** The citation now reads Figure 2(b), and "appendix Table 7" in ICLR. "inner prior" becomes
"intermediate prior" in both layouts, the term of Prop. 5.5 and the notation table. "Label-noise
networks" becomes "Networks trained with label noise". TMLR: the opening that said twice that the
computations are finite-time is merged, a duplicated RK4 sentence is removed, and the closing "Every
exact-field computation agrees with the theorems", which S8 had promised to drop, now reads "Where the
exact-field computations can test the theorems, they agree with them".

**Limitations (ICLR).** "strictly positive priors on a common support" becomes "positive priors",
the term the intro now defines.

**Conclusion.** ICLR: the headline now uses the R2 wording verbatim, and the rest of the long
sentence is split into a list: reweight; threshold; spectral; sign rule. It also says "exact field,
the regression target". TMLR: it opens with the same headline plus the hard-conditioning contrast,
and "record probabilities" becomes "probabilities for the training examples".

**Ethics/Broader impact.** "an auditor needs all three" becomes "a data holder needs all three to
rank the records", consistent with S17. The run-on risk sentence is split, with "This risk is not
shown for deployed samplers" first; its content is unchanged.

## Deliberately left
- Title (TODO(author) R6), all TODO(author) items, theorem statements and proof sketches. Only one
  figure reference in the ICLR proof idea was changed.
- The intentional repetitions are kept: the qualifier on every headline statement (R2), the hard-conditioning contrast in the intro, §5.1, §5.3, Limitations and Conclusion (R5), and the transfer caveat in the abstract, intro, §6 and Conclusion (R1/R6).
- The ICLR page budget is full: page 9 ends at line 485. Further additions need equal cuts.
