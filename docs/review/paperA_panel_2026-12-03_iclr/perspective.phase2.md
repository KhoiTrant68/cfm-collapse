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
trigger: "Adjacent-field claims are directionally supported but overstated, loosely scoped, or use that field's terms without its standard definitions or threat-model assumptions"

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Reviewer Identity

Peer Reviewer 3 (Perspective). Machine-learning privacy and security researcher working on training-data extraction, replication audits and membership inference for diffusion and flow models, with hands-on experience of conditional image generators using CFG and composed prompts. I did not check proofs and I do not judge the dynamical-systems novelty; I may undervalue a result that is idealised on purpose.

### Overall Recommendation

Major Revision (from the perspective of this seat only: the practical and privacy framing needs to be rescoped or backed by one practice-facing experiment; I take no position on the mathematics).

### Confidence Score

3 (core expertise for the privacy/replication and sampler-practice reading; outside my expertise for the proofs).

Confidence is an uncertainty/scope disclosure only.

### Calibration Status

`NOT_CALIBRATED`

### Criterion-Bound Judgements

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D4 cross_disciplinary_relevance | contract.json D4 and the accepted configuration card for this seat | PARTLY_MEETS | text: §1 line 034; text: §1 line 038; text: §1 line 111; table: Table 2; table: Table 9 | The mathematical claims are carefully scoped to the exact field, but the privacy and audit statements lack threat-model definitions, and the practice-facing reading is not tested in the regime practitioners use (hard-conditioned CFG, learned image-scale composition) | No criteria binding was resolved (criteria_binding_unavailable); judged against general ICLR expectations only | yes: drives the warn on D4 |

### Summary Assessment

The paper studies the exact (empirical-minimiser) conditional flow-matching field on a finite training set and asks which sampling-time interventions move its endpoint law off the training atoms. With strictly positive priors on a common support (Gaussian label noise), positive mixtures, guidance, bounded schedules and any fixed two-field combination keep the endpoints on the atoms almost surely, whereas the score-sum conjunction of compositional generation can send positive mass to a midpoint of two training records above wc = 1/sinh² B; a sign rule says a subtracted intermediate field is needed. Small learned models miss the blend unless given an input centred at the known tie.

From a privacy and practice perspective, the paper is unusually honest about scope: the abstract, Section 1 and the Broader Impact statement repeatedly say the results concern the exact field and are not shown for deployed samplers. The weaker part is the bridge to practice. The introduction motivates the work by replication in deployed models and addresses "auditors", but the regime that deployed CFG actually uses (hard conditioning with condition dropout, labels shared by many records) is the one not covered, no learned composition is run at image scale although a CIFAR-10 U-Net is already trained, and the privacy statements (2z − a_i, "call a blend new", "no guarantee against replication") are stated without an adversary model. I recommend that the authors either add one image-scale learned composition experiment with a replication metric, or move the practice reading into a clearly labelled discussion paragraph and present the main contribution as a characterisation of the exact field.

### S1: Scope is stated in the main text, not hidden in the appendix
The paper says at the top of the practical paragraph, in the abstract and in the limitations that all statements concern the exact field and that the trained image networks do not follow it. A privacy reader is not led to believe that a trained sampler has been shown to replicate or to blend.
**Evidence Anchor**: text: §1 line 104 "Every statement here concerns the exact field, which our trained"

### S2: The endpoint-noise and differential-privacy remarks are correct and proportionate
The Broader Impact statement notes that endpoint noise does not hide the source record and is averaged away by repeated queries (Appendix A.1 gives the order ρ/√M), and points to private training for formal guarantees. This matches the standard view in the privacy community that ad hoc output noise is not a defence, and the dual-use paragraph is measured rather than alarmist.
**Evidence Anchor**: text: Broader Impact line 498 "which does not by itself hide the source record and is averaged away by repeated queries"

### S3: The conjunction threshold gives a testable, practice-facing hypothesis
The approximation wc ≈ 4e^(−2B) says that the more confidently each composed condition identifies one record, the lower the guidance at which their conjunction blends them. In extraction work, memorised prompts are exactly the conditions that single out one record (often duplicated training images), so the paper predicts a specific and checkable risk: composing two memorised prompts. This is a useful bridge from theory to audit practice even if the paper does not test it.
**Evidence Anchor**: equation: Eq. (13) and §5.5 line 388

### S4: Negative and oracle learned results are reported as such
The learned-field section reports that standard velocity networks miss the blend at every guidance strength, that the positive results need an input centred at the known tie, that centring the input elsewhere removes the blend, and that the d = 8/32 runs are incomplete and only a negative check. This candour is valuable for readers who would otherwise over-read Table 2.
**Evidence Anchor**: figure: Figure 6 and Appendix A.4 lines 1216-1232

