contract_role: perspective

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: warn
trigger: "some are stated without their limits nearby, rely on undefined threat-model terms"

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Perspective Review Report (Peer Reviewer 3)

**Reviewer identity.** A researcher in machine-learning privacy and security (training-data extraction and membership inference against diffusion models, memorisation auditing, differential privacy for generative models), with hands-on use of negative-prompt and multi-prompt pipelines in deployed text-to-image systems. I read the paper as a threat-model and audit document, not as a theory of flows. I do not judge the proofs or the numerical integration, and I may be biased towards wanting attack or audit experiments that lie outside a theory paper's scope; I flag such requests as optional.

**Seat recommendation (D4 perspective only, not an editorial decision).** Minor revision on the cross-disciplinary axis. **Confidence:** 4 (core expertise for the privacy framing; I accept the theorems as stated). **Calibration status:** `NOT_CALIBRATED`.

**Criterion-bound judgement.**

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D4 cross_disciplinary_relevance | sprint contract reviewer_full/v2 | PARTLY_MEETS | §1 practice paragraph; Broader Impact; App. A.1, A.2, A.4 (see S1-S5, W1-W8) | The privacy claims are mostly hedged and the exact-field scope is stated in the abstract, Section 1 and the Broader Impact. Several practitioner-facing sentences still carry no limits where they appear, and the threat-model terms are left undefined. | I do not judge whether the theorems are correct | yes: it sets the D4 warn |

**Summary assessment.** For a privacy reader the paper makes one clear, useful point: in the idealised (exact, finite-N) conditional flow, label noise, label averaging, negative guidance, fixed or bounded guidance schedules, and every two-field combination (which includes the deployed negative-prompt-by-substitution recipe) only reweight the training records. So none of these knobs can be credited with a guarantee against replication. The one route off the records is a signed three-field "conjunction", and it lands on blends of records rather than on fresh content. The authors are unusually careful to say that their trained networks follow neither the label-noise reference at image scale nor the blend basins unless they are told where the tie is. They also say they offer no attack or defence. That calibration is the main strength from my angle. The remaining problems are local. (i) Several practitioner-facing sentences (the composition-threshold dual-use sentence, "record computable from the labels", the rho/sqrt(M) recovery rate, and a_j = 2z - a_i) state a privacy consequence without its conditions nearby. (ii) The actors ("auditor", "adversary", "model owner") and the adversary's prior knowledge are never defined. (iii) The mapping of the sign rule onto negative prompts as practitioners actually use them is thinner than the contribution list implies. (iv) The one privacy-relevant observation about trained models, that 13-37% of off-support CIFAR samples lie near the convex hull of training images, is left unassessed for leakage. Operationally, an auditor or attacker of a deployed system gains little from the paper: it gives an exact-field null hypothesis and a warning, not a procedure. The text should say so plainly rather than leave readers to infer it.

### S1: The exact-field scope is stated in the abstract and repeated at every practice claim
The abstract, Section 1, Section 7 and the Broader Impact each restate that the results concern the exact field and that trained networks do not follow it. A privacy reader skimming only the abstract is warned.
**Evidence Anchor**: text: Abstract, lines 020-021 "standard velocity networks miss"

### S2: It shows that observed mitigation of copying cannot be credited to the training target
The paper notes that label noise and related knobs only reweight records under the exact field. Reported reductions in copying under randomised conditioning must therefore come from the learned network's inductive bias, not from the objective. This matters for privacy auditing: mitigations validated on one model need not transfer, and they must be measured, not argued from the loss.
**Evidence Anchor**: text: App. A.1, line 752 "so the exact field does not explain the reduction of"

### S3: It is candid that endpoint noise is not a privacy mechanism
The endpoint-noise result is presented as moving the support without hiding the record, and formal protection is attributed to private training, not to any knob the paper studies.
**Evidence Anchor**: text: App. A.1, line 755 "formal guarantees come from private training"

### S4: The sign-rule table speaks the practitioner's language
Table 6 maps the abstract sign rule onto named recipes: guidance, negative prompt by substitution, positive plus negative prompt, conjunction, and a generic negative prompt with B = 0 that "changes nothing at this tie". This is the most directly usable artefact for someone building multi-prompt pipelines.
**Evidence Anchor**: table: Table 6 (App. A.3), sign rule of Proposition 5.5 for common recipes

### S5: The work explicitly disclaims being an attack or a defence
**Evidence Anchor**: text: App. A.2, line 913 "are not an attack or a defence"

