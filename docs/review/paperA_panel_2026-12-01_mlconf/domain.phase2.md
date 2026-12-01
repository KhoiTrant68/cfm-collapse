contract_role: domain
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "Relevant recent work is missing or only partly positioned, novelty wording is broader than the evidence against prior work supports"

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Reviewer Identity
Peer Reviewer 2 (Domain). Researcher in diffusion and flow-matching generalisation versus memorisation and in compositional generation: classifier-free guidance theory, product-of-experts composition, and the 2024-2026 locality and creativity accounts. Proof details are a blind spot of this seat; I take the theorems as stated and judge their placement in the literature.

### Overall Recommendation
Major Revision (seat view only; the panel decision belongs to the synthesiser).

### Confidence Score
4. Confidence is an uncertainty and scope disclosure only.

### Calibration Status
`NOT_CALIBRATED`

### Criterion-Bound Judgements
| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D2 domain_accuracy | contract D2 (no venue criteria bound: criteria_binding_unavailable) | PARTLY_MEETS | W1, W2, W4 anchors | Prior work is described accurately where cited, and I found no misreported result. But the key contrast with product-of-experts targets is missing, locality and closed-form smoothing work is cited only in passing, and contribution 1 is largely derivable from cited 2026 work. | I could not check the 2026 preprints the paper cites against their text; descriptions taken at face value. | yes: drives the warn on D2 |

### Summary Assessment
The paper asks which interventions on the exact conditional flow-matching field (label noise, field mixtures, guidance and schedules, two-field affine combinations, and the conjunction of compositional generation) can move its endpoints off a finite training set. Its domain contribution is clearest in Sections 5.3-5.5: with strictly positive priors, two-field combinations end on atoms almost surely, but the conjunction, a signed three-field combination, gives a midpoint of two examples positive probability above an explicit threshold; a sign rule says a two-atom blend needs a subtracted field of intermediate restricted log-odds. I know of no prior result that states this for the exact empirical field. Negative-prompt practice, Liu et al. (2022) composition and Du et al. (2023) define or criticise the conjunction but do not locate its endpoints, and Liu & Zuazua (2026) obtain the midpoint only as a measure-zero exceptional path. So the headline is, as far as I can tell, new. The positioning is weaker than the result. (i) The paper never observes that the exact field of the conjunction's intended product-of-experts target is itself a single positive-prior field, which by its own Theorem 5.1 only reweights; the blend is therefore entirely a property of the score-sum approximation. (ii) Locality and creativity accounts and closed-form smoothed samplers, which already move closed-form samplers off the training set, appear only as passing citations. (iii) Contribution 1 at fixed strength follows from results the paper itself combines in Appendix B.1. (iv) Practice-facing statements cover only constant or time-only coefficients. None of these undermines a theorem; all affect how a top-ML reader judges novelty and relevance, so D2 is warn.

### S1: Honest, detailed positioning against the convergence literature
The paper states what Liu & Zuazua (2026), Jiang & Ma (2026), Azangulov et al. (2026), Wan et al. (2025) and Baptista et al. (2025) already give, including the fact that fixed-strength guidance follows by combining two of them, and tabulates assumptions and conclusions in Appendix B.1. This is unusually careful and makes the incremental part checkable.
**Evidence Anchor**: `text: Section 2, Convergence of the flow, "Our direct trajectory argument treats arbitrary probability mixtures of positive-prior"`

### S2: A sign rule that speaks to common guidance recipes
Proposition 5.6 and Table 3 turn the analysis into a statement a practitioner can read off a recipe: negative prompting by substitution and positive-plus-negative prompts with an unconditional base cannot blend at a two-atom tie, while the conjunction can. I am not aware of an earlier result of this form in guidance theory.
**Evidence Anchor**: `text: Section 5.5, "A blend of two examples thus needs a subtracted intermediate"`

### S3: Clear separation of exact-field statements from trained-model behaviour
The paper says repeatedly and early that its theorems concern the exact field, reports that its trained image networks do not follow the label-noise reference, and leaves trained compositional samplers as an open question rather than claiming them.
**Evidence Anchor**: `text: Introduction, What this means in practice, "Every statement below concerns the exact"`