### W1: The practical motivation is not tested where it matters: no learned composition at image scale
**Problem**: The introduction motivates the question by replication in deployed models, and the practice paragraph and Broader Impact draw privacy conclusions. The only learned composition evidence is 2-D MLPs (two atoms, a triangle), plus d = 8 and d = 32 runs of which 10 of 27 finished, with no tie-centred variant. The CIFAR-10 U-Net (N = 2000) is used only for the label-noise second-moment check; the conjunction is evaluated on CIFAR-10 only for the exact field. So the question a practitioner or auditor would ask, whether a trained conditional image sampler with composed conditions produces samples near pairwise blends of training records more often than single-condition sampling does, is not addressed, although the infrastructure for it already exists.
**Evidence Anchor**: text: §1 line 034 "Since deployed models replicate training data (Carlini et al., 2023; Somepalli et al., 2023b)"
**Why it matters**: The ICLR readership will read the paper as a statement about memorisation and composition in practice. Without even one practice-facing measurement, the significance rests on the exact field alone, and the stated framing (replication, auditing) is not earned by the evidence. The negative 2-D result is also not informative about image-scale networks, which are much less Lipschitz-constrained in the relevant layer than a small MLP and which do leave large off-atom fractions (Appendix F.2 reports 0.16 to 0.79 of sources farther than 0.1 from every atom at high guidance).
**Suggestion**: Either (a) run the conjunction of Theorem 5.3 with the already-trained CIFAR-10 inpainting U-Net (average of two conditional predictions at the labels of a mutual-nearest pair, guided against the unconditional one, at the w/wc grid already used for the exact field), with a standard sampler, and report the fraction of samples near the pair midpoint, near either record, and elsewhere, using both pixel ℓ2 ratios and a copy-detection descriptor; or (b) rewrite the introduction and the practice paragraph so that the paper is presented as a mathematical characterisation of the exact field, with the privacy reading in one labelled discussion paragraph. Option (a) would considerably raise the paper's practical value.
**Severity**: Major
**Confidence**: 4 — core expertise: replication audits of trained diffusion models

### W2: The covered regime (positive priors on a common support) is not the regime in which CFG and composed prompts are trained
**Problem**: All positive-blend and all keep-the-atoms results require strictly positive priors on a common finite support, which the paper obtains by Gaussian label noise. Classifier-free guidance and composable diffusion are trained with hard conditioning and condition dropout, and their labels (classes, captions) are typically shared by many records, so different conditions have different supports. The paper states that this regime is not covered, and shows that under hard conditioning at identifying labels a plain average of two fields already blends (Eq. 11). For a practitioner, the result that applies to their model is therefore the one the paper treats only as a contrast, and the headline "composition is where the exact field leaves its training set" is a statement about a training regime few deployed samplers use.
**Evidence Anchor**: text: §1 line 045 "under hard conditioning (h = 0), the regime in which classifier-free"
**Why it matters**: An adjacent-field reader will take the intervention map (Table 1) as a guide to which sampler settings are risky. Under the practical regime the map is different (two-field averages already blend at identifying labels; shared-label supports are not treated), so the map can mislead if read as practical guidance.
**Suggestion**: State prominently in Section 1 and in the Table 1 caption that the positive-prior regime corresponds to conditioning augmentation or noised conditioning, not to standard CFG training; add a short paragraph on what the exact field does for class-conditional data where each label covers several records under hard conditioning (even an informal statement, or a pointer to which results carry over to priors positive on per-class supports); and add a row to Table 1 for that case if any result applies.
**Severity**: Major
**Confidence**: 4 — core expertise: training and sampling conditional generators with CFG

### W3: The 2z − a_i adversary and "call a blend new" are not stated as a threat model, and they understate the leakage of a blend
**Problem**: The paragraph says single-record criteria such as (ℓ2, δ)-extraction "call a blend new", yet a midpoint gives a_j = 2z − a_i to an adversary who holds a_i. This is true but describes an unusual adversary (one who already holds one training record, knows the output is an exact pairwise midpoint and knows which record it is paired with), and it misses the more common leakage: a pixel- or latent-space average of two images typically shows both images as a visible superposition, and copy-detection descriptors used in replication audits (e.g. SSCD-based similarity as in Somepalli et al.) may flag such an output as a copy of either record. Whether a blend is "new" therefore depends on the criterion, and the paper's own example understates rather than overstates the risk.
**Evidence Anchor**: text: §1 line 111 "call a blend new, yet an exact midpoint z of"
**Why it matters**: Privacy readers expect the adversary's knowledge and goal to be stated. As written, the statement is technically correct but is not a usable threat-model claim.
**Suggestion**: Rephrase as: under the ratio-ℓ2 extraction criterion of Carlini et al. a blend is not flagged, but it reveals both records to a perceptual or descriptor-based test and to an adversary with side information on either record. State explicitly that these remarks concern the exact field.
**Severity**: Minor
**Confidence**: 5 — core expertise: extraction criteria

