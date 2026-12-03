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
trigger: "Exposition is dense or forward-references the appendix often, some figures or tables need the appendix to interpret"

### D6: venue_fit_and_contribution
score: warn
trigger: "title and abstract promise somewhat more than the evidence supports"

## Review Body

### Reviewer Identity
Journal-Fit Reviewer, configured as an experienced NeurIPS Area Chair for Probabilistic methods / Deep generative models, with several cycles of papers on diffusion memorisation and generalisation, closed-form/empirical-denoiser analyses and hybrid samplers. Proofs and the statistical adequacy of individual intervals are outside this card's remit.

### Overall Recommendation
Major Revision. In NeurIPS terms, the paper in its current form is borderline, leaning reject. It also has a timeline problem with the configured venue (W1) that must be resolved before any venue decision.

### Confidence Score
4. The area is mine. I did not check the proofs, and I did not recompute any interval.

### Calibration Status
`NOT_CALIBRATED`

### Criterion-Bound Judgements
No venue criteria were bound for this run (criteria_binding_unavailable). The rows below are judged against the sprint-contract dimensions only and make no claim of conformance with formal NeurIPS criteria.

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D5 writing_and_structure | sprint contract D5 | PARTLY_MEETS | text: §6 lines 274-275; text: Checklist Q7 line 1556 | Headline numbers are in main-text Tables 1-3, but the Limitations section relies on unintroduced appendix experiments, and the uncertainty for the central control is appendix-only | Page compliance checked from the PDF text only (conclusion ends on p. 9) | yes, warn-level |
| D6 venue_fit_and_contribution | sprint contract D6 | PARTLY_MEETS | text: §2 line 87; text: Abstract line 13; text: References line 379 | The delta is real but narrow and largely null on the public model; the title over-promises; the timeline is inconsistent with the stated venue | The timeline judgement uses general knowledge of NeurIPS deadlines, not a bound criterion | yes, warn-level; W1 needs editorial resolution |

### Summary Assessment
On class-conditional EDM models of CIFAR-10 (500, 1000, 2000 and 50000 training images), the paper swaps the trained denoiser for the exact empirical posterior mean partway through sampling, in both directions. It builds the exact field twice, from the training images and from equally many unseen images. The new element is this seen/unseen control. With it, memorising models settle on and land on training images from σ = 5 but on unseen images only from σ ≈ 0.15. On the public model both readouts are identical for seen and unseen images. The "early choice, late landing" pattern there is therefore generic, not training-specific. A per-trajectory landing theorem (Theorem 4.1) occupies roughly two pages, and the paper states that its measurements do not test it.

The work is careful and unusually candid about its scope. Its transferable lesson is clear: a swap readout against training images alone does not show memorisation, so use an unseen reference. That lesson is worth having, but at main-track level the contribution is narrow:
- The headline result on the public model is null.
- The temporal picture itself is acknowledged as prior work.
- The paper does not show that any published conclusion changes under the control.
- The theory is disconnected from the experiments.
- Evidence comes from one dataset and one sampler, with a training-recipe confound across the key contrast.

The title promises a general "when" answer that the body does not deliver. The citation dates are inconsistent with a NeurIPS 2026 submission. My recommendation is Major Revision: refocus on the control as the contribution, show its bite on a prior claim, and retarget the venue and cycle.

### S1: A clear, transferable methodological lesson
The conclusion states a portable rule: a swap readout against training images alone can describe any denoiser near any image, and an unseen-reference control is needed. This is the kind of takeaway a NeurIPS reader can apply beyond CIFAR-10.
**Evidence Anchor**: text: §7 lines 307-309 "A swap readout computed against training images alone can"

### S2: The control is simple, well matched and genuinely new in this combination
Both sets have equal size, the same conventions are used for seen and unseen runs, and both swap directions are run. The paper correctly positions the novelty as the combination of the exact-field swaps with a held-out reference, which neither the hybrid-sampler papers nor the train/held-out gap papers provide.
**Evidence Anchor**: text: §2 lines 90-92 "What we add is the combination"

### S3: An intermediate model strengthens the reading
The 2000-image model, half of whose samples are new, still shows a large seen/unseen gap. This shows that the training-specific part of landing does not require full memorisation and partly mitigates the recipe confound.
**Evidence Anchor**: table: Table 3, row "2000"

### S4: Scope discipline
The paper repeatedly declines to over-claim. It says it is not a detector, that the theorem is untested and that the control was only partly pre-stated. This candour is above the venue norm.
**Evidence Anchor**: text: §1 line 61 "We do not claim a better detector of memorisation."

