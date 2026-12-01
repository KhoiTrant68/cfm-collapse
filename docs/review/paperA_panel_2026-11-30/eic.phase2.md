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
trigger: "notation or cross-references are inconsistent"

### D6: venue_fit_and_contribution
score: warn
trigger: "its framing overreaches in places"

## Review Body

Seat: Journal-Fit Reviewer, configured as an action editor for generative-model theory who has handled papers on diffusion memorisation. Review date 2026-11-30, second panel round (previous round 2026-11-24, author response dated 2026-11-25 with further changes to 2026-11-30). No venue criteria were bound for this round (criteria_binding_unavailable), so the comments below judge field-general maturity and contribution only. They make no claim about fit to a specific venue. I did not check proofs line by line. Where I mention a theorem's content, I read its statement and sketch, not its proof.

Summary. The paper asks which modifications of the exact (empirical-optimum) conditional flow-matching field can move its endpoints off a finite training set. With strictly positive priors on a common support, positive mixtures of exact fields, every fixed affine combination of two fields, and bounded nonnegative guidance schedules of bounded variation end on a training atom from almost every initial point (Thms. 5.1, 5.3). A signed combination of three fields, namely the conjunction of compositional generation, gives the midpoint of two atoms positive probability above w_c = 1/sinh^2 B (Thm. 5.4). A spectral criterion on a signed posterior covariance classifies hyperbolic profiles in any dimension (Thm. 5.5). At a two-atom tie, a blend requires subtracting a field with intermediate restricted log-odds (Prop. 5.6). Experiments confirm the exact-field statements numerically and show that standard learned velocity networks miss the blend unless given an input centred at the known tie.

Central claims within the stated scope. Read as statements about the exact field with strictly positive priors, the headline claims match the theorem statements I checked: Thm. 5.1(c), Thm. 5.3(a) and (c), Thm. 5.4(a) and (b), Thm. 5.5(a) to (d), and Prop. 5.6(a) to (c). Each carries the positivity hypothesis, and Section 5.1 now states plainly that under hard conditioning a two-field average already blends. The two-versus-three counting is a slightly loose summary, because a positive mixture of any number of fields also stays on the atoms. The precise rule is about signed combinations, as Section 5.5 and Prop. 5.6 make clear, and the Figure 6 legend states it correctly. The parts of the abstract and contribution list that promise more than is proved fall into two groups. Some concern learned networks (W1, W3). The others drop qualifiers on the spectral test (W2). None of these is a defect in a theorem. All can be fixed by narrowing the wording.

Originality and significance. The two-field atomicity results are partly deducible from prior work, and the authors say so: the fixed-strength case follows from Jiang & Ma (2026) with Liu & Zuazua (2026) (Appendix B.1), and the single field from Wan et al. (2025). The new content is the extension to arbitrary mixtures and to schedules of bounded variation, and above all the composition results: the explicit threshold, the spectral classification and the sign rule. Related work now states this delta in the main text (S4 below). The composition results are a clean and, as far as I know, new answer to a sharply posed question about compositional sampling. Their significance for practice is limited by the authors' own evidence that trained networks do not reach the exact field. The paper reports this honestly, and the remaining question for the field is whether trained compositional samplers produce such blends. As a theory contribution on exact-field memorisation, the work is mature.

Main text and appendix. The 20-page main text can be read on its own. Section 3 fixes the setting, Tables 1 and 2 map every intervention to its result and proof route, every theorem is stated in full with a proof sketch, and Limitations is specific. The appendix runs to about 50 pages: roughly 7 for Section 4, 28 for the Section 5 proofs including the comparison table with prior convergence theorems, about 5 for Prop. 6.1 and endpoint noise, and 12 for numerical protocols and tables. That length is justified by content: it holds proofs, the B.1 comparison and protocols, not load-bearing definitions. Two exceptions are noted in W5. One figure carries stale theorem numbers from an earlier numbering (W4), and Section 5 is dense going for readers outside dynamical systems.

Direction of changes since the 2026-11-24 round. Mostly right. The abstract is shorter. The contribution list is cut from six items to four, with composition and the sign rule now central, which is the restructuring the previous round suggested. The practice paragraph opens by scoping every statement to the exact field and puts the trained-network departures next to it. The leakage paragraph adds the reconstruction argument 2z − a_i. The threat model for record ranking names who holds the labels. The delta over Liu & Zuazua (2026) and Jiang & Ma (2026) has moved into Section 2. Three qualifiers that the 2026-11-25 response reported as added did not survive the later rewrite, however. The hyperbolicity qualifier on the spectral test is gone from the abstract and contribution 2 (W2). Contribution 4 is titled "Learned fields" again rather than presented as a diagnostic (W3). The hedge on the "closer fit" inference has become an unhedged causal claim about trained networks in one practice bullet (W1). These are regressions in wording, not in substance, but they are exactly the over-promising the previous round asked to remove.