### W1: The dual-use sentence on composition thresholds has no trained-model caveat
**Problem**: The Broader Impact says that guidance "may amplify extraction" and that the composition thresholds indicate which pairs of conditions blend which pairs of records. The caveat "we have not shown that it holds for trained image models" is attached only to the label-noise sentence before them. The paper's own evidence (Table 2; App. A.4, d = 8 and d = 32) is that standard trained networks put at most 0.002 of sources at the blend. As written, the composition dual-use reads as a real risk when it is, on current evidence, hypothetical for trained samplers.
**Evidence Anchor**: text: Broader Impact, line 467 "so it may amplify extraction"
**Why it matters**: Broader Impact statements are read by non-specialists and policy readers. An uncaveated "this indicates which records blend" can be cited as evidence that multi-prompt composition is an extraction vector.
**Suggestion**: Add, in the same sentence, that these thresholds concern the exact field and that trained velocity networks in the paper's experiments do not reach the blends without a supplied tie. Separate the guidance sentence, which is backed by trained-model reports (Jain et al., 2025; Kim et al., 2026), from the composition sentence, which is exact-field only.
**Severity**: Minor
**Confidence**: 4 — core expertise: privacy risk communication

### W2: "The returned record is computable from the labels" conflates the index with the content
**Problem**: Under label noise, the query, h and the training labels determine which index i is returned and with what probability p_i(y). Recovering the record a_i itself still requires the atoms. In the paper's CIFAR inpainting setup the label is the top half of the image, so the "labels" are themselves partial records. A privacy reader could take the sentence to mean that labels alone leak records, or miss that, in this setup, holding the labels already means holding half of every record.
**Evidence Anchor**: text: Broader Impact, line 462 "is computable from the query, the bandwidth and the training labels"
**Why it matters**: Whether an adversary needs the training labels, the training inputs, or both determines whether this is a membership/attribution risk or a reconstruction risk.
**Suggestion**: Say "which training record is returned, and with what probability, is computable from ...". State what the auditor must hold (labels and atoms), and note that in the inpainting experiment the label is part of the record.
**Severity**: Minor
**Confidence**: 4 — core expertise: threat modelling

### W3: The rho/sqrt(M) recovery rate is stated without proof or conditions
**Problem**: Appendix A.1 says that the endpoint-noise smoothed bootstrap lets M repeated queries recover the source record to error of order rho/sqrt(M). Proposition E.1 proves only the endpoint law. Averaging M raw samples at a fixed label recovers the mixture mean x̄_h(y), not a record. Per-record recovery needs the samples clustered by atom, an atom separation large relative to rho, and the count M p_i(y) of samples landing on that atom in place of M.
**Evidence Anchor**: text: App. A.1, line 754 "a smoothed bootstrap whose source record"
**Why it matters**: This is the paper's only quantitative privacy statement, and readers will quote it as a rate of attack.
**Suggestion**: Either add a short lemma (separation condition, clustering, rate rho/sqrt(M p_i(y))) or soften the sentence to "is recoverable by averaging repeated samples near that atom". Note also that endpoint noise of this kind does not satisfy differential privacy, because the release is centred on the record.
**Severity**: Minor
**Confidence**: 4 — core expertise: reconstruction from noisy releases

### W4: The privacy-relevant off-support CIFAR samples are not assessed for leakage
**Problem**: Under label noise, 0.155-0.281 of trained-network samples end off the training images. Of these, 0.13-0.37 lie near the convex hull of their nearest training images, and the paper states that whether these leak a record is not assessed. The off-support criterion used (Yoon et al., 2023, nearest at most 1/3 as far as the second nearest) would also class an exact pair midpoint as novel, which is the very case the paper argues is not private.
**Evidence Anchor**: text: App. A.4, line 1135 "so whether these samples leak a training record is not"
**Why it matters**: This is the only trained-model observation in the paper that bears directly on replication, and it points to the hull-type leakage that the paper's blend argument is about.
**Suggestion**: With the existing samples (no new training), fit nonnegative weights over the nearest training images. Report how often one image is recoverable given the others, generalising a_j = 2z - a_i to a_j = (z - Σ_{k≠j} λ_k a_k)/λ_j, and report a copy-detection score such as SSCD alongside the ratio criterion. If this is out of scope, state in Section 7 that the ratio criterion counts blends as novel.
**Severity**: Minor
**Confidence**: 3 — adjacent: copy-detection practice; I have not checked the sample geometry