### S5: Reproducibility affordances
A script-level map from every number and figure to code is provided, and stored per-sample outputs regenerate the tables.
**Evidence Anchor**: text: Reproducibility statement line 489 "regenerates every number in the paper"

### S6: Transparent disclosure of companion overlap
The overlap with the anonymous companion submission is stated explicitly in the main text, with a list of what is and is not shared.
**Evidence Anchor**: text: §3 line 132 "Overlap with the companion submission."

### W1: Timeline inconsistent with a NeurIPS 2026 main-track submission
**Problem**: The PDF carries the NeurIPS 2026 submission footer, but the reference list cites arXiv preprints from June to November 2026 (e.g. 2606.*, 2608.*, 2610.*, 2611.*). It also cites versions revised in October 2026 and NeurIPS 2026 proceedings papers. NeurIPS main-track full-paper deadlines fall in May of the conference year, so this manuscript could not have been submitted to the 2026 main track in this form.
**Evidence Anchor**: text: References line 379 "13419v3. Version 3, revised 8 October 2026."
**Why it matters**: The venue and cycle as configured are not attainable. If the paper is retargeted (NeurIPS 2027, or ICLR/ICML 2027), the concurrent-work boundary changes. Several of the 2026 works the paper positions against (Dodson et al., Kaiser and Kollmann, Liu et al. 2026, Sesmat et al.) would then be published prior work that must be engaged in full, not concurrent work.
**Suggestion**: Confirm the actual target and cycle, update the style footer, and re-audit the related-work positioning against the prior-work cut-off of that cycle.
**Severity**: Major
**Confidence**: 4 — venue-process knowledge; the exact deadline is not in the manuscript

### W2: Delta over the closest prior work is narrow, and the public-model headline is null
**Problem**: The paper concedes that the collapse time and the hybrid samplers already describe an early decision and a late one, and that the level of choice is close to what posterior concentration predicts (lines 81-83). Its addition is the seen/unseen control. On the public model, the one most readers care about, the control returns "no difference" for both readouts.
**Evidence Anchor**: text: §2 line 87 "already describe an early decision and a late one, using training images only"
**Why it matters**: A NeurIPS reader gets a correct but modest cautionary result, namely that a known temporal picture is generic on a non-memorising model, plus a positive result on small memorising subsets. Without a stronger demonstration of consequences (W3), this is closer to a workshop or TMLR-scale contribution than a main-track one.
**Suggestion**: Make the control the explicit primary contribution and quantify what it changes, for example the share of the apparent "choice" signal that survives the unseen reference, on more than one dataset or architecture.
**Severity**: Major
**Confidence**: 4 — core area expertise

### W3: The lesson's bite on prior work is asserted, not demonstrated
**Problem**: The transferable claim implies that some published swap-based readings conflate generic behaviour with memorisation. The only direct comparison with Bertrand et al. and Liu et al. is an axis alignment, which the paper itself calls not like-for-like. No prior result is re-run with the control.
**Evidence Anchor**: text: Appendix A.2 line 590 "so this is not a like-for-like comparison"
**Why it matters**: Significance at this venue rests on showing that the field's current interpretation changes. Re-running one published hybrid-sampler readout with an unseen reference, for example on a released checkpoint, would turn the cautionary note into a demonstrated correction.
**Suggestion**: Re-run at least one prior protocol (Bertrand et al.'s τ sweep or Dodson et al.'s model exchange) with an unseen-reference control, and report what changes.
**Severity**: Major
**Confidence**: 3 — I may be unaware of follow-ups that already do this

### W4: Title and abstract promise more than the body delivers
**Problem**: The title "Chosen Early, Landed Late: When Trained Diffusion Models Copy Their Training Images" frames a general answer to when models copy, and presents early choice and late landing as the mechanism. The body's main finding on the public model is that this pattern is that of a denoiser near any image. The scope is also limited to class-conditional EDM on CIFAR-10.
**Evidence Anchor**: text: Abstract line 13 "and late landing are those of a denoiser started near any image."
**Why it matters**: Reviewers will judge the paper against its title. A title that headlines a pattern the paper shows to be non-specific invites a "claims exceed evidence" score.
**Suggestion**: Retitle around the control and its lesson, and state the dataset and model scope in the abstract.
**Severity**: Minor
**Confidence**: 4 — standard venue practice

