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
trigger: "the transfer gap to systems where copying matters is acknowledged only briefly"

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Reviewer Identity

Peer Reviewer 3 (Cross-disciplinary / practical). Researcher in generative-model safety and privacy: training-data extraction, copy detection and replication measurement, and sampling-time mitigation. I read the proofs only at the level of their statements; my judgement of the mathematics is shallow, and I defer to the methodology and domain seats on it.

### Overall Recommendation

Major Revision (from this seat). The recommendation is driven by practical significance at a top ML venue, not by any error I found. The paper is unusually careful about what it does not claim, and most implications are already labelled as hypotheses. What keeps D4 at warn is the distance from class-conditional pixel-space EDM on CIFAR-10 to the latent, text-conditioned, guided systems where copying is an actual legal and privacy problem. That gap gets a list of planned experiments, not a discussion, and one sentence addressed to deployers says more than the swaps show.

### Confidence Score

4. I know the copying and extraction literature and the practical detection setting well. I am less able to judge Theorems 4.1 and 4.2 and the Heun certificate.

Confidence is an uncertainty/scope disclosure only; it never changes consensus counts, severity, decision bearing, or arbitration.

### Calibration Status

`NOT_CALIBRATED`

### Criterion-Bound Judgements

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D4 cross_disciplinary_relevance | Sprint contract D4 (high priority); seat configuration card focus items 1-3 | PARTLY_MEETS | `text: §7 "state as a hypothesis, not as a result"`; `table: Table 4 baseline AUC 0.990 vs C 0.983`; `absence: §6 — expected a latent or text-conditioned experiment; checked §5, §6, §7` | Mitigation implications are labelled as hypotheses and the detector comparison is fair. Transfer to latent and text-to-image diffusion is untested and barely discussed, and one deployer sentence generalises from an exact-field substitute to "a different field". | No venue CFP is bound (`criteria_binding_unavailable`); judged against general top-ML-conference practice | yes: sets D4 to warn, which is not a block |

### Summary Assessment

The paper asks when a trained diffusion sampler copies a training image. It swaps the trained denoiser for the exact empirical posterior mean partway through sampling, in both directions. Two findings matter to a privacy and safety reader. First, the training image is effectively "chosen" by σ ≈ 1, but whether the sampler lands on it is decided late, by the late field and by the state that field is handed. Second, the paper says plainly that its mechanistic quantity, the relative field error, does not detect copies better than the distance from the denoiser output to its nearest training image. I value that candour, and the comparison behind it is fair: same noise level, no later information, paired bootstrap, incremental logistic regression. The mitigation implications in the conclusion are labelled as hypotheses, as they should be.

The practical weakness is scope. Copying is a real concern in latent, text-conditioned, classifier-free-guided models trained on web-scale or small fine-tuning sets. Every swap here runs on pixel-space class-conditional CIFAR-10. The paper does not discuss whether the exact field can even be evaluated in those settings, which it can for a small fine-tuning set in latent space. The detector comparison reports AUC at about 50% prevalence, where a deployer needs the true-positive rate at very low false-positive rates. One sentence in the Implications paragraph reads as a result about sampling-time mitigation, but only the exact field, itself a memoriser, was swapped in. These points are fixable with rewriting plus one modest transfer experiment.

### S1: Mitigation implications are explicitly labelled as hypotheses

The conclusion separates what is tested from what is suggested, and names the cited mitigation methods (training-level exclusion, noisy-image training above a switch, late velocity damping) only as candidate places to act. This is the labelling my scoring plan asked for.
**Evidence Anchor**: text: §7 Implications "We therefore state as a hypothesis, not as a result, that methods against memorisation may act at two stages"

### S2: The comparison with the nearest-neighbour detector is fair and reported against the authors' own interest

The baseline is the distance from Dθ to its nearest training image at the same σ, using no later information. The comparison uses paired bootstrap intervals, is repeated at three off-atom thresholds, and adds a cross-validated incremental logistic regression. The authors report that the baseline wins (difference [0.004, 0.010]) and that the late-step comparison at σ = 0.002 is bookkeeping. A copy-detection reader can trust the negative result.
**Evidence Anchor**: table: Table 4 — AUC baseline / C 0.990 / 0.983 at threshold 1/3, paired difference [0.004, 0.010]

### S3: The audit-versus-deployment boundary is stated

The broader-impact statement says the relative error needs the training set and therefore suits a data-holder's audit, not a deployer without the data. It also disclaims formal privacy guarantees. That is the right threat-model framing.
**Evidence Anchor**: text: Broader impact statement "The relative error needs the training set and so suits audits rather than deployment"

