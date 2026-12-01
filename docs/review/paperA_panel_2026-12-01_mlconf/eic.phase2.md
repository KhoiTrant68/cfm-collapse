# Journal-Fit Review Card (eic)

Reviewer identity: Journal-Fit Reviewer. Area chair for top ML conferences, probabilistic methods and generative-model theory; has handled papers on diffusion memorisation and the closed-form (empirical-optimal) score. Blind spot declared: I did not check correctness inside the long appendix proofs; that belongs to the methodology and domain seats.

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
trigger: "the main-text and appendix split needs substantial rework to fit a conference format"

### D6: venue_fit_and_contribution
score: block
trigger: "its size requires a restructuring before it fits the targeted venue type"
block_class: repairable

## Review Body

### Summary assessment

The paper asks a sharp, well-posed question: which sampler-side and training-side interventions can move the endpoints of the exact (empirical-optimal) conditional flow-matching field off a finite training set? With strictly positive priors on a common finite support (the label-noise regime h > 0), it shows that positive field mixtures, label averaging, guidance with any fixed or bounded nonnegative BV schedule, and every fixed affine combination of two exact fields end on a training atom from almost every initial point (Thms 5.1, 5.3). It then shows that a signed combination of three fields, the conjunction of compositional generation, can put positive probability on the midpoint of two atoms above an explicit, exponentially small threshold w_c = 1/sinh^2 B (Thm 5.4), gives a spectral criterion in any dimension at hyperbolic profiles (Thm 5.5), and a sign rule: at a two-atom tie, a blend needs a subtracted field with intermediate restricted log-odds (Prop 5.6). Experiments confirm the exact-field statements numerically and find that standard trained velocity networks do not reproduce the blends.

From the chair, the core mathematical contribution is real and, as far as I can judge without verifying the proofs, original on its composition side. The question is whether it is a top-ML-conference paper in its present form and whether its headline lands with ML readers. My answer is: not in this form, but a conference paper exists inside it. The manuscript is a 20-page TMLR main text with a 50-page appendix and two partially separate stories; the two-field "only reweights" half overlaps heavily with 2026 work whose delta is placed on page 5 and in Appendix B.1 rather than in the front matter; and the headline "two fields only reweight, three can blend" holds only in a regime (identifying labels, strictly positive priors on a common support) that does not cover the most common practitioner setting, while under hard conditioning two fields already blend. These are repairable, so the D6 block is repairable, not fatal.

### Will the headline surprise ML readers?

Partly. The three-field result is the part an ICLR/NeurIPS reader would remember: "classifier-free guidance on one condition can never leave the training set under the exact field, but the AND of two conditions can produce the midpoint of two training images, and at a threshold that every practical guidance scale exceeds." The sign rule (Table 3) is a crisp, quotable corollary. The two-field half, by contrast, will read as expected (memorisation of the exact field is well established, and the paper itself shows fixed-w atomicity follows from Jiang & Ma 2026 plus Liu & Zuazua 2026). And the "two vs three" framing is fragile: at h = 0 an average of two hard-conditioning fields sends every source to a weighted average of atoms (Eq. 12), so ML readers who think of conditioning as hard labels will see two-field blending as the default, not the exception. The headline should be "composition, not guidance, is what moves the exact field off the data", with the positive-prior hypothesis stated in the first sentence where it is used.

### What a 9-page version must keep

My recommendation for the cut, from the chair's perspective:

1. Keep in the main text: Table 1 (the endpoint map), a condensed Theorem 5.1 + 5.3 stated as one "no-blend" theorem with the explicit delta (arbitrary mixing measures; BV schedules; any two fields) versus Jiang & Ma / Liu & Zuazua; Theorem 5.4 with Figure 3 and Figure 4(a); Proposition 5.6 with Table 3 (the sign rule is the most practitioner-legible result); Theorem 5.5(a),(b) as a statement with Figure 5, with (c),(d) and Remark B.6 in the appendix; Proposition 6.1(a) as one sentence; Table 4 as the learned-network check.
2. Move out: the label-noise endpoint law and W2 floor (Thm 4.2) become a one-paragraph Fact, since part (a) is credited to Wan et al. and Baptista et al.; the CIFAR variance-slope comparison and the off-support CIFAR fractions (Tables 9 to 11) are a different story about trained networks and the label-noise reference and should go to the appendix or a separate paper; Example 5.2, the label-averaging part (d), endpoint noise (Prop D.1), Proposition 6.1(b), and the spectral configurations table can all live in the appendix.
3. After this cut the paper stands: one question, one negative theorem, one positive theorem with a threshold, one rule, one diagnostic experiment. Without the cut it is a journal paper; TMLR or JMLR is also a natural home if the authors prefer to keep the full scope.

### Strengths

### S1: A single endpoint map that organises the whole contribution
Table 1 lists every intervention with its endpoint support and the result that proves it, and Table 2 shows all results share one two-step template. For an area chair this is exactly the device that makes a long theory paper reviewable and that should survive into a short version.
**Evidence Anchor**: table: Table 1, rows "Guidance w ≥ 0" through "Three or more fields at a two-atom tie"

### S2: A crisp, practitioner-legible sign rule
Proposition 5.6 and Table 3 turn the theory into a rule a practitioner can apply to a recipe (guidance, negative prompt by substitution, conjunction, positive plus negative prompt): a blend at a two-atom tie needs a subtracted intermediate field. This is the most portable result for an ML audience.
**Evidence Anchor**: table: Table 3, column "Blend of a and b?"

### S3: An explicit, exponentially small threshold gives the result practical bite
The conjunction threshold w_c = 1/sinh^2 B, approximately 4e^{-2B}, implies that guidance strengths used in practice exceed it, so the existence result is not confined to an exotic parameter corner of the exact field.
**Evidence Anchor**: equation: Eq. (15), the threshold w_c = 1/sinh^2 B

### S4: Honest scoping of exact field versus trained model
The paper repeatedly and correctly separates statements about the exact field from trained networks, and reports negative learned results (d = 8, 32) rather than hiding them. This candour is a strength for a venue whose readers will otherwise over-read the practical claims.
**Evidence Anchor**: text: Section 1, "What this means in practice. Every statement below concerns the exact ﬁeld, not a trained model."

### S5: Reproducibility mapping from every number to a script
The reproducibility statement maps each figure and table to a named script in the supplement.
**Evidence Anchor**: text: Reproducibility statement, "All numbers are produced by code in the supplementary material"

### Weaknesses

### W1: The manuscript is a journal paper in scope and needs restructuring to be a conference paper
**Problem**: The main text runs to page 20 of a TMLR layout, references to page 24, and the appendix to page 75, with roughly two dozen proved statements and a proof roadmap table. The main text carries two partially independent stories (the label-noise reference and its comparison with trained networks; the intervention and composition theory). A 9-page conference main text cannot hold both, and the current main text does not indicate which is the paper.
**Evidence Anchor**: text: Appendix organisation, "Table 7 shows where each result is proved and what it uses"
**Why it matters**: At ICLR/ICML/NeurIPS a reviewer reads nine pages; whatever does not fit is effectively unreviewed. In the current form the composition result, which is the novel part, does not appear until page 10.
**Suggestion**: Adopt the cut described above: lead with the composition result and the sign rule, compress the no-blend half into one theorem with an explicit delta, and move the label-noise/CIFAR variance thread out. Alternatively, keep the full scope and target TMLR or JMLR.
**Severity**: Major
**Confidence**: 5 — core competence: area-chair judgement of conference fit and page budgets