### W5: The theory contribution does not connect to the experiments
**Problem**: Theorem 4.1 and its setting occupy most of Sections 3-4, roughly a quarter of the main text. The paper states that the measurements do not test it, that no prediction from it was stated in advance, and that its hypothesis holds for most samples that do not land.
**Evidence Anchor**: text: §6 line 286 "are compatible with the theorem but are not evidence for it."
**Why it matters**: The three listed contributions do not form one thesis. The theorem uses page budget that the control (W2, W3) and its uncertainty (W8) need, and a NeurIPS reviewer will ask what the theorem buys empirically.
**Suggestion**: Either derive and test one falsifiable prediction of Theorem 4.1 (e.g. a fixed handed state with a varied late field, the control the paper says was not run) or move the theorem to an appendix or the companion and use the space for the empirical contribution.
**Severity**: Major
**Confidence**: 4 — editorial judgement of structure; proof correctness not assessed

### W6: The main text is not self-contained
**Problem**: Section 6 (Limitations) discusses EXP-1, synthetic problems with d ≤ 10, CIFAR-10 and MNIST inpainting, five-seed learned experiments, the transfer theorem and Theorem A.1. None of these is introduced in the main text. The posterior-concentration comparison that grounds the "not new" concession sits in appendix Figure 8, and the robustness of the headline levels sits in appendix Tables 13-14.
**Evidence Anchor**: text: §6 line 274 "The learned experiments (Appendix A.4) use five seeds, the synthetic"
**Why it matters**: The paper is 54 pages with a 9-page body, and reviewers are not obliged to read appendices. Limitations about experiments the reader has never seen signal a manuscript compressed from a longer one, which weakens the presentation score.
**Suggestion**: Limit Section 6 to what the main text reports, or give the appendix experiments a one-paragraph main-text summary. Move one compact panel of Figure 8 into the main text.
**Severity**: Minor
**Confidence**: 4 — direct reading

### W7: Training-recipe confound limits what the public-model null means
**Problem**: The public model differs from the subset models in training length (200 vs 10 Mimg) and augmentation, not only in N. The paper does not know whether a subset-recipe model on 50000 images would behave like the public one.
**Evidence Anchor**: text: §6 line 283 "between them is therefore not a contrast in training-set size alone"
**Why it matters**: The headline null on the public model cannot be attributed to dataset size, training length or augmentation, so the significance argument ("what is specific to the training set grows with memorisation") rests on the subset models alone.
**Suggestion**: Train one 50000-image model with the subset recipe, or one subset model with the public recipe, even at reduced length.
**Severity**: Major
**Confidence**: 3 — the methodology seat owns the design judgement; I assess only the consequence for significance

### W8: The central control table carries no uncertainty in the main text
**Problem**: Table 3, the paper's primary evidence, reports point shares and point half-landing levels. Wilson intervals exist only for =L in appendix Table 18. I found no interval for the unseen half-landing levels, and the checklist concedes the point-only reporting.
**Evidence Anchor**: text: Checklist Q7 line 1556 "Tables 1 and 3 report point shares"
**Why it matters**: The key claim is an equality, "same for both sets" (0.56 vs 0.56; 0.900 vs 0.896). A claim of no difference needs intervals or an equivalence margin in the main text to be read as such.
**Suggestion**: Add intervals (or a paired-difference interval) to Table 3 for both =L and the half-landing level.
**Severity**: Minor
**Confidence**: 3 — presentation judgement; statistical adequacy left to the methodology seat

### W9: The "early choice" readout reduces largely to the nearest image of the state
**Problem**: The net→exact =L readout agrees with the nearest training image of the network's own state within 0.04 for s ≤ 1. The paper says the swap adds little to the state itself.
**Evidence Anchor**: text: §5.2 line 219 "The swap adds little to the state itself"
**Why it matters**: Half of the title ("Chosen Early") and one of the two swap directions then measure a nearest-neighbour geometry of intermediate states that needs no exact-field swap. This further narrows the novel instrument to the exact→net direction plus the control.
**Suggestion**: Say this in the introduction and present the state-argmax as the primary choice readout, keeping net→exact as confirmation.
**Severity**: Minor
**Confidence**: 3 — reading of the reported numbers