### W4: The "auditor who can evaluate the exact field" holds the training set already
**Problem**: Evaluating the exact field needs every training record and label. Such an auditor is the data holder, and the ranking of returned records under label noise (Appendix A.1: "the model owner can rank") is a ranking for the idealised model, which the paper's own CIFAR-10 runs show the trained U-Net does not follow (slopes 0.32 to 0.43 against 1). External audits, which are the usual concern, have black-box access to a trained model and cannot use this ranking.
**Evidence Anchor**: text: §1 line 038 "theorists of memorisation and to auditors who can evaluate the exact field"
**Why it matters**: Addressing the work to "auditors" suggests an audit tool; the paper provides none that transfers to trained models.
**Suggestion**: Either drop the auditor audience from Section 1 or specify it as an internal data holder who uses the exact field as a worst-case reference, and say that the ranking does not transfer to the trained networks tested.
**Severity**: Minor
**Confidence**: 4 — core expertise: audit settings for generative models

### W5: "No guarantee against replication" is correct but uninformative relative to the baseline, and can be misread
**Problem**: The exact field with no intervention already returns a training record almost surely, so saying that label noise, label averaging, negative guidance and bounded schedules "carry no guarantee" adds little beyond "they do not change the support". A practitioner may read it as contradicting the empirical finding that randomised conditioning reduces copying in trained models (Somepalli et al., 2023a); the paper reconciles this only in Appendix A.1, not in the Broader Impact statement.
**Evidence Anchor**: text: Appendix A.1 line 806 "Under the exact field, these knobs carry no guarantee against replication."
**Why it matters**: The Broader Impact statement is the part most likely to be quoted by non-specialists.
**Suggestion**: In the Broader Impact statement add one clause that these interventions do reduce copying in trained models empirically and that the exact-field result says this reduction does not come from the target the network is fitted to.
**Severity**: Minor
**Confidence**: 4 — core expertise: replication mitigation literature

### W6: Atomless endpoint laws are not the relevant notion for replication
**Problem**: The main text twice notes that a Lipschitz network has an endpoint law with no atoms, at training examples or at blends. Replication and extraction criteria are δ-neighbourhood criteria, so atomlessness says nothing about whether samples replicate; the appendix concedes that many samples may lie near an atom at a finite cutoff. The main text does not say so, and a reader from the privacy community could read Proposition D.1 as "trained networks do not replicate".
**Evidence Anchor**: text: §1 line 040 "atoms at all, neither at training examples nor at blends"
**Why it matters**: It is the one statement about trained networks in the abstract and introduction, and it can be over-read.
**Suggestion**: Add one sentence in Section 1 or Section 6 that atomlessness is compatible with arbitrarily close replication, and that the δ-ball occupancy used in Table 2 is the relevant measurement.
**Severity**: Minor
**Confidence**: 4 — core expertise: extraction metrics

### W7: The off-support CIFAR-10 analysis does not support conclusions about blends in practice
**Problem**: Table 9 tests the off-support samples of label-noise networks (not composed samplers) against exact equal-weight midpoints of pairs among the 32 nearest images and the label average, using pixel-distance ratios. It finds few such midpoints but 0.13 to 0.37 near the convex hull of the nearest images, and the paper says unequal-weight combinations and record leakage are not assessed. The analysis supports "not near equal-weight pair midpoints" for these networks, but says nothing about composition, and the hull result is the privacy-relevant one.
**Evidence Anchor**: table: Table 9, Appendix F.1
**Why it matters**: Readers may cite this as evidence that trained models do not blend records; it is not evidence about composed sampling.
**Suggestion**: Label Table 9 as concerning label-noise sampling only; report the hull-proximity samples with a copy-detection descriptor (or a nearest-neighbour visual panel) so that readers can judge whether they reproduce parts of records; ideally repeat the analysis for the composed sampler proposed in W1.
**Severity**: Minor
**Confidence**: 4 — core expertise: replication audit methodology

