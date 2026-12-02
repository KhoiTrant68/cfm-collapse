contract_role: eic

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: warn
trigger: "Isolated broken or dangling cross-references to relocated figures, tables or sections, minor disagreement between summary surfaces and the supplement on scope details"

### D6: venue_fit_and_contribution
score: warn
trigger: "The contribution is real and fits the venue but its delta over prior work, its headline status, or its significance for practitioners is under-argued or overstated in places, fixable by rewriting without new results."

## Review Body

Area-chair summary. The submission asks which modifications of the exact (empirical-optimal) conditional flow-matching field can move its endpoints off a finite training set. Its positive results (positive mixtures of fields, two-field affine combinations including fixed and bounded-variation guidance) say the endpoint stays on the atoms almost surely; its negative result is that the score-sum conjunction of compositional generation, a signed three-field combination, can put positive mass on the midpoint of two atoms above an explicit threshold, with a spectral criterion (Thm. 5.4) and a two-atom sign rule (Prop. 5.5). The topic fits ICLR's generative-models and learning-theory tracks: exact-field memorisation and guidance theory are active topics there, and the paper is written in ICLR format with the main text inside nine pages (Conclusion on page 9; impact, AI-use and reproducibility statements follow). All theorem statements are in the main text, and I could read the main argument there.

My main reservations are about significance and framing, not correctness (I did not check proofs). (i) The paper itself shows that standard trained velocity networks miss the blends and that trained image networks do not follow the reference, so the practical payoff for ICLR readers is mostly a statement about an idealised object. (ii) Part of the "keep the atoms" half is, by the paper's own account, derivable from Jiang & Ma (2026) with Liu & Zuazua (2026). What is genuinely new is concentrated in Sections 5.3 to 5.5, but the title, the order of Section 5 and Table 1 still present the paper mainly as a map of which interventions keep the atoms. (iii) Some summary surfaces state results more broadly than the theorems, and several cross-references in the relocated appendix material no longer match. I read these as warn-level, fixable by rewriting and reframing without new results; none of them blocks the submission.

### S1: The intervention map is a clear organising device
Table 1 and Figure 1 give a reader, on page 2, the whole result as a one-line endpoint statement per intervention, each pointing to its theorem. Theory submissions at ICLR rarely do this, and it makes the paper easy to assess from the main text.
**Evidence Anchor**: table: Table 1 (main text, p. 2)

### S2: The practical paragraph is mostly calibrated
The "What this means in practice" paragraph says that every statement concerns the exact field, that the trained networks do not reach it, and that the conjunction threshold depends on a confidence B that the authors do not estimate. This is the right level of hedging for an exact-field result.
**Evidence Anchor**: text: §1, "What this means in practice" — "which we do not estimate"

### S3: The delta over the closest convergence results is stated openly
Contribution 3 and Appendix C.1 openly concede that fixed-strength atomicity follows from two 2026 results, derive it, and then say what the paper adds (arbitrary mixing measures, bounded-variation schedules with jumps, composition). Few submissions are this candid, and it makes the novelty judgement checkable.
**Evidence Anchor**: text: Appendix C.1 — "can also be deduced from Jiang & Ma (2026) and Liu & Zuazua (2026)"

### S4: The sign rule maps onto recipes practitioners use
Proposition 5.5 and Table 6 turn the theory into a classification of familiar prompting recipes (guidance, negative prompt by substitution, positive/negative prompt pairs, conjunction). This is the most practitioner-facing output of the paper.
**Evidence Anchor**: table: Table 6 (Appendix A.3)