### S1: Explicit scope statement and specific Limitations
The Limitations section separates theory scope, numerics and learned networks. It says what is not covered: hard-conditioning conjunctions, nonhyperbolic profiles, sufficiency at ties of three or more atoms, and only 10 of 27 higher-dimensional learned runs finished. It also states that the theorems do not describe trained networks.
**Evidence Anchor**: text: §8 Limitations, Learned networks "do not say that a trained network implements"

### S2: Results map that lets the main text stand alone
Table 1 lists each intervention with its endpoint support and the result that proves it. Table 2 shows how the shared two-step template (S1)/(S2) is verified for each intervention and where it fails for composition. Together they give a reader the whole result structure without opening the appendix.
**Evidence Anchor**: table: Table 1 — one row per intervention with endpoint support and result reference; Table 2 — template steps per theorem

### S3: A new, sharp boundary result for compositional sampling
The conjunction threshold w_c = 1/sinh^2 B, the spectral criterion and the intermediate-field sign rule answer a question that the composition literature cited in §2 does not ask: where composition ends on the exact empirical field. The robustness statement (Thm. 5.4(c)) shows the effect is not an artefact of symmetry.
**Evidence Anchor**: equation: Eq. (15) — w_c = 1/sinh^2 B, the threshold of Theorem 5.4

### S4: Honest positioning against the closest convergence theorems
Section 2 now says in the main text that fixed-strength atomicity follows from Jiang & Ma (2026) combined with Liu & Zuazua (2026), and limits the paper's own claim to arbitrary mixtures, schedules and three-field composition. Appendix B.1 and Table 8 give the details.
**Evidence Anchor**: text: §2 Convergence of the flow "Combined with the pathwise convergence of Liu & Zuazua (2026)"

### S5: Practice paragraph scoped to the exact field
The revision puts the scope statement and the trained-network departures (CIFAR-10 slope, off-support fractions) at the head of the practice paragraph, as the previous round required.
**Evidence Anchor**: text: §1 What this means in practice "Every statement below concerns the exact"

### W1: Unproved causal claim about trained networks in the practice paragraph
**Problem**: The first practice bullet says that the reduction of copying that Somepalli et al. (2023a) observe in trained networks "comes from the error of the learned field, not from the knob". The paper proves only that under the exact field these knobs reweight the atoms. It does not show that a trained network's reduced copying is caused by its approximation error. Its own CIFAR-10 networks do not follow the exact reference, for reasons the paper says it does not identify. The introduction phrases the same point correctly as a possibility ("may disappear with a closer fit"). The bullet restates it as fact, and so contradicts the sentence that opens the same paragraph ("Every statement below concerns the exact field, not a trained model").
**Evidence Anchor**: text: §1 What this means in practice, first bullet "examples, so a reduction of copying in trained networks (Somepalli et al., 2023a) comes from the error"
**Why it matters**: This is the paper's most quotable practical claim, and the one a practitioner audience would take away. It attributes a cause in trained text-to-image models that no theorem or experiment in the paper tests. The previous round asked for exactly this inference to be labelled as a hypothesis (S7), and the 2026-11-25 response reported it done. The later rewrite undid that.
**Suggestion**: Restore the hedge, for example: "so under the exact field these knobs cannot explain a reduction of copying; the exact field suggests that such reductions in trained networks come from the error of the learned field, which we do not test." Alternatively, test it on the existing checkpoints by plotting copying against training length.
**Severity**: Major
**Confidence**: 4 — reading of the claim against the paper's own scope statement and evidence

### W2: Spectral criterion promised without its hypotheses in the abstract and contributions
**Problem**: Contribution 2 says that a spectral test "decides this in any dimension". The abstract says it "classifies such blends in any dimension". Theorem 5.5(c) decides positive probability only when every profile is hyperbolic and the proper-face condition holds. Parts (a) and (b) classify only hyperbolic profiles, and the Limitations section says the excluded cases are not shown to be harmless. Similarly, the abstract's "above an explicit threshold" is explicit, as 1/sinh^2 B, only for the symmetric two-atom case. In general it is the matrix threshold of Thm. 5.5(d), under a common-equilibrium assumption.
**Evidence Anchor**: text: §1 Contributions, item 2 "a spectral test decides this in any dimension"
**Why it matters**: Abstract and contributions are where readers form their view of what is proved. The previous round requested the hyperbolicity qualifier (S4), and the 2026-11-25 response reported it added to both places. It is now missing from both.
**Suggestion**: Add "at hyperbolic profiles (generic in the priors)" to the abstract and contribution 2, and say "an explicit threshold in symmetric configurations".
**Severity**: Minor
**Confidence**: 4 — comparison of abstract and contribution wording with the statement of Theorem 5.5

