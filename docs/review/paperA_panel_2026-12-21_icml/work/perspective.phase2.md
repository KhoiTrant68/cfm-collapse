# Perspective Review Report (Peer Reviewer 3), Phase 2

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
trigger: "framing that stays readable to specialists only, missing or thin connection to an obviously related neighbouring literature"

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

criteria_binding_unavailable

### Reviewer Identity

Peer Reviewer 3. I work on privacy and security of machine learning: training-data extraction, membership inference and copy detection for image generative models, with a working knowledge of differential privacy. I did not check the dynamical-systems proofs (Appendices B and C) or the literature on flow-matching convergence. Where I discuss the theorems, I take their statements as given.

### Overall Recommendation (this seat only)

Minor Revision.

### Confidence Score

3. The privacy and replication readings are within my expertise. I cannot vouch for the mathematics, and Phase 2 of this review had no access to the supplement (Tables S9 to S12, Appendices SA.1 and SF).

Confidence is an uncertainty/scope disclosure only; it never changes consensus counts, severity, decision bearing, or arbitration.

### Calibration Status

`NOT_CALIBRATED`

### Criterion-Bound Judgements

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D4 cross_disciplinary_relevance | contract.json D4 and my Phase 1 scoring plan | PARTLY_MEETS | text: p. 1 "properties of the regression target in this regime, not predictions about deployed samplers"; absence: §5.2 — expected definitions of the replication criteria; checked pp. 1–9, Table 3, Apps. A–E | The privacy and replication claims are carefully kept to the exact target and stay within what the paper shows. However, the replication criteria are defined only in the supplement, and the privacy readings leave out the repeated-query adversary, third-party exposure, and the literature on mixing-based instance hiding, reconstruction attacks and differential privacy. | Supplement not available. Proofs not checked. | yes: these gaps put D4 at warn, but each can be fixed in the text |

### Summary Assessment

The paper asks which ways of combining the exact conditional flow-matching field (label noise, label averaging, guidance schedules, two-field combinations, composition) move the deterministic flow's endpoints off the training set. It proves that, with positive priors, mixtures and two-field combinations only reweight the training records, while a signed combination of three or more fields can put positive mass on a blend of two records above a sharp threshold. From a privacy standpoint, two things are worth highlighting:

- The manuscript is unusually careful to separate statements about the regression target from statements about deployed samplers. I found no place where it claims privacy harm or protection for trained models without qualification.
- Its observation that a midpoint blend escapes nearest-neighbour copy tests while revealing both records is useful for memorisation auditors.

The weaknesses are about how the privacy readings are framed and connected to other work, not about the soundness of the claims:

- The one-query extraction probability is reported for an adversary whose original threat model uses thousands of queries.
- Label noise is said to lower exposure, although it moves exposure onto other people's records.
- The replication criteria that §5.2 and the Impact Statement rely on are defined only in the supplement.
- The blend-harm argument does not engage the instance-encoding attack literature, which studied exactly this kind of attack.
- The claim that endpoint noise is "averaged away" has no argument behind it.

Each of these can be fixed in a few sentences or a short paragraph. None affects the theorems. I therefore recommend minor revision from this seat.

### S1: Target-versus-sampler separation is kept wherever privacy is discussed

The paper says explicitly, in the Introduction, the Impact Statement and the Conclusion, that the blend results and exposure figures concern the exact regression target, not deployed or trained samplers. It also reports that its own trained networks miss the blends. This is what a privacy reader most needs to avoid misreading a theory paper as an attack paper.
**Evidence Anchor**: text: p. 1, §1 "properties of the regression target in this regime, not predictions about deployed samplers"

### S2: An atomless learned law is correctly not treated as evidence against replication

§4.3 explicitly blocks a tempting misreading of Proposition D.1, namely that a regular network never memorises because its endpoint law has no atoms. It points out that threshold-based replication criteria measure mass near the atoms. The Impact Statement adds that a midpoint fails the nearest-neighbour ratio test while revealing both records. Both observations are directly useful to people who audit generative models for memorisation.
**Evidence Anchor**: text: p. 8, §4.3 "Nor is an atomless law evidence against replication"

### S3: The label-noise target is made legible to statisticians and to attack modellers