### W5: The blend-leakage argument needs its threat model and conditions stated
**Problem**: "a_j = 2z - a_i to anyone who holds a_i" is correct for an exact two-atom midpoint with equal weights. It does not hold as stated for circumcentres of three or more atoms (the triangle centre, simplex faces), for unequal-weight hull points, or for approximate blends from trained networks, where the error in z is doubled in a_j. "Anyone who holds a_i" is an informed-adversary model (the adversary knows all but one record, or at least one co-blended record), but it is not named or related to that literature.
**Evidence Anchor**: text: §1, line 098 "to anyone who holds ai"
**Why it matters**: The sentence is the paper's case that blends are not privacy-safe under single-record criteria such as (l2, delta)-extraction. Without its conditions it overstates how general the leak is, and it understates the strength of the assumed adversary.
**Suggestion**: Qualify the sentence to exact two-record midpoints. Note that for k-record ties the adversary needs k - 1 records, and that an error in z is amplified by 1/λ_j. Name the informed-adversary setting (Balle et al., 2022). One realistic instance is a data contributor who holds their own record and learns a co-contributor's.
**Severity**: Minor
**Confidence**: 4 — core expertise: reconstruction attacks

### W6: The negative-prompt sign rule maps loosely onto how negative prompts are used
**Problem**: Contribution 2 says a blend needs a subtracted intermediate field, "which a negative prompt against the other atom lacks". Deployed negative prompts are mostly generic ("blurry, low quality"), which the paper itself places at B = 0, grouped with the unconditional field. They are not prompts that pick out a specific co-record. The only negative-prompt recipe that blends (Figure 5, "Prompt a, milder negative a") uses coefficients 0.91, -4 and 4.09, far from the scales in practical use. A practitioner may read the contribution as "negative prompts cannot blend records", or as "negative prompts protect".
**Evidence Anchor**: text: §1, line 047 "which a negative prompt against the other atom lacks"
**Why it matters**: Negative prompts are widely used, and safety teams sometimes treat them as a content-control mechanism. A misread result could be cited either way.
**Suggestion**: In Section 5.5 or the Table 6 caption, state that a negative prompt's role at a tie is set only by its restricted log-odds B, that generic negative prompts have B ≈ 0 and change nothing at the tie, and that no claim is made about trained text-to-image samplers. Give the practical coefficient ranges of the blending recipe.
**Severity**: Minor
**Confidence**: 4 — hands-on: negative-prompt pipelines

### W7: The privacy reading of B and of identifying labels is not drawn out
**Problem**: The threshold w_c ≈ 4e^{-2B} is small only when each condition confidently identifies its own record. Assumption 1(iii) (one label per record) plus a fixed small N makes every label a record pointer. In deployed data, most captions do not identify a single record (B ≈ 0, so w_c is very large). The exception is duplicated or uniquely captioned records, which are exactly the ones Carlini et al. (2023) and Somepalli et al. (2023a) found to be memorised. The paper notes that it does not estimate B, but it does not say that its blends, if they transfer at all, would concentrate on the records already most at risk.
**Evidence Anchor**: text: §5.5, line 365 "the more confidently each condition identifies its own example"
**Why it matters**: This is the bridge a privacy reader needs to judge whether the result is operational. It also says where an auditor should look first.
**Suggestion**: Add two sentences to "What this means in practice" relating B to caption uniqueness and duplication. Optionally, as a direction rather than a request, suggest auditing compositions of known memorised prompts.
**Severity**: Minor
**Confidence**: 3 — adjacent: memorisation studies; the mapping of B to captions is my interpretation

### W8: The theorem citations in Figure 5 are stale on the negative-prompt rows
**Problem**: Figure 5(a) cites "Thm 5.3(a)" for negative prompt by substitution, "Prop 5.6(b)" for prompt a with negative prompt b, "Thm 5.3(a), (c)" for guidance and "Thm 5.4(b)" for the conjunction at w ≤ w_c. The main text gives these as Thm 5.2(a), Prop 5.5(b), Thm 5.2(a),(c) and Thm 5.3(b).
**Evidence Anchor**: figure: Figure 5(a), right column of theorem references
**Why it matters**: A practitioner checking the negative-prompt claim is sent to the wrong statements.
**Suggestion**: Renumber the references in the figure.
**Severity**: Minor
**Confidence**: 5 — direct comparison with Table 6 and Section 5

### Detailed comments