### W3: "Learned fields" contribution frames Proposition 6.1 as a statement about blends
**Problem**: Contribution 4 says that a network with integrable Lipschitz bounds "puts no mass on a blend". Proposition 6.1(a) says that such a network's endpoint law has no atom at all. It therefore also puts no mass on any single training example. The bound is a property of regular flows, not something specific to blends. Read next to the claim that exact fields return training records, the contribution suggests that regular networks avoid blends but not replication, which the proposition does not say. The previous round asked for this contribution to be titled and scoped as a diagnostic (R7), and the 2026-11-25 response did so. The heading has now reverted to "Learned fields".
**Evidence Anchor**: text: §1 Contributions, item 4 "A network with integrable Lipschitz bounds puts no mass on a blend"
**Why it matters**: My configuration card asks particularly whether the front matter promises more about learned networks than is proved. Here the learned-network evidence is d ≤ 2 for the reliable reproduction, with a tie location supplied in advance. Framing it as a general contribution about learned fields overstates it.
**Suggestion**: State Prop. 6.1(a) as "no atom of any kind, neither a training example nor a blend", retitle the item "A diagnostic for learned fields", and keep the scale and the supplied-tie qualifier in that sentence.
**Severity**: Minor
**Confidence**: 4 — reading of Proposition 6.1 against contribution 4

### W4: Figure 6 cites theorem numbers that do not exist in this version
**Problem**: The right column of Figure 6(a) attributes the zero-probability rows to "Thm 4.4", "Cor 5.5", "Prop 5.4, Thm 5.6", "Cor 5.7", "Prop 5.13(b)" and "Thm 5.8(b)". The current numbering has Fact 4.1, Theorem 4.2, Theorems 5.1, 5.3, 5.4, 5.5 and Proposition 5.6. No Corollary 5.5, Theorem 5.8 or Proposition 5.13 exists. The labels are baked into the figure file, so the LaTeX cross-references did not update them.
**Evidence Anchor**: figure: Figure 6(a), right column — theorem labels "Thm 4.4", "Cor 5.5", "Prop 5.13(b)", "Thm 5.8(b)"
**Why it matters**: Figure 6 is the visual summary of the sign rule, and its caption says that "the cited theorem forces zero" for these rows. A reader who follows a citation finds nothing.
**Suggestion**: Regenerate the figure with the current numbers, or replace the labels with symbolic references that the build updates.
**Severity**: Minor
**Confidence**: 5 — direct comparison of figure text with the numbered results in the main text

### W5: Practical claims in the main text rest on appendix-only results
**Problem**: Two claims that the main text uses for practice are stated and proved only in the appendix. The first is the label-bottleneck result: a network that sees a coarse label uses the field of the conditional prior (Proposition B.5, cited in the introduction and in §5.3). The second is the endpoint-noise result with its ρ/√M recovery rate (Proposition D.1, cited in Table 1 and the practice paragraph). A reader of the main text cannot see their hypotheses.
**Evidence Anchor**: text: §1 What this means in practice "Moving the support needs a mechanism such as endpoint noise"
**Why it matters**: These results support the practical reading of the paper, where it says which mechanisms do move the support. The main text stands alone for the theorems but not for these two claims.
**Suggestion**: Give a one-sentence informal statement of Prop. B.5 and Prop. D.1, with their hypotheses, at first use in the main text.
**Severity**: Minor
**Confidence**: 4 — check of main-text citations against where each result is stated

### W6: Practical guidance strengths compared with an exact-field threshold derived for label priors
**Problem**: The practice paragraph says that the conjunction threshold is exponentially small in B, "so guidance strengths used in practice exceed it". The threshold is derived for exact fields whose priors come from Gaussian label noise on a finite set. In practical samplers the conditions are text prompts whose effective restricted log-odds B are not defined or measured in the paper. The comparison is suggestive but not established.
**Evidence Anchor**: text: §1 What this means in practice, third bullet "so guidance strengths used in practice exceed it"
**Why it matters**: The sentence encourages readers to infer that practical compositional samplers sit in the blending regime. The conclusion is more careful and says that this is open.
**Suggestion**: Write "for well-separated conditions, w_c is far below the guidance strengths common in practice; whether trained samplers realise the blend is open".
**Severity**: Minor
**Confidence**: 3 — editorial judgement of inference strength; not a check of practical B values

### Questions for Authors
1. Is the Somepalli et al. (2023a) attribution in the first practice bullet intended as a claim or as a hypothesis? If a claim, what evidence in the paper supports it for trained networks?
2. Can the abstract keep its length while adding the hyperbolicity qualifier and "symmetric" to the explicit-threshold clause?
3. After the restructuring from six contributions to four, which items of the 2026-11-25 revision response were deliberately reverted, and why?

### Minor issues (non-findings)
- §1 Organisation: "All proofs are in the appendices", but §5.5 proves the "opposing preferences" example via Descartes' rule in the main text.
- Figure 6(a) and Figure 4 axis labels show replaced glyphs in the extracted text (for example "¡" for minus). Check that the PDF fonts are embedded correctly.
- Table 1's layout extracts poorly. Confirm that the result column aligns with its row in the PDF.