Identifying the label-noise exact field as a Nadaraya–Watson regression with explicit label weights (§4.1, Theorem A.2) lets a reader outside the subfield see at once which record a query returns and with what probability. I checked the reading that "anyone who holds the labels can rank the records" against (16) and the definition of the label weights. It holds. The ranking does not even need the bandwidth, because the label weights are monotone in the label distance.
**Evidence Anchor**: text: p. 4, §4.1 "it is a Nadaraya–Watson regression over the atoms"

### S4: The Impact Statement names concrete adversaries and a dual use

Unlike most theory papers, the Impact Statement models specific adversaries:

- the inpainting adversary of Carlini et al. (2023, Section 5.3);
- an adversary who holds one record;
- one who holds none.

It also states that the composition thresholds tell an attacker which pairs of conditions blend which pairs of records. I checked that the midpoint and odd-cycle readings are correct linear algebra, given that the adversary knows which pair each midpoint came from.
**Evidence Anchor**: text: p. 9, Impact Statement "The results also have a dual use."

### W1: The one-query probability understates exposure under the cited adversary's threat model

**Problem**: The Impact Statement reports that, for the adversary of Carlini et al. (2023, Section 5.3), the exact field returns the target image "in one query" with median probability 0.93 at h = 4 and 0.15 at h = 6. I checked Carlini et al. (arXiv:2301.13188), Section 5.3. That attack draws 5,000 inpaintings per target and ranks them with a membership-inference score, so it is not a one-query attack.

Under positive priors, every label weight is strictly positive. Repeated queries therefore return the target with probability tending to one. The adversary can also identify it: it is the most frequent output, and if the atom includes the known half, that half matches. The 0.15 figure at h = 6 can be read as protection that the adversary named in the same sentence does not face.

The manuscript applies repeated-query reasoning to endpoint noise ("averaged away by repeated queries") but not to label noise.
**Evidence Anchor**: text: p. 9, Impact Statement "returns that image in one query with median probability 0.93 at h = 4 and 0.15 at h = 6"
**Why it matters**: Readers from privacy may take a larger bandwidth as a mitigation. Under the exact field it only changes how many queries the attack needs.
**Suggestion**: Add one sentence saying that the expected number of queries is 1/p_i(y). Report it, or the probability of recovery within n queries (for example n = 5000, matching Carlini et al.), next to the one-query median. State N and the pixel scale of h, so that the medians can be interpreted.
**Severity**: Minor
**Confidence**: 4 — core expertise: extraction threat models; Carlini et al. Section 5.3 read directly

### W2: Label noise moves exposure onto third parties rather than lowering it

**Problem**: The Impact Statement says that guidance raises the exposure of favoured records, "as label noise lowers it by spreading the weights". By (16), the weight that a query at y_i loses on record i goes to the verbatim records of other people whose labels lie near y_i. At h = 6, by the paper's own median, the inpainting query returns someone else's training image most of the time.

The statement is true of the queried record. For the people whose records are in the training set, however, label noise redistributes exposure rather than reducing it, and the copy share stays one, as the paper notes. The stakeholder who bears this cost is never named: the neighbour in label space.
**Evidence Anchor**: text: p. 9, Impact Statement "as label noise lowers it by spreading the weights (Theorem A.2)"
**Why it matters**: Data holders choosing h could read this as a privacy dial. In this model it is a dial that decides whose record leaks.
**Suggestion**: Rephrase as "label noise lowers the exposure of the queried record and raises that of records with nearby labels". Optionally give the median probability that a query at a training label returns a different record.
**Severity**: Minor
**Confidence**: 4 — core expertise: privacy harms of verbatim outputs; follows directly from (16)

### W3: The replication criteria and the "copy share" are not defined in the main text

**Problem**: Three places depend on three replication criteria: the significance paragraph on p. 2, §5.2 and the Impact Statement. The criteria are the ratio test of Yoon et al. (2023), SSCD copy detection (Pizzi et al., 2022) and the criterion of Carlini et al. (2023, Section 5.1). Their thresholds and directions are deferred to Table S9.

"Fail the ratio test" means "not flagged as a copy", but an adjacent reader can easily take "pass" to mean "safe". "Most still copy one image" is not quantified. The main text also does not say which criterion it treats as authoritative when they disagree.