### W8: The practical outcome for fixed-step samplers is replication, which the paper does not say
**Problem**: The appendix shows that fixed-step explicit schemes eject trajectories from the attracting tie and that, in the stress test, the fixed-step endpoints then lie at training atoms (the 1% criterion flags nothing once the tie is not at the coordinate origin). Under the exact field, a deployed fixed-step sampler applied to the conjunction would therefore return a training record, not a blend. The main text says only that such schemes "do not reach the blend".
**Evidence Anchor**: text: §1 line 106 "fixed-step explicit schemes leave the attracting tie and do not reach"
**Why it matters**: For a privacy reader the conservative and practically relevant implication is that composition in the exact field with standard samplers still replicates; the blend is a property of precise integration.
**Suggestion**: Add one sentence to Section 1 and the Broader Impact: with fixed-step explicit samplers, the exact composite ends at training atoms in the tested configurations.
**Severity**: Minor
**Confidence**: 3 — adjacent: sampler numerics, relying on the authors' appendix report

### W9: Whether wc is reached at realistic guidance scales can be stated without estimating B
**Problem**: The paper says it does not estimate B for any deployed sampler. A simple calculation would still help practitioners: with the parametrisation of Eq. (17), common guidance scales correspond to w of several units, and w above wc = 1/sinh² B holds whenever B exceeds roughly asinh(1/√w), e.g. about 0.38 for w = 6.5. So, in the exact field, the threshold is crossed at ordinary guidance for almost any non-trivial per-condition confidence; the binding unknowns are whether a tie between two records exists for the composed conditions and whether the learned field resolves it. Also, B is defined via a Gaussian label kernel, which does not exist for text conditioning; saying what plays its role there would help.
**Evidence Anchor**: text: §1 line 110 "do not estimate B for any deployed sampler"
**Why it matters**: It moves the open question to the right place (learned resolution of the tie, existence of ties) rather than leaving the impression that guidance scale is the limiting factor.
**Suggestion**: Add the inversion B ≥ asinh(1/√w) and a sentence on how the per-condition confidence would be defined for text or class conditioning.
**Severity**: Minor
**Confidence**: 4 — core expertise: practical guidance scales and composed-prompt sampling

### W10: The tie-centred input is an oracle, and Table 2 should say so
**Problem**: The asinh(tx/ε²) input centred at the known tie gives the network the location of the blend. The positive learned results therefore show that the blend is representable by a small network with this feature, not that a network can learn it without being told where the tie is; for real samplers, where the tie is unknown and ties are numerous, the informative result is the negative one in the "velocity" column. The paper says this in words, but Table 2 presents oracle and non-oracle columns side by side as if they were model variants.
**Evidence Anchor**: table: Table 2
**Why it matters**: A quick reader may conclude that a better parametrisation (data prediction) suffices to make trained networks blend.
**Suggestion**: Label the "input" columns in Table 2 as oracle/positive-control columns, and keep the main-text conclusion to "standard networks miss the blend; with an oracle feature at the tie they can represent it".
**Severity**: Minor
**Confidence**: 4 — core expertise: training conditional generators

### Detailed Comments

#### Assumption Audit
- **Explicit assumptions**: strictly positive priors on a common finite support; exact field; limit t → 1; constant composition weights. All are stated; the gap is their correspondence to practice (W2).
- **Implicit assumptions**: that the location of the endpoint law in the limit is the quantity of interest for replication. In privacy work the quantity of interest is the mass of a δ-ball at the sampler's finite output time, which the paper measures in Table 2 for learned models but treats as secondary in the theory (W6, W8). The limitations section admits that at a positive cutoff, sources near a tie can lie near a blend and that no bound uniform in h is given; from the practice side this is the most relevant open quantity.
- **Paradigmatic assumptions**: the exact field as "what the model is asked to produce". This is a standard and useful lens in memorisation theory; the paper also shows its limits (trained networks do not follow it).

#### Cross-Disciplinary Connections
- **Parallel research**: extraction and replication audits (Carlini et al., 2023; Somepalli et al., 2023a,b; Webster, 2023) measure the δ-neighbourhood occupancy of trained samplers; composable-prompt sampling is widely used, but I am not aware of an audit of blends of training records under composed prompts. The paper could state this as a concrete prediction (S3).
- **Borrowing opportunities**: copy-detection descriptors (SSCD, Pizzi et al., 2022) as an additional criterion beside ratio-ℓ2 (W3, W7); differential privacy as the reference for formal guarantees, already cited.
- **Methodological borrowing**: the standard practice of auditing on memorised prompts (duplicated training images) would give a natural high-B regime in which to test the conjunction on a trained model.