### W1: Significance for ICLR practitioners rests on an object trained models do not implement
**Problem**: Every result is about the exact field. The paper's own experiments show standard velocity networks never reach the blends, the tie-centred input that recovers them requires knowing the tie in advance, and trained CIFAR-10 networks do not follow the label-noise reference. The conjunction threshold is stated in terms of B, which the paper does not estimate for any deployed sampler. ICLR readers therefore get a sharp characterisation of an idealised sampler, plus the negative message that the exact field gives no protection against replication, but no tool they can apply to a trained model.
**Evidence Anchor**: text: §7, Learned fields — "Standard velocity networks miss the blend at every guidance strength (Table 2)"
**Why it matters**: Significance is a core ICLR criterion. Without a bridge to trained samplers, area chairs and reviewers in the generative-models track may read the paper as mainly of mathematical interest, and that reading is central to the accept/reject decision.
**Suggestion**: State in the introduction which audience is served (theory of exact-field memorisation and guidance, auditing of samplers that approach the empirical optimum), and why a support characterisation of the exact field matters when trained networks deviate from it, for example as the reference against which memorisation in the large-model, small-data regime is measured. If any result transfers (e.g. Prop. D.1 as a design constraint for architectures that should be able to memorise or blend), make that the practical takeaway rather than the privacy reading.
**Severity**: Major
**Confidence**: 4 — core expertise: theory of score/flow samplers and ICLR reviewing standards

### W2: The new contribution is not clearly the headline of the paper
**Problem**: The paper itself says fixed-strength atomicity under guidance follows from prior work. The positive half adds arbitrary mixing measures and bounded-variation schedules, and Appendix C.1 shows that cited results already cover some schedules (e.g. constant near the endpoint). The genuinely new part is composition: Thm. 5.3, a d = k = 1 two-atom existence result; Thm. 5.4, a spectral criterion restricted to hyperbolic profiles whose matrix threshold (d) needs a common equilibrium of averaged and unconditional means, which the paper says holds in symmetric configurations; and Prop. 5.5, a necessary condition at two-atom ties. Contribution 1 puts composition first, but the title, Section 5's order (5.1, 5.2 before 5.3 to 5.5) and the bulk of Table 1 frame the paper as a map of interventions that keep the atoms.
**Evidence Anchor**: text: §2, Convergence of the flow — "New here are arbitrary mixtures, schedules of"
**Why it matters**: For a full main-track paper, the AC must be able to name the one result the community will cite. As framed, reviewers may weigh the paper by its least novel half, and the composition results, which are general-position only in their necessary direction, may look like a special-case appendix to a known convergence theory.
**Suggestion**: Reframe around "composition is the boundary": title and abstract lead with the conjunction result and the spectral/sign-rule classification, and the positive results are presented as the needed contrast and generalisation. Say explicitly how far Thm. 5.4(d) reaches beyond symmetric configurations, or name that as the open problem.
**Severity**: Major
**Confidence**: 4 — core expertise: guidance and exact-field convergence literature

### W3: The abstract states the threshold result more generally than the theorems establish it
**Problem**: The abstract opens with "for exact fields whose priors are strictly positive on a common finite support" and then says that the conjunction sends positive probability to a midpoint "exactly above an explicit threshold". The "exactly" (if and only if) statement is proved for the symmetric two-atom configuration (Thm. 5.3, Prop. 5.5(c)). For general priors, Thm. 5.4(d) gives a sufficient matrix threshold under a common-equilibrium hypothesis. The title, which asks about "a conditional flow" without saying it means the exact field, raises the same calibration issue in milder form.
**Evidence Anchor**: text: Abstract — "to the midpoint of two training examples exactly above an explicit threshold"
**Why it matters**: My card asks whether title and abstract promise something the main text can confirm. Here a careful reader of Sections 5.3 and 5.4 finds the iff only in the symmetric case.
**Suggestion**: Qualify in the abstract ("in the symmetric two-example conjunction, exactly above wc = 1/sinh^2 B; in general above a spectral threshold under a common-equilibrium condition"), and consider "exact conditional flow" in the title.
**Severity**: Minor
**Confidence**: 4 — direct comparison of abstract with theorem statements