### W10: The landing-level headline depends on the criterion, and the seen = unseen equality is shown under one criterion only
**Problem**: The public model's half-landing level ranges from s = 0.148 to 1.132 across four on-atom criteria. The seen/unseen comparison in Table 3 uses only the paper's d1/d2 < 1/3 criterion, and appendix Table 14 gives the other criteria for seen images only.
**Evidence Anchor**: text: §5.2 line 250 "from s = 0.148 to 1.132 across four on-atom criteria"
**Why it matters**: The abstract's σ ≈ 0.56 is convention-bound. The equality is plausibly robust because conventions are shared, but this is not shown.
**Suggestion**: Report the unseen half-landing levels under all four criteria.
**Severity**: Minor
**Confidence**: 3 — I may have missed an appendix table

### W11: The pre-stated readings of the control did not hold
**Problem**: The control was pre-stated for =L with two readings, and the appendix reports that neither held. The landing comparison that now carries the reading was not stated in advance. The main text discloses this.
**Evidence Anchor**: text: Appendix F line 1311 "Neither stated reading holds as written."
**Why it matters**: This is honest, but the narrative of Section 5.2 is post hoc relative to the pre-statement. Reviewers will weigh that.
**Suggestion**: Keep the disclosure and frame the landing comparison explicitly as exploratory.
**Severity**: Minor
**Confidence**: 4 — direct reading

### W12: Companion-submission overlap needs the companion supplied to the AC
**Problem**: Section 3 restates three results that are also the starting point of the anonymous companion submission, and Lemma B.3 with its proof is taken from the companion. The disclosure is good. Under NeurIPS dual-submission practice, overlapping concurrent submissions should be made available, anonymised, to reviewers and the AC.
**Evidence Anchor**: text: §3 lines 133-134 "we restate them because Section A.4 and Appendix B use them"
**Why it matters**: The overlap appears to be background plus one lemma, which is well below "substantially similar". The AC still needs to verify this.
**Suggestion**: Upload the anonymised companion as supplementary material and state that the experiments and Theorem 4.1 do not appear in it (already said in the text).
**Severity**: Minor
**Confidence**: 3 — I cannot see the companion

### W13: Checklist answers that will draw attention
**Problem**: Q8 (compute) is answered [No] although Appendix E reports most of the compute. Only training wall-clock and synthetic/U-Net compute are missing, which is easy to add, so the [No] is self-inflicted. Q16 [N/A] is defensible under the guideline, but LLMs were also used to cross-check the written proofs. Q3 [Yes] covers Lemma B.3, whose proof comes from the companion.
**Evidence Anchor**: text: Checklist Q8 line 1588 "it does not give training wall-clock times or the compute of the synthetic and"
**Why it matters**: These are minor presentation risks, but checklist [No] answers are noticed.
**Suggestion**: Add the missing compute and answer [Yes]. Keep Q16 [N/A] but make the proof cross-check wording explicit.
**Severity**: Minor
**Confidence**: 4 — checklist familiarity

### Detailed Comments

#### Journal Fit
The topic (memorisation versus generalisation in diffusion samplers) is squarely in scope for NeurIPS Probabilistic methods / Deep generative models. The genre, a careful empirical-control study plus a side theorem on one dataset, fits main-track expectations less well. Retargeted as "a control the field should use", with one demonstration that it changes a prior conclusion, it would fit well. As is, TMLR would also be a natural home.

#### Originality
The seen/unseen exact-field control is new in this combination. The temporal picture is conceded as known. Theorem 4.1 is a relative-error version of a classical vanishing-perturbation argument.

#### Significance
The paper's own framing hinges on the public model, where the result is null, and on the transferable rule. The rule's significance is argued but not demonstrated against prior work (W3).

#### Structural Coherence
Three contributions (control, "where memorisation acts", untested theorem) compete for 9 pages. The first two cohere. The third does not (W5).

#### Title & Abstract
The abstract is accurate but dense and notation-heavy (σ levels without context). The title over-claims (W4).

#### Conclusion
The conclusion is the clearest part of the paper and states the lesson well. Lead with it.

### Questions for Authors
1. Which venue and cycle is this actually for, and which of the 2026 works are you treating as prior versus concurrent?
2. Can you show, on any published hybrid-sampler or model-exchange protocol, that adding the unseen reference changes a stated conclusion?
3. What would Theorem 4.1 predict that the current measurements could falsify, and why was that experiment not run?
4. Does the public model's seen = unseen equality hold under the three other on-atom criteria and with intervals?

### Minor Issues
- Line 98: "N ," spacing in the training-set definition; check math typesetting.
- The Figure 1(a) axis labels render as "s = 0:5" in the extracted text; check the font encoding in the figure.
- The 1000-image model is "stopped after 0.5 Mimg" and called likely undertrained. Consider dropping it from the main tables or flagging it more clearly, since it does not bear on the thesis.