The "copy share" means exact equality to an atom for the target, but a thresholded share for trained samplers. §1 says this ("measured at a threshold"), but in one clause only.
**Evidence Anchor**: absence: §5.2 and §1 "What the answer changes" — expected the thresholds, polarity and the fraction behind "most" for the three replication criteria; checked pp. 1–9, Table 3 (p. 14), Appendices A–E
**Why it matters**: The CIFAR-10 conclusion that trained networks fail the ratio test yet still copy cannot be judged from the submission. The paper's useful point that criteria disagree on blends is weaker without definitions.
**Suggestion**: Add to §5.2 a two-line definition of each criterion with its threshold and polarity. Give the fraction behind "most". Add "copy share" to the terms of §3 with its exact and thresholded forms.
**Severity**: Minor
**Confidence**: 4 — core expertise: copy-detection criteria; supplement not seen

### W4: The blend harm is not connected to the instance-encoding and reconstruction literature

**Problem**: The claim that "blends add a harm that verbatim outputs do not" is the threat studied for mixing-based instance hiding. InstaHide (Huang et al., 2020) released mixtures of records as a privacy mechanism. Carlini et al. (2021, "Is Private Learning Possible with Instance Encoding?") recovered the original images from such mixtures. The odd-cycle reading on p. 9 is a noiseless special case of that recovery. The adversary who holds one record is the informed adversary of Balle et al. (2022).

The manuscript cites none of these. The paper's point is still valid. However, its framing as a new kind of harm overstates novelty for privacy readers and misses established tools: mixture-unmixing attacks, and informed-adversary bounds.
**Evidence Anchor**: text: p. 9, Impact Statement "Blends add a harm that verbatim outputs do not"
**Why it matters**: Connecting to this literature would show privacy readers that blends are a known leakage channel, and that copy audits based only on nearest-neighbour ratios miss it.
**Suggestion**: Add one or two sentences to the Impact Statement citing the instance-encoding attacks and the informed-adversary model. Optionally suggest an audit check: for an output z, test whether 2z minus some training record is close to another training record.
**Severity**: Minor
**Confidence**: 4 — core expertise: reconstruction attacks; references verified on arXiv

### W5: "Averaged away by repeated queries" has no argument, and as stated it does not hold for a mixture

**Problem**: Proposition E.1 gives the endpoint law under endpoint noise as the mixture of N(a_i, ρ²I) with weights p_i(y). Averaging repeated outputs at one query converges to the mean x̄_h(y), a weighted average of records, not to the source record. Recovering a_i needs a clustering step. Clustering succeeds only when the separation between atoms is large relative to ρ, with a dependence on the dimension d. Appendix E argues only that "the nearest atom recovers the source location" for small noise, which assumes the atoms are known.

The statement also misses the natural link to differential privacy. Endpoint noise is an output perturbation. The Gaussian mechanism and its composition theorems are exactly the tools that quantify how privacy loss accumulates over repeated queries.
**Evidence Anchor**: text: p. 9, Impact Statement "which does not by itself hide the source record and is averaged away by repeated queries"
**Why it matters**: Deployers who consider noise injection need to know when it helps. Without the conditions, the sentence states as general a conclusion that holds only for small ρ.
**Suggestion**: Replace the sentence with "for ρ small relative to the atom separation, repeated outputs can be clustered by source and each cluster averaged". Cite Dwork & Roth (2014) for why unaccounted output noise yields no guarantee under repeated queries.
**Severity**: Minor
**Confidence**: 4 — core expertise: differential privacy; follows from (36)

### W6: The practical implication of "such a reduction comes from elsewhere" is not drawn, and the latent-diffusion transfer stops at latent codes

**Problem**: The paper shows that, under positive priors or identifying prompts, the limiting target still copies under randomised conditioning (the text-embedding-noise arm) or under guidance withheld early. Any measured reduction in copying must therefore come from the fit, the cutoff or the discretisation. The practical corollary goes unstated: these mitigations work because the network does not fit its target. Their effect could weaken as networks fit the target more closely.