#### Practical Impact
- **Real-world application**: as written, the actionable message is that score-sum composition is the one intervention that changes support in the exact field, and that other knobs do not. The message would be more useful with W1 option (a) and W8 stated.
- **Implementation feasibility**: stochastic samplers (treated by Azangulov et al., 2026 for guidance), few-step and distilled samplers are not covered; the paper's own evidence suggests that few-step explicit schemes do not resolve the tie, so their outcome in the exact field would be replication.
- **Stakeholders**: data subjects whose records are duplicated or have unique captions are the ones whose conditions have large B; the broader impact could name them.

#### Broader Implications
- **Ethical dimensions**: the dual-use discussion is proportionate (S2). It could add that composition of two memorised prompts is a plausible attack recipe if blends do occur in trained models, which is why the negative learned result matters.
- **Social impact**: none beyond the above.
- **Future directions**: the image-scale learned composition audit of W1; state-dependent composition operators (the AND of Skreta et al., 2025), which the related work correctly notes steer towards equal-density points and could reach ties more easily than fixed weights.

### Cross-Disciplinary Reading Recommendations
- Webster (2023), "A Reproducible Extraction of Training Images from Diffusion Models": a list of memorised prompts usable as high-confidence conditions for a composition audit.
- Pizzi et al. (2022), "A Self-Supervised Descriptor for Image Copy Detection" (SSCD): the descriptor used in replication audits; relevant to whether a blend counts as a copy.
- Somepalli et al. (2023a), "Understanding and Mitigating Copying in Diffusion Models": already cited; relevant to W5.
- Ghalebikesabi et al. (2023), "Differentially Private Diffusion Models Generate Useful Synthetic Images": a practical DP training reference that complements Dockhorn et al.
- Song et al. (2023), "Consistency Models": representative of distilled few-step samplers, for the practical-sampler discussion.

~~~yaml suggested-references
- title: "A Reproducible Extraction of Training Images from Diffusion Models"
  authors: ["Webster, R."]
  year: "2023"
  doi: null
  arxiv_id: "2305.08694"
- title: "A Self-Supervised Descriptor for Image Copy Detection"
  authors: ["Pizzi, E.", "Roy, S. D.", "Ravindra, S. N.", "Goyal, P.", "Douze, M."]
  year: "2022"
  doi: null
  arxiv_id: "2202.10261"
- title: "Understanding and Mitigating Copying in Diffusion Models"
  authors: ["Somepalli, G.", "Singla, V.", "Goldblum, M.", "Geiping, J.", "Goldstein, T."]
  year: "2023"
  doi: null
  arxiv_id: "2305.20086"
- title: "Differentially Private Diffusion Models Generate Useful Synthetic Images"
  authors: ["Ghalebikesabi, S.", "Berrada, L.", "Gowal, S.", "Ktena, I.", "Stanforth, R.", "Hayes, J.", "De, S.", "Smith, S. L.", "Wiles, O.", "Balle, B."]
  year: "2023"
  doi: null
  arxiv_id: "2302.13861"
- title: "Consistency Models"
  authors: ["Song, Y.", "Dhariwal, P.", "Chen, M.", "Sutskever, I."]
  year: "2023"
  doi: null
  arxiv_id: "2303.01469"
- title: "Extracting Training Data from Diffusion Models"
  authors: ["Carlini, N.", "Hayes, J.", "Nasr, M.", "Jagielski, M.", "Sehwag, V.", "Tramèr, F.", "Balle, B.", "Ippolito, D.", "Wallace, E."]
  year: "2023"
  doi: null
  arxiv_id: "2301.13188"
- title: "Composable Diffusion Models"
  authors: ["Liu, N.", "Li, S.", "Du, Y.", "Torralba, A.", "Tenenbaum, J. B."]
  year: "2022"
  doi: null
  arxiv_id: "2206.01714"
~~~

### Questions for Authors
1. Can the trained CIFAR-10 inpainting U-Net be used to run the conjunction of Theorem 5.3 on the mutual-nearest pairs of Appendix F.2, and what fraction of samples lands near the pair midpoint, near either record, or elsewhere, under a standard sampler?
2. For class-conditional data under hard conditioning, where each label covers several records, which of the keep-the-atoms results and which blend results carry over?
3. In the exact field with a fixed-step sampler at typical step counts, do the composite's endpoints in the supercritical regime always end at the atoms of the tied pair, or can they end elsewhere?
4. How would you define the per-condition confidence B for text conditioning, where there is no Gaussian label kernel?

### Minor Issues
- Section 7 does not mention Table 9; a one-line pointer would let main-text readers see that the CIFAR off-support samples were examined.
- The Broader Impact statement could say in one clause that the AND operator of Skreta et al. (2025), which the related work flags, is not covered.
