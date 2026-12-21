# Journal-Fit Review Report (Phase 2, paper-visible)

Seat: eic (Journal-Fit Reviewer). Venue: ICML 2027 main track. Material reviewed: the 67-page conference build (`manuscript.txt`, with pages 1, 2, 3, 6, 7, 8, 16 and 20 checked against the rendered PDF). The supplementary extended version was not available to this seat, as the brief requires. Statements that point to it (prefix S) are judged only on what the submission itself reports.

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
trigger: "dense passages that obscure the logical order, or frequent forward pointers to appendix or supplement material that a reader must chase to follow the argument"

### D6: venue_fit_and_contribution
score: warn
trigger: "the significance for the venue's readership is asserted rather than argued"

## Review Body

criteria_binding_unavailable

No formal venue criteria were bound for this review. The judgements below apply the general ICML standards named in the seat brief (soundness, presentation, significance/contribution, originality, reproducibility), the 8-page main-text limit, and my Phase 1 scoring plan. They make no claim of conformance with formal venue criteria.

### Reviewer Identity
Senior Area Chair for ICML 2027 (main track). My research covers the theory of generative models, in particular the mathematical analysis of diffusion and flow-based samplers. I judge theory papers by whether their results change what the ICML readership can claim.

### Overall Recommendation (seat signal for the synthesizer)
Major Revision. This is a preliminary signal only; the editorial decision belongs to the synthesizer.

### Confidence Score
4. Confidence reflects uncertainty and scope only. I did not verify the proofs line by line, and I did not see the supplement.

### Calibration Status
`NOT_CALIBRATED`

### Criterion-Bound Judgements
| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D5: main text within the venue page limit; anonymity | Phase 1 D5 plan; seat brief (8-page limit) | MEETS | text: p. 8, §6 ends the main text; p. 9 holds the AI Use and Impact statements | The main text ends on p. 8. The author block, footnote and script names are anonymised. | none identified | no |
| D5: central claims and key evidence assessable from the main text | Phase 1 D5 plan | PARTLY_MEETS | text: §4.2.1 p. 4; §5 pp. 7–8 | Theorems 4.3, 4.4, Prop. 4.5 and Cor. 4.6 are stated in full in the main text. Theorems 4.1 and 4.2 are given as conclusions only. The numbers in §5 rest mostly on S-tables. | the supplement was not seen | yes: drives the D5 warn |
| D5: clarity, notation, figures, internal pointers | Phase 1 D5 plan | PARTLY_MEETS | figure: Fig. 4(a); text: App. A.1 p. 18 | The exposition is dense. Notation such as ξ⋆ and v̄ appears before it is defined. Figure 4 carries stale result labels, and the appendix points to §5 material that §5 does not contain. | none identified | yes: drives the D5 warn |
| D6: scope fit for ICML | Phase 1 D6 plan | MEETS | text: §1 p. 1 | Flow matching, guidance and memorisation theory are core ICML topics. | none identified | no |
| D6: originality against the closest cited work | Phase 1 D6 plan | MEETS | table: Table 7 p. 31 | The threshold wc, the sign rule and the spectral test are new as stated. The fixed-strength part of Thm. 4.2 is credited to prior work. | I did not search for omitted prior work (domain seat) | yes: credible new core |
| D6: significance argued for the readership | Phase 1 D6 plan | PARTLY_MEETS | text: §1 p. 1; §6 p. 8 | The motivation for the main regime is tractability. The paper says no known pipeline uses that regime, and learned networks miss the blends. | none identified | yes: drives the D6 warn |
| D6: headline claims match the results | Phase 1 D6 plan | PARTLY_MEETS | text: p. 2 | The abstract is carefully delimited. The title's question is broader than the class of interventions the paper answers it for. | none identified | no: a repair of wording only |

These judgements are not totalled or mapped mechanically to the signal.

### Summary Assessment
The paper studies the exact (closed-form) regression target of conditional flow matching on a finite training set. It asks which interventions move the endpoints of its deterministic flow off the training atoms: label noise, label averaging, classifier-free guidance and its schedules, and compositional generation. Its regime is priors strictly positive on a common finite support, as under Gaussian noise on identifying labels.

- **Reweighting results.** Positive mixtures, bounded nonnegative schedules of bounded variation, and every fixed affine combination of two fields only reweight the atoms.
- **Blends.** A blend needs at least three fields, some subtracted. At a two-atom tie, the blend needs a subtracted field with intermediate log-odds (Prop. 4.5).
- **Threshold.** The score-sum conjunction blends exactly above wc = 1/sinh²B in every training set (Cor. 4.6). A spectral test decides the higher-dimensional case (Thm. 4.4).