### W2: The delta of the two-field "only reweights" half over 2026 work is not in the front matter
**Problem**: Contribution 1 claims that guidance schedules and fixed combinations of two fields end on an atom almost surely, without saying in the introduction that the fixed-strength case already follows from Jiang & Ma (2026) and Liu & Zuazua (2026), as Section 2 and Appendix B.1 concede, or that Azangulov et al. (2026) prove the stochastic-sampler analogue. Cao et al. (2026), on robustness of support under guidance, is cited only in the appendix. The new part of this half (arbitrary mixing measures, bounded nonnegative BV schedules including jumps, any two positive-prior fields, a direct trajectory argument) is stated only at the end of Section 2.
**Evidence Anchor**: text: Section 2, "Combined with the pathwise convergence of Liu & Zuazua (2026), it gives atomic endpoints for almost every initial point at ﬁxed guidance strength"
**Why it matters**: An area chair who knows the closed-form-score line will read Contribution 1 as overclaiming, which colours the whole review. Conference reviewers judge novelty from the first two pages.
**Suggestion**: Rewrite Contribution 1 to state what is new relative to Jiang & Ma, Liu & Zuazua, Azangulov et al. and Cao et al. in one sentence each, and move the Cao et al. comparison into Section 2. Make Contributions 2 and 3 (composition, sign rule) the lead.
**Severity**: Major
**Confidence**: 4 — core competence in the closed-form score literature; I did not independently verify the cited 2026 preprints' theorem statements

### W3: The "two fields reweight, three fields blend" headline depends on a regime that excludes the common practitioner setting
**Problem**: The headline requires identifying labels and strictly positive priors on a common support (label noise h > 0). Under hard conditioning, averaging two fields already blends every source, and the conjunction under hard conditioning is not analysed. Standard class-conditional and text-conditional guidance, where many examples share a condition and the conditional prior is supported on a subset, is outside the theorems ("Mixtures with different supports ... are not covered"). The paper does not say how its regime maps onto classifier-free guidance with a null token and shared class labels, which is how most ML readers will instantiate "guidance" and "composition".
**Evidence Anchor**: text: Section 5.1, "Under hard conditioning, an average of two ﬁelds therefore already blends."
**Why it matters**: The surprising headline (two fields cannot blend, three can) inverts in the regime most readers have in mind, where two hard fields already blend. Without a mapping, the significance argument for practitioners and auditors is weaker than the introduction suggests.
**Suggestion**: State the regime in the abstract's first sentence of results and in the headline; add a short paragraph (or a row in Table 1) on shared-label class conditioning and on how the positive-prior regime arises in practice (label noise, conditioning augmentation, soft or noisy prompts); make explicit that the claim is "with positive priors, sign structure, not number of queries alone, decides blending", which survives in both regimes.
**Severity**: Major
**Confidence**: 4 — core competence: guidance and composition practice; regime mapping judged from the paper's own statements

### W4: The practical significance stops at the exact field, and trained networks do not reach the blends
**Problem**: Standard trained velocity networks miss the blend at every guidance strength; a network reproduces it only with an input coordinate centred at a tie known in advance, and in d = 8 and d = 32 none does. The trained image networks do not follow the label-noise reference either. The practice bullets are therefore about a field no deployed model implements.
**Evidence Anchor**: text: Abstract, "standard velocity networks miss these blends, and a network reproduces one only"
**Why it matters**: For an ML audience the exact field matters as the target of training; when trained networks do not reach it on either the reference or the blend, readers will ask what the result predicts about real samplers. The paper's honest answer ("an audit of a trained sampler has to measure it") is correct but leaves significance resting on the exact-field theory alone.
**Suggestion**: Frame the result explicitly as a theory of the target: what a perfectly fit sampler would do, and hence what memorisation mitigations cannot rely on. Give the auditing implication (the sign rule tells an auditor which composite recipes to test for blends) a concrete form, and say briefly why trained networks miss an O(ε^2) layer (Section 6 already has the ingredient).
**Severity**: Major
**Confidence**: 4 — core competence in memorisation of trained diffusion and flow models

