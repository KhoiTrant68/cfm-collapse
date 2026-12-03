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
trigger: "audit recommendations whose novelty over standard practice or feasibility for the auditing party is not argued"

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Reviewer Identity

Peer Reviewer 3 (Perspective). A machine-learning privacy and security researcher working on training-data extraction and membership inference against diffusion models, and on empirical privacy auditing. I read the paper from the auditor's and attacker's side: threat model, baselines, and whether the result changes audit practice. I do not engage with the ODE theory or the proofs, and I may undervalue the paper's contribution to the science of generalisation, which is not my field.

### Overall Recommendation (perspective remit only)

Major Revision. This covers only the adjacent-field framing. It is not an editorial decision, and the scientific core falls outside my remit.

### Confidence Score

4. I am confident on the audit and membership-inference framing, and I have not assessed the theory.

### Calibration Status

`NOT_CALIBRATED`

### Criterion-Bound Judgements

No criteria binding was resolved; these rows use the contract dimension D4 and my configuration card only. They make no claim of conformance with venue criteria.

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Significance and impact for adjacent (privacy/audit) readers | contract D4; seat card focus 1 | PARTLY_MEETS | see W1 | The control fixes a real confound in hybrid-sampler readouts. The audit message it yields is the standard member/non-member baseline, and the paper does not say what it adds to that baseline. | I may undervalue the non-audit scientific contribution | yes: it drives the D4 warn |
| Scope of privacy-relevant claims | contract D4; seat card focus 2 | PARTLY_MEETS | see W2, W3 | The limitations are honest. The broader-impact text does not carry them over to the deployed models it implicitly addresses. | none identified | yes: one input to the warn |
| Positioning against membership inference and extraction | contract D4; seat card focus 3 | PARTLY_MEETS | see W4 | The paper cites the relevant work, but it never measures the seen-minus-unseen gap as a membership signal. | I did not check the citations systematically (Reviewer 2's job) | no: the fix is a textual repair |
| Methodological rigour, argument coherence, writing | other seats | NOT_ASSESSED | — | outside my remit | — | no |

### Summary Assessment

The paper swaps the trained EDM denoiser for the exact empirical posterior mean partway through sampling, in both directions. It builds the exact field once from training images and once from images the model never saw, and asks which parts of the early choice and the late landing belong to the training set. Its strongest message for my community is negative and useful. A readout computed only against training images can look like memorisation on a model that treats unseen images the same way. The paper also says plainly that its relative-error quantity is not a better copy detector than the distance to the nearest image. From the auditor's side, three problems stand out. First, the practical recommendation in the broader-impact text ("compare against held-out images") is what membership inference has always done, and the paper does not say what its exact-field audit adds. Second, the copy criterion is a pixel-space near-exact ratio, and the authors cannot recompute it with non-pixel metrics from their stored outputs. So the reading that the public model treats seen and unseen images the same does not cover partial or structural replication, which is where copying harms people. Third, the setting (32x32, class-conditional, unguided, deterministic, curated and de-duplicated subsets) is far from the latent text-to-image models where copying matters. The limitations section says so, but the broader-impact paragraph does not inherit the caveat. The paper also has an underused result: the 2000-image model, half of whose samples are new, still treats its training images differently. For auditors this is the most transferable finding, and the paper does not draw it out. All of my concerns can be fixed by rescoping the text and adding modest analyses.

### S1: The unseen-image control fixes a real confound in swap and hybrid-sampler readouts

Earlier hybrid samplers read their swaps only against training images. Building the exact field from unseen images of the same distribution shows that the public model's early choice and late landing are generic. To me this is the same move as requiring a non-member baseline in a membership-inference evaluation, and the paper applies it correctly to a newer kind of measurement.
**Evidence Anchor**: text: §7, l.308 "the control with unseen images is what makes it a statement"

### S2: The paper does not oversell detection, which is rare and helpful for auditors

The authors compare their mechanistic quantity (relative error, late contraction) with a simple nearest-image baseline and report that the baseline is at least as good. Auditors are routinely handed mechanistic signals that turn out to be dominated by a simple baseline, so this disclosure is valuable.
**Evidence Anchor**: text: §1, l.61 "We do not claim a better detector of memorisation."

### S3: Training-set specificity without wholesale copying (2000-image model)

On the 2000-image model, about half of whose samples are new, net→exact settles on training images far more often than on unseen ones at s = 5. That model also lands on its training images from every swap level, but on unseen ones only from s = 0.23. From a privacy perspective, a model can pass a copy-rate audit and still treat its members distinctively. This is exactly why copy-rate audits and membership audits are not interchangeable.
**Evidence Anchor**: table: Table 3, row "2000" (=L at s = 5: seen 0.558 vs unseen 0.294; half land from s: seen ≥5 vs unseen 0.23)

### W1: The central audit recommendation is the standard membership-inference baseline, and what the exact-field audit adds is not argued

**Problem**: The broader-impact statement turns the paper into two practical recommendations. The first is that audits should compare against held-out images. In membership inference and in extraction evaluations, member versus non-member comparison is the defining baseline, not a new requirement. The second is that a training-set holder should use the distance from the denoiser output to the nearest training image. That recommendation is tested on one CIFAR-10 2000-image model, and only against the paper's own relative error. It is not compared with established extraction and replication detectors (Carlini et al. 2023; Somepalli et al. 2023; Wen et al. 2024). Section 1 also says this distance is untested as a sampling-time flag, yet the broader-impact text says audits "should use" it.
**Evidence Anchor**: text: Broader impact statement, l.474 "audits should compare"
**Why it matters**: A practitioner who already runs member/non-member comparisons and nearest-neighbour replication checks would, as written, do nothing differently. The adjacent-field significance is therefore smaller than the broader-impact framing suggests.
**Suggestion**: Say explicitly that held-out comparison is standard in membership inference. Then name what the exact-field swap gives that a black-box comparison cannot, namely that it locates the noise level at which training-set specificity appears. That location could inform where a mitigation such as guidance scheduling or noise-level-restricted training should act. Present the nearest-image recommendation as a hypothesis for audits rather than a prescription, or compare it on the same samples with at least one standard detector.
**Severity**: Major
**Confidence**: 4 — core expertise: membership inference and extraction auditing

### W2: The pixel-space near-exact copy criterion limits the privacy reading of the public-model result

**Problem**: On-atom means a pixel-space ratio d1/d2 below 1/3 to the nearest training image of the class. The headline reading is that the public model's early choice and late landing are generic, with no copies. That reading is established only for near-exact pixel copies, and the authors state that non-pixel variants cannot be computed from the stored outputs. Partial, structural or semantic replication is not measured: crops, recompositions, style or layout copies, the kind Somepalli et al. found with feature-space descriptors. Kaiser and Kollmann (2026) is cited only for a denoising gap, not for structural memorisation.
**Evidence Anchor**: text: Appendix E, l.1287 "Top-2 and non-pixel versions of =L cannot be computed from the stored"
**Why it matters**: The broader-impact text speaks about consequences for sensitive data. A reader in my field will take "the public model behaves the same on both sets" to mean no training-set-specific replication, but the evidence supports only no pixel-level copying.
**Suggestion**: At least, restrict the privacy-facing sentences to near-exact pixel copies. Better, rerun the =L and landing readouts with one feature-space similarity (for example, a copy-detection descriptor) for the public and 2000-image models, and report whether the seen-minus-unseen gap reappears under it.
**Severity**: Major
**Confidence**: 3 — adjacent expertise: replication metrics, without rerunning the analysis

### W3: The broader-impact text does not inherit the setting limits that matter for real-world copying harm

**Problem**: All swaps use 32x32 CIFAR-10, a class-conditional, unguided, deterministic 18-step Heun sampler, and curated class-balanced subsets with no deliberate duplication. Copying that causes harm has been documented mainly in latent text-to-image models with classifier-free guidance and stochastic samplers. There it is driven largely by duplicated training images and specific captions (Carlini et al. 2023; Somepalli et al. 2023b), which is a different regime from memorising a small subset outright. Guidance appears only as future work in Appendix A.7(vii). The limitations section is candid, but the broader-impact paragraph speaks about audits in general.
**Evidence Anchor**: text: §5.2, l.253 "All swaps use one dataset, one deterministic sampler and the 18-step schedule"
**Why it matters**: Whether the seen-minus-unseen gap survives guidance, latent coordinates and duplicated data is the question that decides whether the paper changes audit practice.
**Suggestion**: Add one sentence to the broader impact that scopes the audit implications to this setting. Name guidance (Jain et al. 2025, already cited), duplication and latent-space models as the untested factors. A small experiment that duplicates a handful of images within a large subset would connect the result directly to the extraction literature.
**Severity**: Minor
**Confidence**: 4 — core expertise: extraction attacks on text-to-image models

### W4: The seen-minus-unseen gap is a membership signal, and the dual-use claim is asserted without measuring it

**Problem**: Table 18 shows that =L at s = 1 falls by 9.8 to 13.6 points from seen to unseen on the 500-image models, and by 12.6 on the 2000-image model. This is a population-level membership signal. The broader-impact text says the comparison adds little to existing membership-inference attacks, but it gives no per-sample attack, no calibration, and no comparison with reconstruction-based membership inference (Matsumoto et al. 2023; Duan et al. 2023; Kong et al. 2024). The usual metric would be TPR at low FPR (Carlini et al. 2022). An attacker with white-box denoiser access and a candidate set could build the exact field from the candidates, which is the threat model of several of those cited attacks.
**Evidence Anchor**: text: Broader impact statement, l.478 "it adds little to existing membership-inference attacks, which need no exact field"
**Why it matters**: The dual-use assessment is plausible but unsupported, and it rests on a threat model the paper never states.
**Suggestion**: State the threat model (white-box denoiser, candidate set). Either soften the claim to an untested expectation, or add one small per-sample evaluation on the 2000-image model: a score from the swap readout against one reconstruction-based membership-inference score, reported as TPR at 1% FPR.
**Severity**: Minor
**Confidence**: 4 — core expertise: membership-inference evaluation

### W5: The held-out set for the public model is the CIFAR-10 test set, which contains near-duplicates of training images

**Problem**: The unseen reference for the public model is the CIFAR-10 test set. That set is known to contain near-duplicates of training images (Barz and Denzler 2020). Unseen images for the subset models come from CIFAR-10 training images outside the subset, and these can also near-duplicate subset images. In membership-inference practice, a contaminated non-member set biases the comparison toward finding no difference.
**Evidence Anchor**: text: §5.2, l.211 "for the public model the 10000 test images, against 1000 of its training images"
**Why it matters**: The effect is probably small, since a few percent of images cannot explain a gap of zero. But it is the first objection an auditor will raise against "no difference on the public model", and the paper's own message is to compare against held-out images.
**Suggestion**: Repeat the public-model control with the de-duplicated test set (ciFAIR-10) or with near-duplicates removed by a pixel or feature threshold, and report the change.
**Severity**: Minor
**Confidence**: 3 — known dataset property; impact on these numbers not checked

### W6: Auditing with the exact field is feasible only for the training-set holder, and this limit is stated but not worked through

**Problem**: The paper notes that only a party holding the training set can evaluate the exact field. It does not discuss which audit actors that leaves out: rights-holders and regulators without full data access. It also does not discuss the cost of a posterior mean over millions of images per condition in a latent model.
**Evidence Anchor**: text: §1, l.65 "which only a party holding the training set can evaluate"
**Why it matters**: It limits the practical reach of the audit recommendation to internal, first-party audits.
**Suggestion**: Add a sentence on who can run the audit. Also say whether an approximate exact field restricted to k nearest neighbours, or to a rights-holder's own images against a matched unseen set, would preserve the control.
**Severity**: Minor
**Confidence**: 4 — core expertise: audit threat models

### W7: The checklist justification for broader impacts misdescribes the broader-impact text

**Problem**: Checklist item 10 says the statement covers "that the relative error suits audits rather than deployment". The statement itself recommends the nearest-image distance over the relative error.
**Evidence Anchor**: text: NeurIPS checklist item 10, l.1617 "that the relative error suits audits rather than deployment"
**Why it matters**: It is a small inconsistency, but it sits on the one surface that ethics reviewers read.
**Suggestion**: Align the justification with the statement. Separately, the Safeguards answer [N/A] is defensible for small CIFAR-10 models, but one sentence noting that the released swap code applies to any model whose training set is available would be more accurate.
**Severity**: Minor
**Confidence**: 5 — direct textual comparison

### Detailed Comments

#### Assumption Audit
- **Explicit assumptions**: The paper assumes the exact field is computable, which holds only for the training-set holder and for small data, and it scopes this honestly in Section 6. It assumes held-out images are drawn from the same law as the training images (l.293–294). Membership-inference work treats this as the key validity condition, and W5 tests it.
- **Implicit assumptions**: "Copy" means a near-exact pixel copy, and its absence is read as no training-set-specific replication (W2). Memorisation is also treated as a property of small training sets rather than of duplicated or long-tail items in large ones (W3).
- **Paradigmatic assumptions**: The paper defines memorisation geometrically, as landing on an atom. The privacy literature defines it by distinguishability, either membership or extraction under a stated threat model. The 2000-image result (S3) is where the two definitions come apart, and the paper would gain from saying so.

#### Cross-Disciplinary Connections
- **Parallel research**: Empirical privacy auditing compares member and non-member distinguishability at controlled insertion rates (Jagielski et al. 2020). A canary design, inserting known duplicated images at controlled multiplicity into a subset, would map the swap readout onto auditing practice.
- **Borrowing opportunities**: Report membership-style metrics such as TPR at low FPR for the seen-minus-unseen readout. Use a copy-detection feature space alongside the pixel ratio.
- **Methodological borrowing**: Paired member/non-member sets with near-duplicates removed, as is standard in recent membership-inference evaluations, which also warn about distribution shift between the two sets.

#### Practical Impact
- **Real-world application**: The swap could help a model developer locate the noise levels at which their model starts to treat training data specially. That would inform where mitigations such as noise-level-restricted training or guidance scheduling should act. The paper mentions this use (Appendix A.1) but does not develop it.
- **Implementation feasibility**: It is limited to first-party audits with full data access (W6).
- **Stakeholders**: The data subjects and rights-holders whose images are copied do not appear. They care about partial and semantic replication (W2), not only exact copies.

#### Broader Implications
- **Ethical dimensions**: The dual-use statement is reasonable in spirit but unmeasured (W4). The safeguards answer is defensible.
- **Social impact**: The negative result on the public model could be misread as "large curated models do not memorise". It needs the scoping in W2 and W3.
- **Future directions**: Repeat the seen-minus-unseen control on a guided latent model with deliberately duplicated items, and under a feature-space copy metric.

### Cross-Disciplinary Reading Recommendations
- Carlini et al. (2022), membership-inference evaluation at low false-positive rates. It sets the metric I ask for in W4.
- Jagielski, Ullman and Oprea (2020), empirical auditing of differentially private training. It is the model for a canary-style audit design.
- Barz and Denzler (2020), near-duplicates between the CIFAR train and test splits. It bears on the held-out control (W5).
- Somepalli et al. (2023b), on how duplication and captions drive copying in text-to-image models. It defines the regime the paper does not test (W3).
- Carlini et al. (2023) and Somepalli et al. (2023), already cited. They are the detectors the nearest-image recommendation should be compared with (W1).
- Webster (2023), on reproducible extraction from diffusion models [UNVERIFIED metadata; treat as a search lead].
- Das, Zhang and Tramèr (2024), on blind baselines and distribution shift in membership-inference evaluations [UNVERIFIED metadata; treat as a search lead].

~~~yaml suggested-references
- title: "Membership Inference Attacks From First Principles"
  authors: ["Carlini, N.", "Chien, S.", "Nasr, M.", "Song, S.", "Terzis, A.", "Tramer, F."]
  year: "2022"
  doi: null
  arxiv_id: "2112.03570"
- title: "Auditing Differentially Private Machine Learning: How Private is Private SGD?"
  authors: ["Jagielski, M.", "Ullman, J.", "Oprea, A."]
  year: "2020"
  doi: null
  arxiv_id: "2006.07709"
- title: "Do We Train on Test Data? Purging CIFAR of Near-Duplicates"
  authors: ["Barz, B.", "Denzler, J."]
  year: "2020"
  doi: "10.3390/jimaging6060041"
  arxiv_id: "1902.00423"
- title: "Understanding and Mitigating Copying in Diffusion Models"
  authors: ["Somepalli, G.", "Singla, V.", "Goldblum, M.", "Geiping, J.", "Goldstein, T."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "Extracting Training Data from Diffusion Models"
  authors: ["Carlini, N.", "Hayes, J.", "Nasr, M.", "Jagielski, M.", "Sehwag, V.", "Tramer, F.", "Balle, B.", "Ippolito, D.", "Wallace, E."]
  year: "2023"
  doi: null
  arxiv_id: "2301.13188"
- title: "Diffusion Art or Digital Forgery? Investigating Data Replication in Diffusion Models"
  authors: ["Somepalli, G.", "Singla, V.", "Goldblum, M.", "Geiping, J.", "Goldstein, T."]
  year: "2023"
  doi: null
  arxiv_id: "2212.03860"
- title: "A Reproducible Extraction of Training Images from Diffusion Models"
  authors: ["Webster, R."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "Blind Baselines Beat Membership Inference Attacks for Foundation Models"
  authors: ["Das, D.", "Zhang, J.", "Tramer, F."]
  year: "2024"
  doi: null
  arxiv_id: null
~~~

### Questions for Authors
1. What does an exact-field swap audit tell a training-set holder that a black-box member/non-member comparison, such as a reconstruction-error membership attack, cannot? Is that the noise level at which specificity appears?
2. On the 2000-image model, how well does the seen-minus-unseen readout separate members from non-members per sample, at low false-positive rates?
3. Does the public model's equality of seen and unseen hold under a feature-space copy metric, and after removing near-duplicates from the CIFAR-10 test set?
4. Would you expect the gap to survive classifier-free guidance, and why? Appendix A.7(vii) lists guidance but gives no expectation.

### Minor Issues
- The broader-impact statement sits after the references. A one-line pointer to it from Section 6 would help adjacent readers who skip to the end of the main text.
- "Audit" is used both for copy detection and for membership; one sentence separating the two would help privacy readers.