### S4: The swap is a reusable interventional tool

Net→exact and exact→net at a swept level separate "which image" from "whether it lands" by intervention, not correlation. An auditor holding a fine-tuning set could reuse the protocol on other models.
**Evidence Anchor**: table: Table 1 — public model net→exact =L 0.896 at s = 1, exact→net off-atom 0.956 at s = 1

### W1: No evidence or feasibility discussion for latent and text-to-image diffusion, where copying matters

**Severity**: Major
**Evidence Anchor**: absence: §5–§7 and planned experiments — expected a latent-space or text-conditioned/guided swap experiment, or at least a discussion of whether the exact field and the two-decision picture carry over there; checked Abstract, §1, §2, §5.2–5.4, §6 items (v), (vii), (viii), §7, Broader impact statement
**Confidence**: 4 — direct expertise in replication measurement on text-to-image models

The documented copying cases (extraction from Stable Diffusion and Imagen; replication in LAION-trained models) involve three ingredients absent here: a VAE latent space, text conditioning that is often nearly identifying for duplicated captions, and classifier-free guidance. The planned items go to CelebA 32×32, guidance on class-conditional EDM, and ImageNet-64. None reaches a latent or text-conditioned model.

Your framework is closer to that setting than the paper says. Proposition 3.1's identifying-label case is the regime in which a memorised caption points the exact field at one image. The exact field over encoded latents is computable for a fine-tuning set of a few hundred to a few thousand images, and Liu et al. (2026), whom you cite, already work in latent space.

Minimum remedy: a paragraph in §6 or §7 on what transfers, what does not (the decoder, guidance, shared captions), and whether the exact field is computable there. Stronger option: run the two swap directions on a latent diffusion model fine-tuned on a small captioned set, where some prompts are known to be replicated. Without one of these, a top-ML reader from safety will see the result as specific to CIFAR-10.

### W2: One deployer sentence generalises from an exact-field substitute to "a different field"

**Severity**: Major
**Evidence Anchor**: text: §7 Implications "Swapping in a diﬀerent ﬁeld at sampling time, at the levels where the image is chosen, does not stop a memorising model from copying"
**Confidence**: 4 — the inference is about mitigation design, which is my area

The only field swapped in at the early levels is the exact field. The exact field is itself a perfect memoriser and hands the network a state already inside the basin of a training image. A deployer's sampling-time mitigation would swap in a generalising model, a perturbed field, or a noise injection. Each of those hands a different state. Your own window swaps show that landing depends on the handed state (Table 2, window (0.1, 0.5]), and Dodson et al. (2026), cited, report that exchanging two trained networks over σ ∈ [0.14, 8.4] removes copying.

This sentence sits just before the hypothesis label, so it is read as a tested result. Restrict it to "swapping in the exact field", or move it under the hypothesis label. If you can afford it, the obvious experiment is to swap the public model's denoiser into the 500-image model at s, in both directions. That is a cheap run with your existing code, and it is the experiment a deployer would actually want.

### W3: "Not a better detector" is judged by AUC at about 50% prevalence, not at the operating points that matter in practice

**Severity**: Minor
**Evidence Anchor**: table: Table 4 — AUC only (baseline / C 0.990 / 0.983) on the 2000-image model with 501 of 1000 samples off-atom; no TPR at fixed low FPR
**Confidence**: 4 — standard practice in extraction and membership evaluation

In deployed models copies are rare (on the order of a hundred in hundreds of millions of generations in Carlini et al., 2023). Detectors are compared by TPR at FPR of 1% or 0.1%, following the membership-inference convention. With both AUCs near ceiling, the ranking could differ in the low-FPR tail. Please add TPR at 1% and 0.1% FPR (or the low-FPR ROC on log axes) for the baseline, C and ϱ at σ = 0.585 and σ ≈ 1. Keep the "not a better detector" conclusion if it survives. It probably will, and the conclusion would then be stronger.

### W4: The copy criterion is pixel-space, within-class, and not mapped to standard replication measures

**Severity**: Minor
**Evidence Anchor**: text: Appendix D "Top-2 and non-pixel versions of =L cannot be computed from the stored outputs."
**Confidence**: 4 — copy-detection metrics are my area