The mathematics is precise, the scope is stated with unusual care, and the positioning against the closest convergence results is explicit.

From the editorial side I see two problems:

1. **Significance.** The paper concedes that no known pipeline uses the regime where the new blend results live. Its trained networks reach the blends only with an oracle input centred at the known tie. So the significance for ICML readers rests on theoretical interest that the paper asserts more than it argues.
2. **Exposition.** The 8-page main text is dense to the point of being hard to follow. It leans on the appendix and on about twenty pointers into an unreviewed supplement. The build also has stale result labels and dangling cross-references.

Both problems are repairable. The core is publishable, but the paper needs a clearer significance argument and a lighter main text. My signal is therefore Major Revision.

### Strengths

### S1: An exact, dataset-free threshold for blends under the conjunction
Corollary 4.6 shows that the conjunction gives the midpoint of a tied pair positive probability exactly when w > 1/sinh²B. This holds in any training set and dimension, whatever the priors are off the pair. Part (c) covers the critical value itself. The result is sharp, short and memorable, and Figure 2(a)–(b) shows the pitchfork at wc clearly.
**Evidence Anchor**: `equation: Eq. (7) and Corollary 4.6, pp. 5 and 7, wc = 1/sinh²B`

### S2: One proof template organises every intervention result
All positive results run through the same two steps: (S1) convergence and (S2) null off-support basins. Composition is identified as the point where (S2) fails. This makes the logic of the paper easy to state, even if the main text compresses it heavily. Table 5 tabulates how each result verifies the two steps.
**Evidence Anchor**: `text: §4.2 p. 4 "All results of this subsection follow one two-step template"`

### S3: Explicit separation from the closest convergence results
Appendix C.1 derives the fixed-strength atomicity from Jiang & Ma (2026) and Liu & Zuazua (2026), with the range where that derivation fails. Table 7 sets each prior result beside this paper's claims. This is the kind of positioning an area chair needs in order to credit novelty.
**Evidence Anchor**: `table: Table 7, p. 31 — prior results and endpoint claims on finite data, last row "This paper"`

### S4: The sign rule gives a usable classification of common recipes
Proposition 4.5 turns the blend question at a two-atom tie into a sign pattern on half log-odds, and Table 6 applies it to recipes practitioners know. These include guidance, negative prompts by substitution or on an unconditional base, and the conjunction.
**Evidence Anchor**: `table: Table 6, p. 19 — recipe rows with the intermediate field and the blend verdict`

### S5: The learned-field results are honest and reported with seeds
Table 2 reports that learned guided label averages rarely reach the blend. Standard velocity networks score 0.000 at most targets. The table gives five-seed means with standard deviations, and the abstract and §6 repeat this negative finding rather than hiding it.
**Evidence Anchor**: `table: Table 2, p. 7 — "velocity" column 0.000 ± 0.000 at two atoms B = 1, 2wc and 5wc`

### S6: The regime map makes the scope visible at a glance
Table 1 separates three regimes: positive priors, hard conditioning at identifying labels, and hard conditioning at shared labels. It marks the cells that neither this paper nor the cited results cover.
**Evidence Anchor**: `table: Table 1, p. 3 — columns "Positive priors (h > 0)", "Hard, identifying labels", "Hard, shared labels"`

### Weaknesses

### W1: The significance of the blend results for the ICML readership is asserted, not argued
**Problem**: The new results all live in a regime the paper itself says nobody uses: the sign rule, the threshold wc and the spectral test. That regime is strictly positive priors on identifying labels, averaged, guided or composed across records. The stated reason for studying it is tractability: "we study it because every endpoint is determined there" (p. 1). Section 6 repeats that the blends need priors "which no known pipeline uses". Two further facts narrow the reach:

- In the experiments, standard networks miss the blends. Networks reach them in more than one seed only with an input centred at the known tie (Table 2).
- The deployed regime (classifier-free guidance with condition dropout on shared labels) is explicitly not covered. The hard-conditioning shared-label conjunction, which is the regime closest to deployed composition, gets only a local result, and only in Appendix B.3 (Thm. B.7).

The "What the answer changes" paragraph (p. 2) argues well for the reweighting half of the paper. It does not say who would use the blend results, or what a theorist of memorisation would do differently because of them.