### W1: The product-of-experts contrast, which would sharpen the main result, is missing
The composition paragraph of Section 2 says prior work asks whether composition samples the intended law and this paper asks where it ends. It never states what the intended law's own exact field does. With strictly positive priors on the common atom set, the product-of-experts target of a conjunction (Hinton, 2002; the target Du et al., 2023 sample by MCMC), proportional to p_a p_b / p_unc over the atoms, is again a strictly positive prior. Its exact field is a single field v_p, so by Theorem 4.2 and Theorem 5.1 it ends on training atoms almost surely. The blend of Theorems 5.4-5.5 is therefore produced entirely by the mismatch between summed scores and the score of the noised product that Du et al. (2023) identified, not by the composition target itself.
**Evidence Anchor**: `text: Section 2, Composition, "These works ask whether composition samples the intended law."`
**Why it matters**: This is the cleanest way to tell a top-ML reader why the conjunction differs from the two-field cases, and it changes the practical reading. An exact product-of-experts sampler (annealed MCMC of Du et al., or the AND operator of Skreta et al., 2025, if exact) would not blend, so the blend is a property of the score-sum sampler, not of "composing conditions" as such. As written, the abstract and Section 5.5 attribute it to composition in general.
**Suggestion**: Add a short proposition or remark that the exact product-of-experts field over positive priors only reweights, and reword "only the composition of conditions can return blends" as "only the score-sum conjunction". One related-work sentence linking the blend to the Du et al. (2023) non-product result would complete it.
**Severity**: Major
**Confidence**: 4 — core expertise in composition and guidance; the reduction follows directly from the paper's own Theorem 5.1 and Fact 4.1

### W2: Locality and creativity accounts and closed-form smoothed samplers are cited but not engaged
Kamb & Ganguli (2025) and Niedoba et al. (2025) appear once, inside a list of reasons why trained denoisers generalise. Scarvelis et al. (2025) and Chen (2026) appear only as "kernel readings". Yet each gives a closed-form or analytic modification of the empirical score that leaves the training set: patch mosaics under locality and equivariance, and interpolation under score smoothing. These bear on two claims. First, the practice bullet says moving the support needs "a mechanism such as endpoint noise", and Table 1 lists only endpoint noise, so the known support-moving closed-form mechanisms are missing from the paper's own map of interventions. Second, the paper leaves open "whether trained compositional samplers reach such blends", and the equivariant local score machine of Kamb & Ganguli is the field's existing closed-form proxy for what a convolutional network does. Applying the conjunction to it, at least on CIFAR-10, would say whether locality turns the pixelwise midpoint into a patchwise mosaic of the two records. That is directly relevant to the authors' auditing motivation.
**Evidence Anchor**: `text: Section 2, Memorisation by the empirical optimum, "generalise through inductive biases or training dynamics that keep them away from it"`
**Why it matters**: A reviewer from the generalisation literature will ask how the blend result relates to the leading 2025 explanations of creativity. The paper also already contains the CIFAR-10 pipeline needed to answer at least partly.
**Suggestion**: Add a paragraph contrasting the three routes off the training set: score smoothing (Scarvelis; Chen; Aithal et al., 2024), locality and equivariance (Kamb & Ganguli; Niedoba et al.), and signed composition (this paper). Add score smoothing as a row in Table 1, or say explicitly that it is outside scope. Optionally, run the conjunction through a local score machine on the CIFAR-10 pairs.
**Severity**: Major
**Confidence**: 4 — core expertise in locality and creativity accounts; the experiment suggestion is a judgement, not a requirement

