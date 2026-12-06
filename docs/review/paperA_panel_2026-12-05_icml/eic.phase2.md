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
trigger: "The main text is assessable but dense, relies on frequent appendix pointers for supporting tables, figures or formal statements"

### D6: venue_fit_and_contribution
score: warn
trigger: "The contribution is real and in scope but its delta over prior work, its practical relevance, or the assumptions limiting the headline claim are presented less clearly or less proportionately than they should be"

## Review Body

Journal-Fit Review Report (Journal-Fit Reviewer, ICML 2027 main track, full research paper). Calibration status: `NOT_CALIBRATED`. Criteria binding: none resolved; this report judges fit from field-general expectations for a top machine-learning conference and makes no claim of conformance with formal ICML 2027 criteria.

Overall recommendation (seat signal for the synthesizer): Major Revision. In ICML terms this is a borderline paper: the theory is in scope and contains a clean, memorable new result, but its audience is narrow and the 8-page main text is very dense. Most of the needed changes are rewriting and reframing; one concern, the narrow practical regime, can only be framed more clearly, not removed. Seat confidence: 4 (core expertise in the exact-field and guidance theory of diffusion and flow models; I did not check proofs line by line or audit the numerics).

Summary assessment. The paper studies the exact (closed-form, empirical-optimum) conditional flow-matching field on a finite training set. It asks which sampling-time interventions (label noise, mixtures of fields, guidance with fixed or bounded-variation schedules, two-field affine combinations, and the three-field conjunction of compositional generation) move the endpoint law off the training atoms. Assuming priors that are strictly positive on a common finite support (Gaussian label noise on labels that identify single examples), it shows that mixtures and two-field combinations only reweight the atoms. The fixed-strength cores of these results are credited to prior work. The conjunction, by contrast, blends: for two atoms it puts positive probability on their midpoint exactly when w > 1/sinh^2 B (Theorem 5.3). In any dimension, a spectral criterion decides the question at hyperbolic profiles (Theorem 5.4), and a sign rule says that a blend needs a subtracted field with intermediate log-odds (Proposition 5.5). Learned fields are shown to have atomless endpoint laws (Proposition D.1), and standard velocity networks miss the blends (Table 2). The mathematical contribution is real and the scoping is unusually candid. Its weaknesses for this venue are (i) significance: the regime excludes standard classifier-free-guidance training, and nothing transfers to trained samplers; and (ii) presentation: the main text is very dense, leans on the appendix, and its headline wording does not match its own Table 1.

### S1: A well-posed question organised by one summary table
The paper asks one sharp question about the regression target, not about a trained model, and Table 1 answers it intervention by intervention, with the result that proves each row. A reader can see the whole scope on page 3. This is the kind of organising device that makes a theory paper legible at ICML.
**Evidence Anchor**: text: Table 1, p. 3 "Table 1. Endpoints of the exact flow."

### S2: A clean, closed-form new result at the boundary of known theory
Theorem 5.3 gives an exact threshold, wc = 1/sinh^2 B, at which a signed three-field combination reverses the symmetry breaking at a two-atom tie. It also gives a persistence statement and a near-threshold law that the computations in Figure 2 match. This is a crisp result that the diffusion-theory community (symmetry breaking, spurious attractors) will recognise and can build on.
**Evidence Anchor**: text: Section 5.3, Theorem 5.3, p. 5 "Theorem 5.3 (Three fields can blend: guided label av-"

### S3: Honest attribution of the prior-work core
Contribution 3 and Section 5.1 state that the fixed-strength cores of Theorems 5.1 and 5.2 follow from Jiang & Ma (2026) with Liu & Zuazua (2026). Appendix C.1 carries out that deduction explicitly. A reviewer who knows these papers will not feel misled about the delta.
**Evidence Anchor**: text: Section 5.1, p. 4 "Theorems 5.1 and 5.2, whose fixed-strength core follows"

### S4: Proportionate practical framing and Impact Statement
The introduction says that little transfers to learned fields. The "What this means in practice" paragraph and the Impact Statement both say that the exact field is not reached by the trained networks, that blend basins need stiff integration, and that the risk is not shown for deployed samplers. This framing is proportionate and avoids the privacy over-claiming common in this literature.
**Evidence Anchor**: text: Section 1, p. 1 "fers to learned fields: a network with integrable Lipschitz"