**Evidence Anchor**: `text: §1 p. 1 "We know of no deployed pipeline that then averages, guides or composes such labels across records"`

**Why it matters**: At ICML the significance criterion is decisive for a theory paper whose new core is confined to a stylised regime. Without an argued link, reviewers outside this niche will read the blends as a curiosity.

**Suggestion**: Give the blend results a concrete consumer in the main text. Possible routes:

- Move the hard shared-label conjunction (Thm. B.7(c), which blends for every w ≥ 0) into the main text as the bridge to deployed composition.
- State what the exact threshold predicts for a trained compositional sampler, and how it could be tested.
- Show one setting where a model-level quantity tracks wc.

**Severity**: Major
**Confidence**: 4 — core expertise: theory of diffusion and flow samplers; editorial judgement of significance

### W2: The main text is too compressed for an ICML reader to follow without the appendix
**Problem**: The central intervention theorems are only summarised in the main text:

- Theorems 4.1 and 4.2 are given as conclusions; their full statements are in Appendix A.1.
- The proof template (S1)–(S2) depends on "the boundedness, continuity and limit-point conditions on m̄ of Lemma C.2", which the main text does not state.

Notation appears before it is defined:

- The Contributions list (p. 2) uses "the common profile ξ⋆", which is defined only in §4.2.4.
- Figure 1 uses a guided average v̄ that the main text never defines; the text calls it vφ,w.
- Table 1 and §1 use "hard conditioning", "identifying labels" and "positive priors" before §3–4 define them.

Several main-text sentences carry three or four qualifiers each, so the logical order is hard to recover. Examples are the "What the answer changes" paragraph on p. 2 and the Limitations paragraph on p. 8.

**Evidence Anchor**: `text: §4.2.1 p. 4 "Theorems 4.1 and 4.2 are stated in full in Appendix A.1 with their numbers; we state their conclusions."`

**Why it matters**: The paper must be followable from 8 pages. As written, an ICML reviewer who stops at p. 8 can follow the threshold story (§4.2.3–4.2.5) but not the reweighting half or the template that ties the two together.

**Suggestion**: Make the following changes:

- State Theorem 4.2(a)/(c) in full in the main text, and compress Theorem 4.1 to one display.
- Move the Lemma C.2 conditions into one sentence of §4.2.
- Define ξ⋆ and v̄ (or drop them) before their first use.
- Cut the hedges in §1 and §6 down to one clear statement of scope. Table 1 already carries the scope.

**Severity**: Major
**Confidence**: 4 — core expertise: reading and chairing ML theory submissions

### W3: Main-text empirical claims and one key qualifier depend on the unreviewed supplement
**Problem**: The main text points into the extended version about twenty times: App. SF.2 eight times, and Tables S7, S9, S15, S18, S20, S21 and S23, among others. Most of §5 can be checked only there:

- the certified sink rows (Table S7);
- the "143 of 3841" signed combinations;
- the CIFAR-10 exact-field pairs;
- the ratio-test and copy-detection fractions (Table S9);
- the factor table (Table S23).

More importantly, the qualifier on the headline reweighting result is supported only by App. SF.2: "only reweight" holds as t → 1 at fixed h, and at a positive cutoff some mass stays near a tie, not uniformly in h. The submission's own appendix also lists Proposition SF.5 (certified sinks) and the SF.10–SF.12 envelope results as proved, but only in the supplement (Table 4; Reproducibility statement, p. 15).

**Evidence Anchor**: `text: §1 Contributions item 3, p. 2 "at a positive cutoff some mass stays near a tie, not bounded uniformly in h (App. SF.2)"`

**Why it matters**: The S-pointers do not affect the theorems, which the conference appendix proves. They do leave the experimental section and the finite-cutoff caveat unassessable from the submission. That caveat governs how practitioners should read "only reweight".

**Suggestion**: Do one of the following:

- Supply the extended version as supplementary material.
- State in the main text the one or two numbers each S-pointer supports. For example, give the size of the near-tie mass at the cutoff used, and the copy-share fractions behind Table S9.

**Severity**: Major
**Confidence**: 3 — editorial judgement; supplement not seen, so I cannot say how much of the S-material the main text could absorb