### W3: Practice-facing claims cover only constant or time-only linear combinations
The introduction motivates the work by practitioners who use "label noise, guidance schedules or negative prompts against copying". The theorems cover fixed affine combinations and bounded nonnegative schedules of bounded variation in t. Many guidance variants used in deployed samplers are state-dependent or nonlinear in the fields: guidance rescaling (Lin et al., 2024), adaptive projected guidance (Sadat et al., 2025), dynamic negative guidance with posterior-dependent weights (Koulischer et al., 2025), and the state-dependent schedules the paper itself mentions for Azangulov et al. (2026). Table 3 calls its rows "common recipes" without saying that these variants fall outside it.
**Evidence Anchor**: `text: Introduction, "A practitioner who uses label noise, guidance schedules or negative prompts against copying"`
**Why it matters**: A reader may take "these knobs carry no guarantee" and the sign rule to cover the guidance actually in use. Neither does for state-dependent coefficients, where the argument of Theorem 5.3(c) does not apply directly.
**Suggestion**: State the coefficient class in the practice bullets and in the Table 3 caption, and name state-dependent and projected guidance as open.
**Severity**: Minor
**Confidence**: 3 — core expertise in guidance; I did not check whether the proofs extend to these variants

### W4: Contribution 1 is largely derivable from cited 2026 results, but leads the abstract
The paper itself shows that atomic endpoints for fixed-strength guidance of two positive priors on a common finite support follow from Jiang & Ma (2026) together with Liu & Zuazua (2026). By symmetry, that covers every fixed affine combination of two fields. Azangulov et al. (2026) give the stochastic counterpart, and Wan et al. (2025) give the single-field case. What is new in contribution 1 is the extension to arbitrary probability mixtures of positive-prior fields and to bounded-variation schedules, including schedules with jumps. That is a real but incremental extension. The abstract and the first contribution bullet nonetheless present "only reweight" as the first headline result.
**Evidence Anchor**: `text: Section 2, Convergence of the flow, "Combined with the pathwise convergence of Liu & Zuazua (2026), it gives atomic endpoints for almost every initial point"`
**Why it matters**: At ICLR, ICML or NeurIPS, novelty is judged from the abstract and the contributions list. A reviewer who reads Section 2 will see the first claim as known at fixed strength and may discount the paper. In a 9-page version the three-field result and the sign rule should carry the paper, and contribution 1 should be framed as the extension it is.
**Suggestion**: Reorder the abstract and contributions so that the three-field blend and the sign rule come first. State contribution 1 as "extends known fixed-strength results (Liu & Zuazua; Jiang & Ma) to mixtures and BV schedules".
**Severity**: Major
**Confidence**: 4 — based on the paper's own Appendix B.1 account; I did not independently verify the cited 2026 preprints

### W5: The positive-prior regime is not related to its hard-conditioning limit for practical conditions
Under hard conditioning, an average of two fields already blends every source (Equation 12). The threshold w_c of approximately 4 exp(-2B) vanishes as the conditions become identifying. For text prompts, the conditional laws of distinct prompts over a training set are close to disjoint, which is the large-B regime. So in practice the conjunction blend is close to the continuous extension of the trivial hard-conditioning average. The interesting content is that positivity does not remove it, whereas it does remove blending for every two-field combination. The paper states both facts but does not connect them for the reader, and it leaves the conjunction under hard conditioning unanalysed.
**Evidence Anchor**: `text: Section 5.1, "Under hard conditioning, an average of two"`
**Why it matters**: The connection explains why the result is natural, and it tells practitioners that the blend region is essentially all w above 0 for confident conditions. Leaving it implicit makes the three-field result look more surprising than it is and invites the objection that it is the hard-conditioning average in disguise.
**Suggestion**: Add two sentences after Theorem 5.4 relating w_c going to 0 as B grows to Equation 12, and add a remark on the conjunction at h = 0 if it is easy.
**Severity**: Minor
**Confidence**: 4 — follows from the paper's stated formulas