### W1: The regime in which the main phenomenon lives is narrow for the ICML audience
**Problem**: The positive-prior assumption holds under Gaussian noise on labels that identify single examples (inpainting-like conditioning). The paper says it does not hold for classifier-free guidance trained with condition dropout on shared class or text labels, which is the regime ICML readers mean by guidance and composition. In the other natural regime, hard conditioning at identifying labels, a two-field average already blends trivially (eq. 5, Theorem B.5). For shared labels only a local result exists (Theorem B.7). So the threshold phenomenon that is the paper's main novelty is shown only in a conditioning regime that is unusual in practice. On top of that, the exact field is not reached by trained networks: Proposition D.1 rules out atoms entirely for regular networks, and Table 2 shows that blends are recovered only with an oracle input centred at a known tie.
**Evidence Anchor**: text: Section 1, p. 2 "They do not arise for classifier-free guidance"
**Why it matters**: For an ICML main-track theory paper, a reviewer will ask who uses the result. As written, the audience is theorists of the empirical optimum. That is a legitimate ICML audience, but a narrow one, and the paper must make the case for it explicitly rather than through caveats spread across Sections 1, 6, 8 and the Impact Statement.
**Suggestion**: Add one paragraph to the introduction on why the exact-field, positive-prior regime is the right model object (for example, as a worst-case reference for a data holder, or as the first setting in which composition is provably different from guidance). Say plainly what the result implies for, and does not imply about, standard classifier-free guidance with shared labels. If Theorem B.7 can be summarised in the main text in two sentences, do so.
**Severity**: Major
**Confidence**: 4 — core expertise: guidance and empirical-optimum theory; venue-level significance judgement

### W2: Main-text self-containment depends on appendix statements and an appendix-only proof template
**Problem**: Theorems 5.1 and 5.2, Fact 4.1 and Theorem 4.2 are stated in full only in Appendix A.3. The two-step template (S1)/(S2) that organises Section 5 is stated and proved only in the appendix. The notation table (Table 3) and the terms table are also there. Section 7 consists largely of pointers to appendix Tables 7, 9 and 13 and Figures 4, 6, 7 and 8, so a reader who stays in pages 1-8 must take most of the numerical evidence on trust. The new results (Theorems 5.3, 5.4, Proposition 5.5) are stated in full in the main text, so the paper is still assessable, but only with effort.
**Evidence Anchor**: text: Section 5, p. 4 "stated in Appendix A.3 and proved once in Appendix C.3."
**Why it matters**: ICML reviewers are not obliged to read the appendix. The summaries of Sections 5.1 and 5.2 are compressed proof sketches full of undefined symbols (Θ, β, C′, Carathéodory trajectories), which a general theory reviewer will find hard to verify or even parse.
**Suggestion**: Shorten the proof sketches of Sections 5.1 and 5.2 and use the space for a compact statement of the template ((S1) and (S2) in two lines each) and a short notation box. In Section 7, bring the single most decisive appendix table into the main text (for example, a two-row extract of Table 7) and cut the remaining pointers to a sentence.
**Severity**: Major
**Confidence**: 4 — direct reading of the main text against the 8-page standard

### W3: The headline wording is ambiguous and conflicts with the paper's own Table 1
**Problem**: Contribution 1, the Conclusion and the Figure 3 caption say that, with positive priors, composition is the only intervention "in this map" that leaves the training set. The main text never says which map is meant. Table 1, the natural candidate, lists endpoint noise ρ > 0, which also leaves the atoms, and fixed averaging under hard conditioning, which blends. The second is excluded by "with positive priors"; the first is not.
**Evidence Anchor**: text: Section 9, p. 8 "composition is the only intervention in this map that"
**Why it matters**: The card for this seat flags this headline as the claim a reader will remember. A reviewer who reads it against Table 1 will see a contradiction even though the mathematics is not at fault.
**Suggestion**: Define the scope once ("among interventions that modify the field through its priors, with no added noise") and use that phrase in the contributions, Figure 3 and the Conclusion. Alternatively, mark the endpoint-noise row of Table 1 as outside the class.
**Severity**: Minor
**Confidence**: 4 — direct comparison of the headline sentence with Table 1

### W4: The abstract is too dense for the general ICML reader and points into the appendix
**Problem**: The abstract compresses five results into terms that are defined only in Section 5 ("hyperbolic profiles", fields that "share an equilibrium", "intermediate prior log-odds"). It also cites appendix theorem numbers (Theorems B.5 and B.7).
**Evidence Anchor**: text: Abstract, p. 1 "(Theorems B.5 and B.7)"
**Why it matters**: The abstract decides whether bidders and area chairs engage with the paper. In its current form, only specialists can tell what the contribution is.
**Suggestion**: Lead with the question and the single sharpest result (the two-atom threshold), describe the spectral criterion and the sign rule in plain words, and drop the appendix theorem numbers.
**Severity**: Minor
**Confidence**: 4 — venue-level presentation judgement