### W4: Figure 4(a) cites result numbers that do not exist in this build
**Problem**: The right column of Figure 4(a) cites "Thm 5.1(d)", "Thm 5.1(e)", "Thm 5.2(a), (c)", "Thm 5.2(a)", "Prop 5.5(b)" and "Thm 5.3(b)". The paper has no Section 5 theorems. The intended results are presumably Theorem 4.1(d),(e), Theorem 4.2(a),(c), Proposition 4.5(b) and Theorem 4.3(b).

**Evidence Anchor**: `figure: Figure 4(a), p. 20 — right-column labels "Thm 5.1(d)" through "Thm 5.3(b)"`

**Why it matters**: This is the figure the main text cites as the illustration of the sign rule ("appendix Figure 4", p. 7). Stale labels make it unverifiable and signal an unchecked build.

**Suggestion**: Regenerate the figure with the current numbering, and add a build-time check that every result label printed inside a figure resolves.

**Severity**: Minor
**Confidence**: 5 — directly read from the rendered page

### W5: Appendix sentences refer to Section 5 for material that Section 5 does not contain
**Problem**: Several appendix sentences send the reader to Section 5 for material that is not there:

- App. A.1 (p. 18) says "Section 5 finds that the two give different atom assignments" (a field mixture against the field of a mixed prior). Section 5 reports nothing of the kind.
- The Figure 4 caption (p. 20) says the nonzero entries 0.742 and 0.316 are "numerical results ... (Section 5)". Section 5 does not report them.
- The proof of Theorem 4.4 (p. 51) refers to "the simplex and box configurations of Section 5", and Remark C.7 (p. 57) says the face condition "covers every configuration of Section 5". Section 5 names no simplex or box configuration.

These look like leftovers from the extended version.

**Evidence Anchor**: `text: App. A.1 p. 18 "Section 5 finds that the two give different atom assignments"`

**Why it matters**: The pointers do not resolve, so the claims they support cannot be checked from the submission.

**Suggestion**: Point each sentence at the S-numbered location, or delete it, or move the relevant number into §5.

**Severity**: Minor
**Confidence**: 5 — checked each pointer against §5 (pp. 7–8)

### W6: The title's question is answered only for a narrower class than it suggests
**Problem**: The title asks "Which Interventions Leave the Training Set?" about guidance and composition in general. The paper answers it for exact fields with strictly positive priors on a common support, in the limit t → 1 at fixed h, for the deterministic flow. For the most common deployed intervention, the paper says that "our results do not say that such guidance only reweights" (p. 2). That intervention is classifier-free guidance trained with condition dropout on shared labels. The abstract delimits the scope correctly, so the mismatch is confined to the title.

**Evidence Anchor**: `text: §1 p. 2 "our results do not say that such guidance only reweights."`

**Why it matters**: The title sets reader expectations. A reviewer who expects an answer for deployed guidance will feel misled by p. 2.

**Suggestion**: Name the regime in the title or subtitle, for example "... under Positive Priors" or "for the Exact Conditional Flow-Matching Target".

**Severity**: Minor
**Confidence**: 4 — editorial judgement

### W7: Contributions item 3 presents largely deduced results as a contribution
**Problem**: Item 3 is headed "By contrast, mixtures and fixed two-field combinations only reweight". The item itself then says that, for fixed w ≥ 0 and some schedules, this follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2). The genuinely new part is positive mixtures and bounded-variation schedules with jumps or slow approach, and it is modest. Table 1 still attributes "Guidance w ≥ 0, fixed" to Thm. 4.2 alone, and the statement of Theorem 4.2(a) does not mark its fixed-strength part as deducible. The separation is accurate, but it lives in App. C.1 and Table 7 rather than at the point of claim.

**Evidence Anchor**: `text: §1 Contributions item 3, pp. 2–3 "this follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2)"`

**Why it matters**: Reviewers will weigh the contribution list. A listed item whose core is prior work invites a charge of inflation that the paper does not deserve.

**Suggestion**: Recast item 3 as context ("we extend the known fixed-strength result to ...") and mark Thm. 4.2(a) at fixed w as recovering prior work. Credit Jiang & Ma and Liu & Zuazua in the Table 1 guidance cell.

**Severity**: Minor
**Confidence**: 4 — based on the paper's own App. C.1 and Table 7; I did not read the cited preprints

### W8: The number of CIFAR-10 pairs differs between Figure 2 and Section 5.1
**Problem**: The two places describe different numbers of CIFAR-10 pairs, both citing App. SF.2:

- The Figure 2(c) caption shows "Four of the eight CIFAR-10 pairs of Appendix SF.2".
- Section 5.1 says that at 2wc the exact field gives the midpoint a positive fraction on twenty CIFAR-10 pairs.