### W6: Some directly relevant work is absent or only in the appendix
Cao et al. (2026), on robustness of the distribution support under diffusion guidance, is directly about whether guidance keeps the support, yet it is cited only in Appendix B.1. Yoon et al. (2023) also appears only in the appendix. Missing entirely: high-dimensional classifier-free guidance theory from the same statistical-physics line as Biroli et al. (Pavasovic et al., 2025); analyses of negative prompts (Ban et al., 2024; Koulischer et al., 2025); compositional operators beyond Liu et al. (Garipov et al., 2023); and studies of compositional generalisation in trained diffusion models (Okawa et al., 2023; Liang et al., 2024), which bear on the open question about trained compositional samplers.
**Evidence Anchor**: `absence: Section 2 Related work — expected main-text positioning of Cao et al. (2026) and of negative-prompt and compositional-generalisation analyses; checked Section 2, Section 5.5, Section 8, reference list`
**Why it matters**: These works will be cited back by reviewers from the guidance and composition communities.
**Suggestion**: Move Cao et al. (2026) into Section 2 and add one sentence each on the negative-prompt and compositional-generalisation lines.
**Severity**: Minor
**Confidence**: 3 — I am confident the lines of work exist; exact bibliographic details in the block below should be checked

### W7: The relation of conjunction blends to mode interpolation is left open
Aithal et al. (2024) attribute interpolations between modes to the smoothness of learned scores. This paper gives an exact-field mechanism, signed composition, that also produces interpolants, at circumcentres. A domain reader will ask whether the two are distinguishable in a trained sampler: for example, whether conjunction blends sit exactly at circumcentres while smoothness interpolants spread along segments. The CIFAR-10 off-support analysis (Table 9) is close to this but is not framed that way.
**Evidence Anchor**: `text: Section 2, "who attribute them to the smoothness of learned scores rather than to the exact"`
**Why it matters**: The paper could offer a diagnostic that separates its mechanism from the known one, which would strengthen the auditing motivation.
**Suggestion**: Add a sentence in the discussion, or Section 7, on how the two mechanisms would differ in the location of off-support samples.
**Severity**: Minor
**Confidence**: 3 — interpretive

### W8: Ho et al. (2022) is described as adding noise to labels
Conditioning augmentation in Ho et al. (2022) noises the low-resolution conditioning image in a cascade, not class labels. Section 2 describes it correctly as noise on a conditioning signal, but the introduction says labels.
**Evidence Anchor**: `text: Introduction, "Training can add noise to the labels (Ho et al., 2022)"`
**Why it matters**: A small factual imprecision in the first paragraph.
**Suggestion**: Say "to the conditioning signal".
**Severity**: Minor
**Confidence**: 4 — familiar with the cited paper

### Detailed Comments

#### Literature Review
Coverage of the convergence and memorisation literature is thorough and accurately described for the works I know (Biroli et al.; Bertrand et al.; Aithal et al.; Du et al.; Bradley et al.; Kynkäänniemi et al.; Jain et al.; Chen et al.). The gaps are the product-of-experts target (W1), locality and smoothing as competing routes off the training set (W2), and guidance and composition analyses outside the memorisation literature (W6). The research-gap sentence ("we are not aware of an analysis of that question") is, as far as I know, correct for the exact empirical field.

#### Theoretical Framework
The exact empirical field is the right object for the question as posed: it is the target a trained network regresses to, and the memorisation debate is about departures from it. The paper states clearly that its results do not transfer automatically, and its own numerics show trained networks miss the blends in d up to 32 unless given the tie scale. The framework is less suited to the practice and auditing motivation. Following Kadkhodaie et al. (2024), Kamb & Ganguli (2025), Bonnaire et al. (2025) and Buchanan et al. (2025), the exact field is a good proxy only in the memorisation regime (small N, long training, duplicated data). The practice bullets would be stronger if they named that regime explicitly as the one where these statements matter.

#### Academic Argument Quality
I found no misreported prior result except W8. Terminology is precise. "Blend" is defined operationally (circumcentre of tied atoms). The privacy reading (a blend reveals a_j = 2z - a_i to a holder of a_i) is correct and useful.