### W5: The schedule novelty is not delimited in the main text against prior results
**Problem**: Contribution 3 lists bounded nonnegative schedules of bounded variation as new. Appendix C.1 concedes that prior results already cover absolutely continuous schedules whose deviation from their limit is square integrable in logarithmic time, for example schedules that are eventually constant. The genuinely new part is jumps and arbitrarily slow approach to the limit. The main text does not say this.
**Evidence Anchor**: text: Appendix C.1, p. 34 "when the deviation of the weight from its limit is square integrable in logarithmic time."
**Why it matters**: The delta of Theorem 5.2(c) is smaller than the contribution list suggests, and a reviewer who knows the prior work will find this out from the appendix rather than from the authors.
**Suggestion**: Add one clause to Contribution 3 naming the schedule classes that prior work already covers.
**Severity**: Minor
**Confidence**: 3 — relies on the paper's own account of prior work in Appendix C.1; the cited preprints were not checked

### W6: The exact threshold in higher dimensions is limited to symmetric configurations
**Problem**: Theorem 5.3 is a d = k = 1, two-atom result. In general dimension, Theorem 5.4 decides only at hyperbolic profiles, and its explicit threshold (d) needs a common equilibrium, which the paper says holds in symmetric configurations. Elsewhere that threshold is only sufficient. The abstract's "in any dimension" is correct but may be read as more general than it is.
**Evidence Anchor**: text: Section 5.4, p. 6 "The common equilibrium of (d) holds in symmetric"
**Why it matters**: The generality of the new content bears on whether the contribution is broad enough for a main-track theory paper. The limitation is stated in Section 5.4 but not in the abstract or the contribution list.
**Suggestion**: In the contribution list, state that the exact threshold is known for the two-atom case and for symmetric configurations, and that elsewhere the criterion is a test applied at a given profile.
**Severity**: Minor
**Confidence**: 3 — reading of the theorem statements; generality not independently checked

Detailed comments.

Journal fit: The topic (memorisation and endpoint laws of the exact empirical flow-matching field, guidance, composition) is in scope for ICML and continues a line of ICML, ICLR and NeurIPS papers on the empirical optimum. It is not out of scope, and nothing suggests the contribution is already published in full, so no fatal condition applies.

Originality: The new content is Theorems 5.3 and 5.4 and Proposition 5.5, together with the extensions to arbitrary mixing measures and to bounded-variation schedules. The first three carry the paper. Taken together this is a sufficient delta for a conference theory paper, provided it is stated without the ambiguities noted in W3, W5 and W6.

Significance: This is the main risk for acceptance (W1). The paper's own candour, that the result holds for the exact field, under label noise on identifying labels, and is not reached by trained networks, will lead reviewers to ask for a stronger argument for why the object matters.

Structural coherence: The title, abstract, contributions and conclusion agree with each other. Over-promising is limited to the headline wording (W3). The Limitations section is complete and specific.

Title and abstract: The title is accurate and question-shaped. The abstract is over-compressed (W4).

Conclusion: It restates the results accurately and ends with the right open question (whether trained compositional samplers come near the blends).

Questions for authors.
1. Which intervention set does "this map" denote, and is endpoint noise inside or outside it?
2. Can you give one concrete deployed or plausible conditioning setup, beyond CIFAR-10 inpainting, in which labels identify examples and the label noise h is positive, and say what B would be there?
3. Can Theorem B.7 (hard conjunction with shared labels) be summarised in the main text so that readers interested in standard classifier-free guidance see what is known for their regime?

Minor issues (below the finding threshold).
- Figure 1 caption: "at twice wc = 1.160" can be read as 2wc = 1.160. Panel (b) uses w = 2.32, so write "at w = 2wc = 2.32 (wc = 1.160)".
- Figure 2(b) caption cites appendix Table 15. Name the quantity plotted rather than relying on the table.
- Section 7, "Exact fields": the sentence calling the RK4 stress test "a consistency check that cannot fail" undercuts the evidence. Either drop the check from the main text or explain what it adds.
- The main text should define β, Θ and C′ before the Section 5.1 and 5.2 sketches use them, or point to a single notation box.
- The AI Use Statement and Impact Statement are clear. Check whether ICML 2027 requires the AI-use disclosure in a specific place.

Criterion-bound judgements (seat remit only; not totalled or mapped to a decision):
| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D5 writing_and_structure | contract D5; Phase 1 plan | PARTLY_MEETS | W2, W4 anchors | Assessable but dense; heavy appendix reliance | Field-general ICML expectations only | yes, repairable by rewriting |
| D6 venue_fit_and_contribution | contract D6; Phase 1 plan | PARTLY_MEETS | W1, W3, W5, W6 anchors; S2, S3 | In scope with a real delta; narrow regime and headline scoping need reframing | Proofs and prior preprints not checked by this seat | yes, the significance case must be strengthened |