The latent-diffusion transfer (Appendix C.1) is about the latent codes. For deployed latent models, the decoded output is the decoder's reconstruction of a training code, which matches the training image only up to autoencoder error. The sentence does not mention this.
**Evidence Anchor**: text: p. 9, Impact Statement "so such a reduction comes from elsewhere"
**Why it matters**: For model deployers this is the most actionable reading of the paper. It is currently implicit.
**Suggestion**: Add one sentence stating the corollary as a hypothesis for trained models. Note that the latent result returns training latent codes, whose decoding is a reconstruction.
**Severity**: Minor
**Confidence**: 3 — adjacent: mitigation evaluation; C.1 change of variables not verified in detail

### W7: "Fixed-step sampling is not a reliable mitigation" does not say what it would mitigate

**Problem**: The sentence follows the discussion of blends. Its evidence is one positive control: fixed-step RK4 ended at the blend in one parameterisation of the field and left it in another. A privacy reader may read it as a claim about copying in general. The evidence concerns only whether discretisation avoids a blend.
**Evidence Anchor**: text: p. 9, Impact Statement "Fixed-step sampling is not a reliable"
**Why it matters**: Deployers may draw a broader conclusion than one control supports.
**Suggestion**: Say "is not a reliable way to avoid the blend", and name the single positive control as the evidence.
**Severity**: Minor
**Confidence**: 3 — adjacent: numerical behaviour outside my core area

### W8: The main text is hard for adjacent-field readers to enter

**Problem**: The abstract and Table 1 pack many qualifiers into single sentences and cells:

- positive priors on a common finite support;
- bounded nonnegative schedules of bounded variation;
- half log-odds;
- hyperbolic profiles;
- three conditioning regimes.

The table's text layer is also fragmentary. The privacy-relevant reading of the results is given only in the Impact Statement, after the conclusion, and that is where most of the terms a privacy reader needs are defined.
**Evidence Anchor**: text: p. 1, Abstract "only reweight the training examples"
**Why it matters**: The paper's significance for memorisation and privacy researchers, a large part of the ICML readership, depends on their reaching that reading.
**Suggestion**: Add to §1 a two-sentence plain-language statement of what "only reweight" and "blend" mean for copying. Cut one regime column of Table 1 into a footnote.
**Severity**: Minor
**Confidence**: 3 — reading as an adjacent-field reader

### Detailed Comments

#### Assumption Audit

- **Explicit assumptions**: Assumption 1 (fixed data, linear interpolant, identifying labels) and positive priors are stated clearly. Their privacy relevance is also stated: labels are public when captions are released or when the label is part of the record.
- **Implicit assumptions**: The exposure readings assume a single query (W1). They measure exposure per queried record rather than per data subject (W2). They assume that the adversary knows which pair each midpoint came from. That last assumption is reasonable for composed identifying conditions, but it should be said.
- **Paradigmatic assumptions**: The paper treats replication as an exact-equality event at the target and as a threshold event for trained samplers. That is the right split. It needs the definitions in W3 to be usable by readers from privacy.

#### Cross-Disciplinary Connections

- **Parallel research**: Mixing-based instance hiding and attacks on it (W4). Informed-adversary reconstruction. Duplicate structure in CIFAR-10: Carlini et al. (2023) note that the training set has many duplicates.
- **Borrowing opportunities**: Gaussian-mechanism accounting for endpoint noise (W5). A pair-reconstruction audit check for blends (W4).
- **Methodological borrowing**: Report extraction as success within n queries, as extraction papers do, rather than as one-query probability (W1).

#### Practical Impact

- **Real-world application**: The clearest practical message is that label-level randomisation and early withholding of guidance do not change what the target copies (W6).
- **Implementation feasibility**: No recommendation is made that deployers would have to implement. This is appropriate for a theory paper.
- **Stakeholders**: The paper treats adversaries, label holders and deployers. Data subjects whose labels are near a queried label are not named (W2). Auditors who run copy-detection tests would benefit from an explicit note (W3, W4).

#### Broader Implications

- **Ethical dimensions**: The dual-use paragraph is proportionate. The thresholds are a recipe only for the exact target, and the paper says its trained networks miss the blends.
- **Social impact**: No personal data are used, and the statement says so.
- **Future directions**: Measure, on the trained CIFAR-10 U-Net, how often the inpainting adversary recovers the specific target record within n queries. This is the empirical counterpart of the 0.93 and 0.15 medians.