### W4: Stale theorem numbers in a relocated appendix figure
**Problem**: The right-hand labels of Figure 5(a) cite results by numbers that no longer match the main text. Guidance and negative prompt by substitution cite "Thm 5.3(a), (c)" and "Thm 5.3(a)", which in the current numbering is the composition theorem. The prompt/negative-prompt row cites "Prop 5.6(b)", which does not exist. The w ≤ wc conjunction row cites "Thm 5.4(b)" where Thm. 5.3(b) is meant. Table 6, which carries the same rows, uses the correct numbers.
**Evidence Anchor**: figure: Figure 5(a), right column labels "Thm 5.3(a), (c)", "Prop 5.6(b)", "Thm 5.4(b)" (Appendix A.3)
**Why it matters**: This figure illustrates the sign rule, the paper's main practitioner-facing result. Wrong pointers there undermine trust in the move of material out of the main text.
**Suggestion**: Regenerate the figure with the current labels (5.2(a),(c); 5.2(a); 5.5(b); 5.3(b)), and check every relocated caption for the old numbering.
**Severity**: Minor
**Confidence**: 5 — direct cross-check against main-text numbering

### W5: The limitations section disagrees with the appendix on the dimensions of the learned composition runs
**Problem**: Section 8 says the learned composition runs use d ≤ 2, and the abstract says "in experiments with d ≤ 2". Appendix A.4 and Table 17 report learned guided label averaging in d = 8 and d = 32, flagged as incomplete (one d = 128 run out of memory, others stopped with unsolved sources, no tie-centred input).
**Evidence Anchor**: text: §8 and Appendix A.4 — "our learned composition runs use three to" ... "d = 8 and d = 32 the networks also miss the blend"
**Why it matters**: The ICLR-specific branches (abstract, limitations) should agree with the appendix. Reporting unfinished runs only in the appendix, while the main text says no such runs exist, invites a credibility question at rebuttal.
**Suggestion**: Either drop the d = 8/32 runs until they finish, or mention them in Section 7 and Section 8 as an incomplete negative check, with the caveats the appendix already gives.
**Severity**: Minor
**Confidence**: 5 — direct comparison of the two passages

### W6: Contribution 4 rests on a statement that is not in the main text
**Problem**: Appendix A says every theorem and proposition statement of the main text stays there. Contribution 4 and Section 6, however, rely on Proposition D.1, whose precise statement (including the part (b) cited in A.4) appears only in Appendix D. Sections 6 and 7 are each two short paragraphs that depend on appendix tables (13, 7, 16) for their content.
**Evidence Anchor**: text: §1 contribution 4 — "A network with integrable Lipschitz bounds has an atomless"
**Why it matters**: ICLR reviewers need not read appendices. A listed contribution whose formal statement exists only in the appendix cannot be confirmed from the main text.
**Suggestion**: Either state Prop. D.1 compactly in Section 6 (it is short), or demote it from the contribution list to a remark.
**Severity**: Minor
**Confidence**: 4 — reading of main text against appendix organisation note

### W7: Main-text references to relocated figures and tables do not say they are in the appendix
**Problem**: The main text cites Figure 9, Table 7, Table 13 and Figure 5 as if they were in the body, without saying they are in the appendix (Table 6 is the one exception). A reader looking for them in the nine pages will not find them.
**Evidence Anchor**: text: §5.3 — "exponentially small (Figure 9)"
**Why it matters**: The references still resolve, but only through the appendix; this is a presentation issue under ICLR's page limit.
**Suggestion**: Write "Figure 9 in Appendix A.4" (and similarly for the others), or move one small composition figure (e.g. Figure 3 or Figure 9(b)) back into the main text, since composition is the headline.
**Severity**: Minor
**Confidence**: 5 — direct check of main-text references

### W8: Appendix captions point to main-text Section 7 for material that now lives only in the appendix
**Problem**: Relocated captions and paragraphs send the reader to "Section 7" for numbers that the shortened Section 7 does not contain. Examples: the 13% / 41% triangle fractions in Figure 2, and the field-versus-prior-average atom assignments mentioned in Appendix A.3.
**Evidence Anchor**: text: Figure 2 caption — "13% to the centre and 41% to edge midpoints (Section 7)"
**Why it matters**: These are dangling cross-references created by the move to the conference layout.
**Suggestion**: Redirect them to Appendix A.4 or F.2.
**Severity**: Minor
**Confidence**: 4 — direct check of the shortened Section 7