The on-atom criterion d1/d2 < 1/3 searches only the training images of the sample's class (Algorithm 1, line 17). It resembles the relative-distance extraction criterion of Carlini et al. (2023), but the paper does not say so. A replication reader would also expect a perceptual or copy-detection descriptor (for example SSCD, as used by Somepalli et al.) as a robustness check. Table 13's four pixel criteria are good. Please (i) state the relation to the Carlini criterion, (ii) report the off-atom fraction once against all 50000 images (done for the inpainting runs in Appendix C, not for EDM), and (iii) store the features needed for one descriptor-based check in future runs.

### W5: The practically useful finding (copies are predictable at σ ≈ 1) is stated but not developed

**Severity**: Minor
**Evidence Anchor**: text: §7 "Which samples will copy can already be read at σ ≈ 1"
**Confidence**: 3 — practical judgement; the cost depends on the deployment setting

For a data holder this is an actionable result. A nearest-neighbour check on Dθ at σ ≈ 1 could flag likely copies after about 10 of 18 steps, and the sample could then be rejected and re-sampled, or diverted to a different late field. The paper presents it only as a baseline that beats its own quantity. One paragraph on the cost (one nearest-neighbour search per sample at an intermediate level, against post-hoc search on the output) and on what early flagging buys would give the D4 reader a concrete takeaway. That takeaway should still be labelled as untested.

### W6: The memorising exemplars lack the training choices deployed models use

**Severity**: Minor
**Evidence Anchor**: text: §6 Scope of the experiments "not a contrast in training-set size alone"
**Confidence**: 3 — practical reading of a point the methodology seat owns

The memorising models were trained without augmentation and the public model with it, which the paper acknowledges. From a deployer's side the question is whether augmentation, deduplication or caption variation alone moves a model from "lands from every swap level" to "fails to land". These are exactly the levers practitioners already use. Item (vi) mentions one augmented model. Please make clear in §7 that the deployer implications rest on this confounded contrast.

### Detailed Comments

#### Assumption Audit

- **Explicit assumptions**: The exact field needs the training set, the theory is conditional on trajectory error, and the swaps use one deterministic sampler and one latent seed. All are stated in §6.
- **Implicit assumptions**: (a) The class label is the conditioning that matters. In text-to-image models the caption plays this role and is often nearly unique, which moves the system toward the identifying-label regime where the exact field points at one image. (b) "Copy" means near-identity in pixels to a single training image. Practical replication concerns also include partial copies, style or object replication and template copies, which a d1/d2 criterion does not see. (c) Deterministic Heun sampling. Deployed systems often use stochastic or few-step samplers and distilled models, whose late field differs.
- **Paradigmatic assumptions**: Memorisation is framed as a property of the field's error relative to the exact empirical field. Privacy work frames it as an adversary's advantage. The paper rightly disclaims differential privacy, but it could say that its "landing" corresponds to the extraction threat, not to membership inference.

#### Cross-Disciplinary Connections

- **Parallel research**: Extraction (Carlini et al., 2023) and replication measurement (Somepalli et al., 2023a, 2023b). The second Somepalli paper attributes copying in fine-tuned text-to-image models largely to caption duplication and conditioning specificity. Wen et al. (2024), cited, detect memorised prompts from the magnitude of the text-conditional prediction early in sampling, which parallels your "chosen early". Making this parallel explicit would link your σ ≈ 1 result to a detector practitioners already use.
- **Borrowing opportunities**: Low-FPR evaluation from membership inference (W3). Descriptor-based copy detection, for example SSCD (Pizzi et al., 2022), as a robustness check (W4).
- **Methodological borrowing**: The swap protocol transfers directly to "trained model A ↔ trained model B" swaps, which is the deployable form (W2), and to latent models fine-tuned on small captioned sets (W1).

#### Practical Impact

- **Real-world application**: Today the immediate use is in audits by a data holder: explaining why a given sample copied, and flagging likely copies at an intermediate step. Neither yields a deployable mitigation yet, and the paper says so, apart from the W2 sentence.
- **Implementation feasibility**: The exact field costs one pass over the training set of the class at every evaluated level. That is feasible for CIFAR-scale or fine-tuning-scale data and infeasible for web-scale pretraining sets without approximate nearest-neighbour retrieval. Please state this cost.
- **Stakeholders**: Owners of fine-tuning datasets (artists, medical-imaging sites) are the realistic auditors who hold the training set. Framing the audit use for them would make the practical section concrete.

#### Broader Implications