#### Contribution to the Field
Genuine new content: the conjunction threshold, the spectral criterion for signed combinations, and the sign rule at two-atom ties. Incremental: contribution 1 (W4). Overclaiming risk: attributing blends to composition in general rather than to the score-sum sampler (W1), and implying coverage of practical guidance (W3). In a 9-page conference version, the paper still stands if the main text keeps Table 1, Theorems 5.3 (statement only), 5.4 and 5.5(a)-(b), Proposition 5.6 with Table 3, one paragraph each of exact and learned numerics, and a compressed related-work section that keeps the Liu & Zuazua / Jiang & Ma / Azangulov positioning and the Du et al. / product-of-experts contrast. Label-noise moments, endpoint noise and the CIFAR-10 variance study can move to the appendix without loss to the domain argument.

### Missing Key References
- Hinton (2002), product of experts: the target the conjunction approximates (W1).
- Pavasovic et al. (2025), high-dimensional theory of classifier-free guidance (W6).
- Ban et al. (2024) and Koulischer et al. (2025), on negative prompts and dynamic negative guidance (W3, W6).
- Lin et al. (2024), guidance rescaling, and Sadat et al. (2025), adaptive projected guidance: nonlinear guidance in practical use (W3).
- Garipov et al. (2023), compositional sculpting: composition operators via guidance (W6).
- Okawa et al. (2023) and Liang et al. (2024), on compositional generalisation in trained diffusion models (W6).
- Search lead [UNVERIFIED]: recent work arguing that locality in trained image diffusion models emerges from data statistics (2025), relevant to W2.

~~~yaml suggested-references
- title: "Training products of experts by minimizing contrastive divergence"
  authors: ["Hinton, G. E."]
  year: "2002"
  doi: "10.1162/089976602760128018"
  arxiv_id: null
- title: "Understanding Classifier-Free Guidance: High-Dimensional Theory and Non-Linear Generalizations"
  authors: ["Pavasovic, K. L."]
  year: "2025"
  doi: null
  arxiv_id: null
- title: "Understanding the Impact of Negative Prompts: When and How Do They Take Effect?"
  authors: ["Ban, Y."]
  year: "2024"
  doi: null
  arxiv_id: null
- title: "Dynamic Negative Guidance of Diffusion Models"
  authors: ["Koulischer, F."]
  year: "2025"
  doi: null
  arxiv_id: null
- title: "Common Diffusion Noise Schedules and Sample Steps are Flawed"
  authors: ["Lin, S."]
  year: "2024"
  doi: null
  arxiv_id: null
- title: "Eliminating Oversaturation and Artifacts of High Guidance Scales in Diffusion Models"
  authors: ["Sadat, S."]
  year: "2025"
  doi: null
  arxiv_id: null
- title: "Compositional Sculpting of Iterative Generative Processes"
  authors: ["Garipov, T."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "Compositional Abilities Emerge Multiplicatively: Exploring Diffusion Models on a Synthetic Task"
  authors: ["Okawa, M."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "How Diffusion Models Learn to Factorize and Compose"
  authors: ["Liang, Q."]
  year: "2024"
  doi: null
  arxiv_id: null
~~~

### Questions for Authors
1. Do you agree that the exact field of the product-of-experts target over positive priors only reweights, so that the blend is specific to the score-sum conjunction? If so, would an exact product sampler (Du et al., 2023) avoid it?
2. What does the conjunction do under the equivariant local score machine of Kamb & Ganguli (2025) on your CIFAR-10 pairs: a pixelwise midpoint, a patch mosaic of the two records, or neither?
3. Does Theorem 5.3(c) extend to state-dependent bounded coefficients such as dynamic negative guidance, or is that open?
4. For text-conditioned samplers, where conditions are close to identifying, is there anything beyond the hard-conditioning average (Equation 12) that the positive-prior analysis adds in practice?

### Minor Issues
- Section 2 is dense, with two to four citations per sentence. For a 9-page version, group the related work by question (convergence, guidance, composition, routes off the training set) rather than by citation.
- Several 2026 references are cited by version and date (Liu & Zuazua; Jiang & Ma; Cai et al.). Keep this, since some results are version-specific, but check the versions again at camera-ready.