### W5: The label-noise / CIFAR variance thread dilutes the headline
**Problem**: Section 4's W2 floor and the Section 7 comparison of generated and reference variance on CIFAR-10 inpainting are a separate question (does a trained network follow the label-noise reference?) with a negative and unexplained answer. It takes main-text space from the composition result.
**Evidence Anchor**: text: Section 7, "Networks retrained on three draws of the training set give slopes from 0.32 to 0.43 at h = 4"
**Why it matters**: In a 9-page version it would compete with Theorems 5.4 and 5.5 for space while not supporting them.
**Suggestion**: Move it to the appendix or a companion paper; keep Theorem 4.2 as a short Fact used by Section 5.
**Severity**: Minor
**Confidence**: 4 — area-chair judgement of narrative focus

### W6: The main text leans on appendix objects for its own claims
**Problem**: Main-text claims cite appendix tables, algorithms and remarks for their evidence or hypotheses (Tables 7, 9, 13 to 17, Algorithm 1, Remark B.6, Proposition B.5). After a cut to nine pages this dependence will grow.
**Evidence Anchor**: text: Section 7, "Table 13 in Appendix E.2"
**Why it matters**: Conference reviewers are not obliged to read the appendix; claims whose support is only there are read as unsupported.
**Suggestion**: For each retained theorem, keep its hypothesis-checking remark and one supporting table in the main text; cite the appendix only for proofs and protocols.
**Severity**: Minor
**Confidence**: 4 — area-chair judgement

### W7: The general-dimension positive result rests on symmetric configurations
**Problem**: Theorem 5.4 is a one-dimensional two-atom construction; Theorem 5.5(d) needs a common equilibrium of the averaged and unconditional restricted means, which the text says holds in symmetric configurations. The headline "three fields can blend" is an existence result; how often composition blends in generic data geometries is left open.
**Evidence Anchor**: text: Section 5.4, "in symmetric conﬁgurations, such as a regular simplex with one conditional prior favouring each vertex"
**Why it matters**: ML readers will ask whether blending is generic or a symmetric curiosity; the CIFAR-pair exact-field check helps but is in the appendix.
**Suggestion**: Bring the CIFAR-pair exact-field result (positive midpoint fraction for all 20 pairs at 2w_c) into the main text as the evidence of genericity, and state the existence character of the result in the contribution list.
**Severity**: Minor
**Confidence**: 3 — judged from statements; I did not check the proofs

### W8: Dense opening figures and hedged prose slow the first two pages
**Problem**: Figures 1 and 2 both act as overview figures, with many panels and notation (v_p, v_unc, w_c, pixel basins, CIFAR pair) before the reader has the setup. Sentences in the introduction carry many qualifiers in sequence.
**Evidence Anchor**: figure: Figure 1 and Figure 2, panels (a) to (e) and (a) to (d)
**Why it matters**: The first two pages decide a conference review.
**Suggestion**: Keep one overview figure (Figure 1 panels (c) to (e) are the story) and move Figure 2 to Section 7; shorten the first two paragraphs of the introduction.
**Severity**: Minor
**Confidence**: 4 — area-chair judgement of presentation

### Questions for authors

1. In one sentence each, what does Theorem 5.3 prove that Jiang & Ma (2026) with Liu & Zuazua (2026), Azangulov et al. (2026) and Cao et al. (2026) do not?
2. How does the positive-prior regime map onto classifier-free guidance with shared class labels and a null-token unconditional field? Does the sign rule have an analogue there?
3. Which 9-page structure do you intend, and which of the two threads (composition theory vs label-noise reference in trained networks) is the paper?
4. Is there evidence, even in the exact field on real data beyond CIFAR pairs, that composition blends are generic rather than limited to symmetric ties?

### Overall signal

Original and interesting core result (composition and the sign rule), carefully scoped, but in its present form a journal-length manuscript whose two-field half needs an explicit delta and whose headline needs its regime stated where ML readers will see it. Repairable; with the cut above it is a credible conference submission in the generative-model theory track.