- **Ethical dimensions**: The broader-impact statement is adequate. No dual-use concern beyond the existing extraction literature: the method needs the training set.
- **Social impact**: The "chosen early, landed late" picture may inform copyright discussions about where in generation copying is decided. The authors should keep the CIFAR-10 scope visible wherever that reading could be drawn.
- **Future directions**: Latent fine-tuning swap (W1), trained-model swaps (W2), low-FPR detection (W3), augmentation and deduplication contrasts (W6).

#### Note on the 9-page conference cut (for the editor seat; no score from me)

From the practical side the main text must keep Figure 1, Table 1 and Figure 6 (the two swap directions), the Table 2 exact→net rows, the "Not a better detector" paragraph with Table 4, and the full Limitations scope paragraph. Section 5.1 (EXP-1 and inpainting collapse), Theorem 4.2 and the Heun certificate can move to the appendix without hurting the practical message. If the cut removes the scope caveats instead, the W1 and W2 concerns get worse.

### Cross-Disciplinary Reading Recommendations

- Carlini et al., "Extracting Training Data from Diffusion Models" (USENIX Security 2023): the relative-distance extraction criterion that your d1/d2 criterion resembles, and low-prevalence evaluation.
- Somepalli et al., "Diffusion Art or Digital Forgery? Investigating Data Replication in Diffusion Models" (CVPR 2023): descriptor-based replication measurement (SSCD).
- Somepalli et al., "Understanding and Mitigating Copying in Diffusion Models" (NeurIPS 2023): caption specificity and duplication as drivers of copying, and the analogue of your identifying-label regime.
- Pizzi et al., "A Self-Supervised Descriptor for Image Copy Detection" (CVPR 2022): the SSCD descriptor for a non-pixel copy criterion.
- Carlini et al., "Membership Inference Attacks From First Principles" (IEEE S&P 2022): the TPR-at-low-FPR convention for W3.
- [UNVERIFIED] search lead: work on cross-attention-based detection and mitigation of memorisation in text-to-image diffusion (2024), as further evidence that the decision is visible early in text-conditioned sampling.

~~~yaml suggested-references
- title: "Extracting Training Data from Diffusion Models"
  authors: ["Carlini, N.", "Hayes, J.", "Nasr, M.", "Jagielski, M.", "Sehwag, V.", "Tramèr, F.", "Balle, B.", "Ippolito, D.", "Wallace, E."]
  year: "2023"
  doi: null
  arxiv_id: "2301.13188"
- title: "Diffusion Art or Digital Forgery? Investigating Data Replication in Diffusion Models"
  authors: ["Somepalli, G.", "Singla, V.", "Goldblum, M.", "Geiping, J.", "Goldstein, T."]
  year: "2023"
  doi: null
  arxiv_id: "2212.03860"
- title: "Understanding and Mitigating Copying in Diffusion Models"
  authors: ["Somepalli, G.", "Singla, V.", "Goldblum, M.", "Geiping, J.", "Goldstein, T."]
  year: "2023"
  doi: null
  arxiv_id: "2305.20086"
- title: "A Self-Supervised Descriptor for Image Copy Detection"
  authors: ["Pizzi, E.", "Roy, S. D.", "Ravindra, S. N.", "Goyal, P.", "Douze, M."]
  year: "2022"
  doi: null
  arxiv_id: "2202.10261"
- title: "Membership Inference Attacks From First Principles"
  authors: ["Carlini, N.", "Chien, S.", "Nasr, M.", "Song, S.", "Terzis, A.", "Tramèr, F."]
  year: "2022"
  doi: null
  arxiv_id: "2112.03570"
- title: "Detecting, Explaining, and Mitigating Memorization in Diffusion Models"
  authors: ["Wen, Y.", "Liu, Y.", "Chen, C.", "Lyu, L."]
  year: "2024"
  doi: null
  arxiv_id: null
~~~

### Questions for Authors

1. Is the exact field computable for a latent diffusion model fine-tuned on a few hundred captioned images, and do you expect the two decisions to separate there? What breaks first: the decoder, guidance, or shared captions?
2. If the early field is a trained generalising model (for example the public model) instead of the exact field, does the 500-image model still land from every swap level?
3. At 1% and 0.1% FPR, does the nearest-image baseline still dominate C and ϱ?
4. How many EDM off-atom samples become on-atom, or the reverse, when the nearest-neighbour search covers all 50000 training images instead of the class?

### Minor Issues

- The flight analogy in §1 is helpful. Consider using the same words ("chosen", "landed") in the Table 1 and Table 2 captions.
- "Deployer" is used in §7 for a party that, in the next sentence, holds the training set. Distinguish "model deployer" from "data-holding auditor".