These may be different sets, but the submission does not say so.

**Evidence Anchor**: `text: §5.1 p. 8 "a positive fraction on twenty CIFAR-10 pairs"`

**Why it matters**: This is a small consistency issue. It affects how readers count the evidence for the high-dimensional illustration.

**Suggestion**: State both set sizes and how each set was selected.

**Severity**: Minor
**Confidence**: 4 — text comparison; supplement not seen

### Detailed Comments

**Journal Fit.** The topic fits ICML squarely: flow matching, classifier-free guidance, compositional generation, and memorisation theory. The kind of result also fits: exact dynamical-systems theorems with illustrative experiments. Most of the cited literature appears at ICML, NeurIPS and ICLR. The 8-page limit is respected: the main text ends on p. 8, and the AI Use and Impact statements on p. 9 do not count. The concern is not scope but readership. As written, the paper speaks to a small group already working on exact-score flows.

**Originality.** The new core is credible as stated:

- the exact threshold wc in every training set (Cor. 4.6, including the critical value via Thm. C.14);
- the sign rule at two-atom ties (Prop. 4.5);
- the spectral criterion with its matrix threshold (Thm. 4.4).

The paper says plainly that the reversal of the symmetric-tie instability by a signed three-field combination is new relative to Raya & Ambrogioni (2023) and Biroli et al. (2024). The reweighting half is a modest extension of very recent 2026 preprints (Jiang & Ma; Liu & Zuazua, version 2 revised October 2026). For ICML 2027 these are close to concurrent work, and the paper's explicit deduction in App. C.1 is the right way to handle them.

**Significance.** See W1. The paper argues its reweighting result well, and that result has a practical message: if guidance reduces copying in a trained sampler, the reduction comes from the fit, the cutoff or the discretisation, not from the target. The blend results lack an equivalent message. Table 2 shows that standard learned fields do not reach the blends. The Impact Statement rightly declines to claim a deployed risk.

**Structural Coherence.**

- **Title, abstract and conclusion.** The abstract, Contributions and §6 state the same scope consistently: exact field, deterministic flow, t → 1 at fixed h, positive priors versus hard conditioning. The title is the exception (W6).
- **"Prove that".** In the abstract, "prove that" governs only the reweighting sentence. The later sentences, on the three-field requirement, the intermediate log-odds and wc, are also proved in the paper (Thms. 4.1–4.2, Prop. 4.5, Cor. 4.6). The sentence on the networks is clearly empirical. I found no clause that "prove" covers without support.
- **Placement.** Figure 4 floats into the middle of Appendix B (p. 20), far from Appendix A, which discusses it.

**Title & Abstract.** The abstract is accurate but crowded, with about eight results in one paragraph. Leading with the threshold result would help readers.

**Conclusion.** The conclusion is aligned with the body and appropriately hedged. Its last two sentences repeat the scope disclaimer a third time.

### Questions for Authors
1. Can the hard shared-label conjunction result (Thm. B.7(c): the midpoint tie is charged for every w ≥ 0) be promoted to the main text and extended beyond a local statement? It is the regime closest to deployed composition, and it would directly answer the significance question (W1).
2. At the cutoff your samplers use, how large is the near-tie mass that the positive-cutoff caveat leaves, as a fraction of sources, for the configurations of Table 2? Can that number be stated in the main text instead of App. SF.2 (W3)?
3. Is there any trained-model observable, short of an oracle input centred at the tie, whose behaviour changes at wc and so could test the threshold on a learned compositional sampler?
4. Are the eight CIFAR-10 pairs of Figure 2(c) a subset of the twenty pairs of §5.1, and how were the pairs chosen (W8)?

### Minor Issues
- Theorem 4.3 (p. 5) opens with "Setting of (a) and (b)." This reads as a stray phrase. Did you mean to refer to the setting of the two preceding results?
- The first paragraph of App. A.1 (p. 16) refers to "the linear-Gaussian experiment" and Σpost. No such experiment appears in this build.
- Figure 1 caption: the symbol v̄ should match the main-text notation vφ,w.
- Table 1 caption: the a.s. exceptional-set note would be easier to parse as a footnote to the table.
- The script names in the Reproducibility statement and App. B.3 carry a project prefix (paperA_). This is harmless for anonymity, but it could be neutralised.
- The ICML author instructions were not fetched. The page-limit judgement uses the format rule stated in the seat brief.