**Assumption audit.** Explicit assumptions: fixed D, the linear interpolant, identifying labels, and strictly positive priors on a common support. From the privacy angle, the positivity assumption is the important one: hard conditioning (h = 0) blends under any fixed average of two fields (eq. 11), and the paper says so. Implicit assumptions: (a) that "returns a training atom" is the privacy-relevant event. Extraction criteria count near-copies, and Section 6 shows that learned fields have atomless endpoint laws, so the relevant quantity for trained models is mass near records, which the theory does not bound uniformly in h (Section 8 admits this). (b) That the adversary queries labels freely. (c) That a "model owner" is the natural auditor; third-party auditors usually lack the training set. Paradigmatic assumption: the exact empirical minimiser as reference. It is the right null model, but at large N the paper itself notes that atomic support is compatible with a small distance to the posterior (App. A.1), so "returns a training example" weakens as a privacy signal when N is large and the atoms are dense.

**Cross-disciplinary connections.** Informed-adversary reconstruction (Balle et al., 2022) is the natural frame for a_j = 2z - a_i. Privacy auditing (Jagielski et al., 2020; Steinke et al., 2023) gives the vocabulary for what an "auditor" can certify. Copy-detection descriptors (Pizzi et al., 2022) are the standard alternative to the l2-ratio criterion. DP diffusion fine-tuning (search lead: Ghalebikesabi et al., 2023 [UNVERIFIED metadata]) could sit beside Dockhorn et al. (2023) in the Broader Impact.

**Practical impact.** For an attacker the paper offers nothing directly operational against a trained model. For a defender, its value is negative: label noise, negative guidance, guidance schedules and negative prompts are not, by themselves, protection. That is worth saying, and the paper says it. The question I most want answered is whether trained compositional samplers in a memorising regime (small N, trained to memorise, as in Gu et al., 2025) put near-blend mass at conjunctions of record-identifying prompts. That is an optional experiment, not a requirement for a theory paper.

**Broader implications.** The Broader Impact matches what is proved, except for the composition sentence (W1) and the imprecise "computable" sentence (W2). The data statement (synthetic data and CIFAR-10, no personal data) is appropriate.

### Questions for authors
1. What must an "auditor" hold (labels, atoms, both) to use the computability result, and is a party other than the owner ever in that position?
2. Can you state the conditions (separation, clustering, per-atom count) under which the rho/sqrt(M) recovery holds?
3. For the CIFAR off-support samples near the convex hull, how often is a single training image recoverable from the sample and its other neighbours?
4. Do you expect B to be large for any realistic prompt pair outside duplicated or uniquely captioned records?

### Cross-disciplinary reading recommendations
- Balle, Cherubin and Hayes (2022), reconstruction with informed adversaries: the threat model behind a_j = 2z - a_i.
- Jagielski, Ullman and Oprea (2020), and Steinke, Nasr and Jagielski (2023): what a privacy audit can and cannot certify.
- Pizzi et al. (2022), SSCD copy detection: a standard replication detector that complements the l2-ratio criterion.
- Search lead [UNVERIFIED]: Ghalebikesabi et al. (2023), differentially private diffusion fine-tuning.
- Search lead [UNVERIFIED]: Webster (2023), a reproducible extraction of training images from diffusion models.

~~~yaml suggested-references
- title: "Reconstructing Training Data with Informed Adversaries"
  authors: ["Balle, B.", "Cherubin, G.", "Hayes, J."]
  year: "2022"
  doi: null
  arxiv_id: "2201.04845"
- title: "Auditing Differentially Private Machine Learning: How Private is Private SGD?"
  authors: ["Jagielski, M.", "Ullman, J.", "Oprea, A."]
  year: "2020"
  doi: null
  arxiv_id: "2006.07709"
- title: "Privacy Auditing with One (1) Training Run"
  authors: ["Steinke, T.", "Nasr, M.", "Jagielski, M."]
  year: "2023"
  doi: null
  arxiv_id: "2305.08846"
- title: "A Self-Supervised Descriptor for Image Copy Detection"
  authors: ["Pizzi, E.", "Roy, S. D.", "Ravindra, S. N.", "Goyal, P.", "Douze, M."]
  year: "2022"
  doi: null
  arxiv_id: "2202.10261"
- title: "Differentially Private Diffusion Models Generate Useful Synthetic Images"
  authors: ["Ghalebikesabi, S."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "A Reproducible Extraction of Training Images from Diffusion Models"
  authors: ["Webster, R."]
  year: "2023"
  doi: null
  arxiv_id: null
~~~