### Cross-Disciplinary Reading Recommendations

- Carlini et al. (2021), "Is Private Learning Possible with Instance Encoding?" (arXiv:2011.05315): recovers original images from mixtures released by an instance-hiding scheme. This is the closest prior treatment of the blend harm.
- Huang, Song, Li & Arora (2020), "InstaHide: Instance-hiding Schemes for Private Distributed Learning" (arXiv:2010.02772): the mixing scheme attacked above.
- Balle, Cherubin & Hayes (2022), "Reconstructing Training Data with Informed Adversaries" (arXiv:2201.04845): the informed-adversary model behind "an adversary who holds one of them".
- Dwork & Roth (2014), "The Algorithmic Foundations of Differential Privacy": the Gaussian mechanism and composition, for W5.
- Barz & Denzler, "Do We Train on Test Data? Purging CIFAR of Near-Duplicates" (arXiv:1902.00423): near-duplicate structure in CIFAR. It matters when interpreting ratio-test failures; see Question 3.
- Carlini et al. (2023), "Extracting Training Data from Diffusion Models" (arXiv:2301.13188), Sections 5.1 and 5.3: already cited. The threat model is relevant to W1.

### Questions for Authors

1. What is the probability that the inpainting adversary recovers its own target within n queries, for example n = 5000 as in Carlini et al. (2023), under the exact field? Is the same quantity available for your trained CIFAR-10 U-Net?
2. Do atoms in your label-noise CIFAR-10 setting contain the known half of the image? This decides whether the adversary can verify a returned record directly.
3. Are the 0.168 and 0.276 ratio-test failures concentrated on training images that have a near-duplicate in the training set? If so, failing the ratio test would reflect duplicate structure rather than generalisation, which is consistent with "most still copy one image".
4. For the odd-cycle reading, does the adversary need to know which pair of records each midpoint belongs to, and how would they learn it from the conditions they compose?

### Minor Issues

- Figure 4(a) (p. 20) cites "Thm 5.1(d)", "Thm 5.2(a), (c)", "Prop 5.5(b)" and "Thm 5.3(b)". The text numbers these results 4.1, 4.2, 4.5 and 4.3.
- Carlini et al. (2023, Section 5.3) mask the left half of the image; the manuscript's adversary holds the top half. Say that the threat model is adapted.
- "A record leaks when a sampler returns it, a copy, or a point from which it can be reconstructed" (p. 9): "reconstructed" needs a tolerance, for consistency with the threshold criteria of W3.

~~~yaml suggested-references
- title: "Is Private Learning Possible with Instance Encoding?"
  authors: ["Carlini, N.", "Deng, S.", "Garg, S.", "Jha, S.", "Mahloujifar, S.", "Mahmoody, M.", "Song, S.", "Thakurta, A.", "Tramer, F."]
  year: "2021"
  doi: null
  arxiv_id: "2011.05315"
- title: "InstaHide: Instance-hiding Schemes for Private Distributed Learning"
  authors: ["Huang, Y.", "Song, Z.", "Li, K.", "Arora, S."]
  year: "2020"
  doi: null
  arxiv_id: "2010.02772"
- title: "Reconstructing Training Data with Informed Adversaries"
  authors: ["Balle, B.", "Cherubin, G.", "Hayes, J."]
  year: "2022"
  doi: null
  arxiv_id: "2201.04845"
- title: "The Algorithmic Foundations of Differential Privacy"
  authors: ["Dwork, C.", "Roth, A."]
  year: "2014"
  doi: "10.1561/0400000042"
  arxiv_id: null
- title: "Do We Train on Test Data? Purging CIFAR of Near-Duplicates"
  authors: ["Barz, B.", "Denzler, J."]
  year: "2020"
  doi: null
  arxiv_id: "1902.00423"
- title: "Extracting Training Data from Diffusion Models"
  authors: ["Carlini, N.", "Hayes, J.", "Nasr, M.", "Jagielski, M.", "Sehwag, V.", "Tramer, F.", "Balle, B.", "Ippolito, D.", "Wallace, E."]
  year: "2023"
  doi: null
  arxiv_id: "2301.13188"
~~~
