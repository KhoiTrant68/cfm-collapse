# Perspective Review Report (Peer Reviewer 3)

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
trigger: "definitions or scope limits that an outside reader needs appear only in appendices"

Basis. No block condition of my Phase 1 plan is met:
- The privacy readings of the exact field are correct. I re-derived the membership-test, differential-privacy, effective-number and odd-cycle statements of App. A.1.
- They are kept apart from claims about trained or deployed samplers.
- The replication instruments are calibrated on held-out non-members and applied consistently.
- The dual use is acknowledged.

The warn rests on gaps that clarification, reframing or citation can repair without new results:
- The thresholds, false-positive rates, test polarity and scope limit behind the main-text replication claims sit only in the appendices (W1).
- The worst-case exposure derived in App. A.1 does not reach the Impact Statement (W5).

The same warn trigger also covers the following, under its other clauses:
- the leak and blend-harm claims name no access model (W2);
- reconstruction and instance-encoding literature is missing (W6);
- the whole-image copy measurement has a confound (W3);
- one non-transfer claim is unmeasured (W4).

W3 and W4 can be repaired by qualification alone, though a short recomputation from the stored samples would settle them.

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Reviewer Identity
I am a researcher in privacy and security of machine learning. I specialise in training-data extraction, membership inference and copy detection for image generative models, and I have a working knowledge of differential privacy. I read this paper as an outsider to flow-matching theory: I did not verify the dynamical-systems proofs and take the theorems as stated. My comments concern how the results read for privacy and copy-detection readers, and what the results enable.

### Overall Recommendation
Minor Revision

### Confidence Score
4

Confidence is an uncertainty and scope disclosure only; it never changes consensus counts, severity, decision bearing or arbitration. It is 4 within the privacy, membership-inference and copy-detection remit. I claim no confidence about the proofs.

### Calibration Status
`NOT_CALIBRATED`

Seat reports always emit `NOT_CALIBRATED`: the final panel topology is not knowable until every seat has completed.

### Criterion-Bound Judgements
No formal venue criteria were bound for this panel (`criteria_binding_unavailable`), so no row claims conformance with venue criteria. The rows below use the sprint contract and my reviewer card.

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D4 cross_disciplinary_relevance, overall | Sprint contract reviewer/reviewer_full/v2, D4, and this seat's Phase 1 plan | PARTLY_MEETS | S1 to S6; W1 to W8 | Readings correct and scoped; communication gaps repairable without new results | Proofs not verified; trained-network samples not inspected | yes: the seat's only scored dimension (warn) |
| D4.1 Privacy readings of the exact field (membership test, DP bound, effective number, reconstruction) | Reviewer card 4, focus item 1 | MEETS | S3 `text: App. A.1, p. 17` | TPR-at-zero-FPR and (ε, δ) statements correct; adversary named | The sharper δ = 1 consequence is optional (Minor Issues) | no |
| D4.2 Consistency and calibration of replication criteria | Reviewer card 4, focus item 2 | PARTLY_MEETS | S5 `table: Table 9`; W1 `text: §7, p. 8`; W3 `text: App. F.1, pp. 73–74`; W7 `text: App. A.1, p. 17` | Held-out calibration and consistent use; thresholds missing from main text; whole-image instruments under half conditioning | Size of the W3 confound cannot be determined from the submission | yes |
| D4.3 Where failures lie, non-member controls, conclusions within measurement | Reviewer card 4, focus item 3 | PARTLY_MEETS | S4 `text: App. F.1, p. 75`; W4 `text: App. A.1, p. 17`; W8 `text: §1, p. 2` | Strong controls and explicit negatives; one unmeasured transfer claim; one implicitly scoped attribution | none identified | yes |
| D4.4 Stakeholders and dual use | Reviewer card 4, focus item 4 | PARTLY_MEETS | S6 `text: Impact Statement, p. 9`; W2 and W5 `text: Impact Statement, p. 9`; W6 `absence: A.1, A.2, Impact Statement` | Dual use acknowledged and proportionate; access model and worst case missing; reconstruction literature missing | none identified | yes |
| D1, D2, D3, D5, D6 | Sprint contract, other seats' dimensions | NOT_ASSESSED | — | Not eligible for this seat | — | no |

### Summary Assessment
The paper asks which sampling interventions keep the exact conditional flow-matching field on its training set, and it draws privacy consequences from the answer (Impact Statement; App. A.1). From a privacy standpoint they are mostly right and well fenced:
- It keeps the regression target apart from trained samplers.
- It reads the endpoint weight correctly as the true-positive rate, at zero false-positive rate, of a one-query exact-match membership test, and derives the matching differential-privacy bound.
- It warns that an atomless law is no evidence against replication.
- It calibrates its replication instruments on 10000 held-out non-members and collects them in one glossary.
- It acknowledges dual use.

What falls short is mostly communication and framing:
- The main text states copy conclusions whose thresholds, false-positive rates and test polarity appear only in the appendices (W1).
- The leak and odd-cycle claims name no access model (W2).
- The whole-image copy measurement does not control for the half image supplied by the query (W3).
- One claim that results do not transfer to trained networks is unmeasured (W4).
- The Impact Statement presents label noise as lowering exposure, while its appendix shows that a label holder who chooses the query can still drive the exposure of every record in the draw to one (W5).
- Prior work on reconstruction from image mixtures is not cited (W6).

Clarification, reframing or citation can repair each gap. This seat therefore scores D4 as warn and recommends a minor revision.

### Strengths
1. **S1: The regression target is kept apart from trained samplers.** The introduction reports non-transfer as "a scope result and a limitation". App. A.1 opens every privacy statement by restricting it to the exact field. The Impact Statement repeats that nothing is shown for trained image models or deployed samplers. This is the separation a privacy reader most needs, and the paper keeps it throughout.
   **Evidence Anchor**: text: App. A.1, p. 16 "Every statement below concerns the exact field, not a trained model."
2. **S2: An atomless law is not treated as safe.** Section 6 states that a regular learned field without atoms can still put almost all its mass near the training examples. This is the correct reading of continuous output for replication audits, and it is often missed.
   **Evidence Anchor**: text: §6, pp. 7–8 "Nor is an atomless law evidence" and "against replication: it can put almost all its mass within any"
3. **S3: The membership and differential-privacy translation is correct and considers an adaptive adversary.** App. A.1 reads the self-weight as the true-positive rate, at zero false-positive rate, of a one-query exact-match test, and derives δ ≥ max_i p_i(y) ≥ 1/N from the DP definition; I re-derived both. It also states the effective number of records with its bound, and gives the multi-query and chosen-query (hull-vertex) cases.
   **Evidence Anchor**: text: App. A.1, p. 17 "is also the true-positive rate, at zero false-positive rate, of a one-query membership test by an adversary who holds"
4. **S4: Non-member controls and honest negatives.** F.1 scores 10000 test images with the same instruments and finds that failing the ratio test does not make an image new. It concedes that the pair-average statistic "does not show that the samples are composites of two records", and that the null does not control for blur.
   **Evidence Anchor**: text: App. F.1, p. 75 "Non-member controls. The 10000 CIFAR-10 test images are in no training draw. Scored with the same instruments"
5. **S5: One glossary with calibrated thresholds.** Table 9 defines copy, leak, exposure, ratio test, extraction and SSCD copy in one place. It gives held-out false-positive rates for each threshold, separates "exposure" from canary exposure, and warns that "a share reported under one of them holds at its threshold only".
   **Evidence Anchor**: table: Table 9 (App. F.1, p. 74), rows Exposure, Ratio test, Extraction and SSCD copy
6. **S6: A proportionate dual-use statement.** The Impact Statement names the inpainting adversary of Carlini et al. (2023, Sec. 5.3), guidance as a lever on exposure, and blends as an added harm. It bounds each claim to the exact field, and it points to private training for formal guarantees.
   **Evidence Anchor**: text: Impact Statement, p. 9 "The results also have a dual use." and "This risk is not shown for deployed samplers:"

### Weaknesses
All weaknesses below are Minor. None touches the theorems or the paper's core claims, and each can be repaired by clarification, reframing or citation.

### W1: Main-text replication conclusions rest on thresholds, false-positive rates and test polarity given only in the appendices
**Problem.** Section 7 is the only main-text report of the trained-network replication results. It says that 0.168 and 0.276 of the samples "fail the ratio test", "which all exact-field samples pass", and that "most still copy one image" under SSCD and the Carlini criterion, with a pointer to Table 9 in App. F.1. Pages 1–9 never give:
- the thresholds: the 1/3 ratio, SSCD cosine 0.5 and 0.608, and δ = 1.273 and 0.899;
- their held-out false-positive rates: about 5% and 1% for SSCD, and 1% and 0.1% for the extraction criterion;
- the polarity of the ratio test. Passing it means being flagged as a copy, so failing it is the "new-looking" outcome, while a privacy reader will tend to read "fail" as a failed privacy test.

The main text also omits a scope limit that F.1 states. The SSCD half of "most still copy" holds up to the 1% threshold (0.608) and not at the 0.1% threshold (0.874).

**Why it matters.** A reader who stops at p. 9 cannot judge how strong the copy claim is or compare it with extraction work, which reports thresholds and false-positive rates next to the result.

**Suggestion.** Add one parenthesis to §7 that gives:
- the polarity (passing means flagged as a copy);
- the thresholds and their held-out false-positive rates;
- the fact that the SSCD statement fails at the 0.1% threshold.

Optionally, move the Leak, Exposure and Ratio test rows of Table 9 into the §3 "Terms" paragraph, which now defers to appendix Table 3.

**Severity**: Minor
**Evidence Anchor**: text: §7, p. 8 "exact-field samples pass; most still copy one image under"
**Confidence**: 5 — I checked every main-text occurrence of these terms (pp. 1–9); reporting thresholds with their false-positive rates is standard in extraction work.

### W2: The leak definition and the blend-harm claims name no access model
**Problem.** Table 9 and the Impact Statement define a leak as returning "a point from which it can be reconstructed", without saying by whom or with what side information. App. A.1 makes this concrete for one pair: a midpoint gives a_j = 2z − a_i "to an adversary who holds a_i and knows the pairing". The Impact Statement then says that midpoints along an odd cycle give every record "to an adversary who holds none". To form the alternating sum, that adversary must:
- recognise returned points as exact midpoints;
- know which pair each midpoint belongs to, which requires the labels and the bandwidth h;
- issue composed queries above w_c;
- observe exact endpoints.

In the paper's own inpainting design the labels are the top halves of the records. An adversary who "holds none" of the records therefore holds half of every record.

**Why it matters.** In privacy, reconstruction is defined relative to the adversary's prior knowledge, as in the informed-adversary model. As written, a reader cannot tell whether the odd-cycle claim concerns a weak or a strong adversary, or compare it with existing reconstruction results.

**Suggestion.** Add one clause to the Leak row of Table 9 and to the Impact Statement sentence. It should name the access model: the adversary holds the labels and h, chooses composed queries above w_c, observes exact outputs and knows the pairing. Relate this to informed-adversary reconstruction (W6).

**Severity**: Minor
**Evidence Anchor**: text: Impact Statement, p. 9 "records to an adversary who holds one of them, and midpoints along an odd cycle of pairs give every record on it"
**Confidence**: 4 — direct reading of A.1 and the Impact Statement; the listed requirements follow from the A.1 construction.

### W3: Whole-image copy and extraction tests under top-half conditioning do not control for the supplied half
**Problem.** In the CIFAR-10 design the label of an image is its top half, and the 48 query conditions are training labels. Yet the ratio test, the extraction criterion and SSCD are all applied to the whole 3072-pixel sample: "in pixels", and for SSCD as 32 × 32 images upsampled. The non-member null is 10000 unconditioned test images, none of which shares a half with a training image.

Consider a sample that reproduces the given top half and invents a new bottom half. It is close to its conditioning record in half of its pixels, so the extraction criterion and SSCD can flag it. The held-out false-positive rates do not describe this situation. If the checkpoint is a CutMix-trained SSCD variant (the paper does not say; see Minor Issues), it is also trained to match an image that contains part of a source (Pizzi et al., 2022, Sec. 4.2).

The paper reports neither the share of samples whose nearest training image is the conditioning record nor any half-split analysis. App. A.1 says that this design instantiates the adversary of Carlini et al. (2023, Sec. 5.3). That section judges inpainting success against models trained with and without the target, because the given half makes completions resemble the target.

**Why it matters.** "Most still copy one image" (§7, A.1, A.4) is the paper's only replication statement about its trained networks, and it may partly measure reproduction of the query. The bias runs toward overstating copying. The ratio-test failure fractions themselves are not threatened.

**Suggestion.** Do one of the following:
- recompute the three criteria on the generated bottom half only;
- calibrate the null on spliced images, each a training top half with a test bottom half;
- report how often the nearest training image is the conditioning record.

Until then, qualify "most still copy one image" as possibly inflated by the supplied half.

**Severity**: Minor
**Evidence Anchor**: text: App. F.1, pp. 73–74 "the label of an image is its top half (k = 1536)" and "are feature-space copies of a training image, against 0.999 and 1.000 of those that pass it."
**Confidence**: 4 — this is standard partial-knowledge extraction methodology, and I re-read Carlini et al. (2023, Sec. 5.3) and Pizzi et al. (2022, Sec. 4.2) on arXiv. The size of the effect cannot be determined from the submission.

### W4: "Neither ranking transfers" to the trained networks is asserted, not measured
**Problem.** App. A.1 ends its privacy reading with "neither ranking transfers to our trained image networks; an external auditor with black-box access cannot use it". The evidence given elsewhere concerns:
- second moments: generated-against-reference variance slopes of 0.32 to 0.43 (A.4);
- ratio-test failures.

Neither of these tests the per-record ranking. At the 48 conditions y^i, the paper never measures how often a trained network returns the conditioning record a_i, or whether that rate tracks the self-weight p_i(y^i). The 274 to 325 distinct extracted images per network at h = 4 suggest a different spread, but they are not a test of the ranking.

The Impact Statement uses the careful wording "We have not shown that this holds for trained image models". The A.1 sentence is a stronger negative claim, and it is unmeasured. Its second clause is also ambiguous: it does not say whether the auditor lacks the labels or whether the ranking does not apply.

**Why it matters.** For deployers and auditors, the decision-relevant question is whether a label holder who queries a trained network gets the queried record back at a rate near p_i(y^i). An unmeasured "does not transfer" can be read as reassurance.

**Suggestion.** From the stored samples, report the self-return rate at each condition against p_i(y^i), with a rank correlation across the 48 conditions. Otherwise, reword to "we have not tested whether either ranking transfers", and say what the auditor lacks.

**Severity**: Minor
**Evidence Anchor**: text: App. A.1, p. 17 "and neither ranking transfers to our trained image networks; an external auditor with black-box access cannot use it."
**Confidence**: 4 — I checked every passage on trained-network behaviour (§7, A.4, F.1); none reports a per-record comparison.

### W5: The Impact Statement's "label noise lowers exposure" holds per query; the chosen-query worst case of App. A.1 is left out
**Problem.** The Impact Statement says that guidance raises the exposure of favoured records "as label noise lowers it by spreading the weights". It reports only the median self-weight at training labels (0.93 at h = 4, 0.15 at h = 6). App. A.1 goes further. An adversary who holds all labels and chooses the query can use y^i + λu, which sends p_i to 1 "for every h > 0" whenever y^i is a vertex of the label hull. All 2000 CIFAR-10 labels are hull vertices.

Label noise therefore lowers exposure at a fixed query but leaves the worst case at one. In differential-privacy terms the exact field then needs δ = 1, which is sharper than the δ ≥ 1/N stated in A.1.

**Why it matters.** Privacy readers judge a mechanism by its worst case. Read alone, the Impact Statement suggests that the bandwidth h acts as a weak privacy parameter, which the paper's own appendix rules out.

**Suggestion.** Qualify "lowers it" as "at a fixed query". Add one sentence on the chosen-query adversary and its consequence. Optionally, state δ = 1 in A.1.

**Severity**: Minor
**Evidence Anchor**: text: Impact Statement, p. 9 "this raises the exposure of the favoured records, as label noise lowers it by spreading the weights (Theorem A.2)"
**Confidence**: 5 — the worst case follows in one line from the A.1 construction, which I re-derived: the log-odds of record i against every j grow linearly in λ.

### W6: Prior work on reconstruction from image mixtures and by informed adversaries is not cited
**Problem.** The paper claims that blends "add a harm that verbatim outputs do not". It also derives records from midpoints, by a_j = 2z − a_i and by the odd-cycle sum. Neither claim is connected to the work that studied this setting:
- Instance-encoding schemes released pixelwise mixtures of private images. The InstaHide paper itself reports that "Mixup alone is shown to be insecure" to efficient attacks.
- Carlini et al. (2021) give practical attacks on InstaHide.
- Huang, Song, Tao et al. (2020) recover all private images when each release mixes two.
- Balle et al. (2022) formalise reconstruction relative to an informed adversary's side information, which is the frame the leak definition needs (W2).

Less critically, the A.1 reading of the self-weight as a TPR at zero FPR, and its (ε, δ) bound, could cite the low-FPR evaluation standard (Carlini et al., 2022) and the hypothesis-testing interpretation of DP (Kairouz et al., 2015). Dwork & Roth (2014) is already cited.

**Why it matters.** These works show that leakage from pairwise blends is known and exploitable in practice, which strengthens the paper's warning. They also let readers see how the noiseless, unmasked odd-cycle identity relates to schemes that add random masks and mixing weights.

**Suggestion.** Add one or two sentences with these citations to the A.1 bullet on whether a blend leaks, and to the A.2 paragraph on replication, membership and privacy.

**Severity**: Minor
**Evidence Anchor**: absence: App. A.1 bullet on whether a blend leaks, Impact Statement and App. A.2 — expected a citation of attacks that recover private images from released pixelwise mixtures (instance encoding, InstaHide) and of informed-adversary reconstruction; checked Impact Statement, App. A.1, App. A.2 paragraph on replication, membership and privacy, full reference list
**Confidence**: 4 — I confirmed each work's existence and claims from its arXiv abstract, not from the full paper.

### W7: Overloaded terms and symbols for privacy readers
**Problem.**
- (a) App. A.1 calls the Carlini Sec. 5.1 criterion "the ratio criterion". Table 9 and F.1 call it the extraction criterion, and Table 9 uses "Ratio test" for the Yoon test, so the alias invites confusion between two different tests.
- (b) δ means three things: a distance in §6 ("within any distance δ of the atoms"), the extraction-threshold multiplier in Table 9 and F.1 (δ = 1.273 and 0.899), and the DP failure probability in A.1. ε means both the time cutoff (ε = 10^-4) and the DP privacy loss.
- (c) The verb "copy" means exact equality in §1 and Table 9, and a thresholded SSCD match in §7. Only the qualifier tells them apart.

**Why it matters.** Privacy readers parse these symbols and words first. A "δ = 1.273" next to a DP discussion reads as an impossible DP parameter.

**Suggestion.**
- Use "extraction criterion" throughout.
- Give the threshold multiplier a symbol not otherwise used, and subscript the DP pair.
- Write "SSCD copy" wherever the thresholded sense is meant.

**Severity**: Minor
**Evidence Anchor**: text: App. A.1, p. 17 "so the ratio criterion of Carlini et al. (2023, Section 5.1)"
**Confidence**: 5 — terminology checked against Table 9, F.1, A.1 and §6.

### W8: The §1 attribution of copy-share reductions in trained samplers is scoped only implicitly
**Problem.** Section 1 states that a reduction of the copy share in a trained sampler, measured at a threshold, "comes from the fit, the finite cutoff or the discretisation". That decomposition holds for deterministic integration of the same field, which is the paper's stated scope (§8: "All results concern the deterministic flow, not stochastic samplers"; App. C.1 for latent diffusion). Deployed text-to-image samplers differ in three ways:
- they are often stochastic, and under guidance a stochastic sampler's endpoint law is not that of the guided flow;
- they run in a latent space with a decoder;
- they are evaluated with statistics other than the copy share. App. A.1 itself notes that Somepalli et al. (2023a) and Jain et al. (2025) report a percentile of SSCD similarity.

So the three listed sources are not exhaustive. The Impact Statement's "comes from elsewhere" is the safer wording.

**Why it matters.** A privacy reader could take §1 as a decomposition of observed mitigation effects in deployed models, and so attribute those effects to imperfect fitting. The paper does not intend that.

**Suggestion.** Add "for a deterministic sampler of the same field" to the sentence, or use the Impact Statement's wording.

**Severity**: Minor
**Evidence Anchor**: text: §1, p. 2 "A reduction of that share in a trained sampler, measured at a threshold (Table 9), comes from the fit, the finite"
**Confidence**: 3 — a scope reading; whether stochastic samplers fall under "discretisation" depends on the authors' intent.

### Detailed Comments

#### Assumption Audit
- **Explicit assumptions.** The paper assumes:
  - the exact minimiser at a fixed finite training set;
  - the limit t ↑ 1;
  - positive priors (label noise) or hard conditioning;
  - the deterministic flow;
  - labels that identify records (Assumption 1(iii)).

  From a privacy standpoint these make the exact field a worst case of memorisation, and the paper calls it "an idealised reference". The identifying-label assumption is what turns a label into a key to its record. The inpainting design, where the label is part of the record, is the clearest instance.
- **Implicit assumptions.** Three are left implicit:
  - whole-image instruments remain valid when the query supplies half of a training image (W3);
  - unconditioned test images are a valid null for conditioned samples (W3; F.1 already notes blur);
  - "reconstructed" presumes stated side information (W2).

  Records are assumed distinct. A.1 notes that duplicates merge atoms and that a blend of near-duplicates is a copy of both, which matters because deployed data are rarely deduplicated perfectly.
- **Paradigmatic assumptions.** Harm is equated with returning a record or a reconstructable point, and exposure is reported per query. The security literature judges mechanisms by their worst case and also counts partial leakage. In inpainting, completing the unseen half is itself attribute inference, which the paper's Carlini Sec. 5.3 framing implicitly covers.

#### Cross-Disciplinary Connections
- **Parallel research.**
  - Instance encoding and InstaHide (Huang, Song, Li & Arora, 2020; Carlini et al., 2021; Huang, Song, Tao et al., 2020) studied leakage from released pixelwise mixtures of images.
  - Informed-adversary reconstruction (Balle et al., 2022) defines reconstruction relative to side information.
  - The privacy onion effect (Carlini, Jagielski et al., 2022) shows that outliers are most exposed and that removing them exposes the next layer. The exact field gives a computable instance: removing record i moves its Nadaraya–Watson weight to the next-nearest labels.
- **Borrowing opportunities.**
  - Vulnerable-record identification for synthetic data (Meeus et al., 2023) ranks records by their distance to nearest neighbours. The self-weights and effective numbers that F.1 computes from labels on a CPU are a closed-form analogue that a data holder could run before release.
  - Score-based membership inference (Rao, Qu & Moyer, 2025) exploits the kernel-weighted local mean that the denoiser points to in trained models. It may qualify the A.1 remark that an auditor with black-box access cannot use the ranking.
- **Methodological borrowing.**
  - Use the with-and-without-target counterfactual of Carlini et al. (2023, Sec. 5.3) for the inpainting copy measurement.
  - Report true-positive rate at low false-positive rate (Carlini, Chien et al., 2022) for any membership statement about trained networks.
  - Use the hypothesis-testing view of (ε, δ)-DP (Kairouz et al., 2015) for the A.1 bound.

#### Practical Impact
- **Real-world application.** Some conditional generators take part of a record as their conditioning signal: image completion, inpainting, per-record captions. For these, the result says that label noise is not a privacy measure, and the paper rightly points to private training.
- **Implementation feasibility.** The exposure audit is cheap, because self-weights and effective numbers follow from the labels alone. Whether it predicts what a trained network returns is untested (W4).
- **Stakeholders.** Four groups are affected:
  - data subjects whose labels are isolated, with self-weight up to 1.000 at h = 4, and every record whose label is a hull vertex, which a chosen query can make certain to be returned;
  - holders of works that a composition could blend, since blends pass under nearest-neighbour ratio tests;
  - deployers who offer compositional prompting;
  - adversaries who hold labels.

  The Impact Statement covers the last group well and the first two only implicitly.

#### Broader Implications
- **Ethical dimensions.** The hull-vertex query and the odd-cycle identity are explicit recipes against the exact field. The paper's evidence that its trained networks do not follow the reference limits the immediate risk, and the disclosure is proportionate.
- **Social impact.** Copy-detection audits give opposite answers on blends:
  - the ratio test misses exact midpoints;
  - SSCD at 32 × 32 calls most pair midpoints copies of both (F.2).

  So an audit built on one instrument can under- or over-report. This matters for provenance and licensing disputes.
- **Future directions.**
  - Measure the self-return rate in trained networks against the self-weight.
  - Repeat with differentially private training to see whether the exposure ranking survives.
  - Test composed prompting on trained models with with-and-without-target controls.

### Questions for Authors
1. At each condition y^i, how often does a trained network return a sample whose nearest training image is a_i? Does that rate track p_i(y^i) across the 48 conditions, for example by rank correlation?
2. What are the ratio-test, extraction and SSCD shares when computed on the generated bottom half only, or against a spliced null (training top half, test bottom half)?
3. What exactly must the odd-cycle adversary hold? Is it the labels, h, the pairing, composed-query access above w_c and exact endpoints, or less?
4. Which SSCD checkpoint was used, and is it one of the mixup/CutMix-trained variants of Pizzi et al. (2022)?

### Minor Issues
- **F.1, p. 75.** Carlini et al. (2023) trained each of their 16 CIFAR-10 diffusion models on a randomly partitioned half of the training set. Their 1,280 extracted images come from those models, not from "models trained on all 50000 images"; only the off-the-shelf models of their Sec. 6 saw all 50,000. I checked this in arXiv:2301.13188v1. The "not comparable as rates" conclusion is unaffected.
- **A.1, p. 16.** The "50 steps at guidance 7.5" defaults belong to the Stable Diffusion 1.4 examples of Somepalli et al. (2023a, App. F.3, Fig. 8). Their quantitative runs fine-tune SD v2.1 and state no sampler settings. I checked this in arXiv:2305.20086v1. The conditional conclusion is unaffected.
- **A.1, p. 17.** "our CIFAR-10 design instantiates it" would read better as "instantiates its threat model". The attack of Carlini et al. (2023, Sec. 5.3) inpaints the left half with an unconditional model, ranks 5,000 completions by a membership score, and judges success against models trained without the target. That success measure differs from p_i(y^i).
- **F.1.** Name the SSCD checkpoint. If it is a mixup/CutMix variant, its training explains why pair midpoints score as copies of both (A.1, F.2): Pizzi et al. (2022, Sec. 4.2) state that mixed images "match multiple images".
- **A.4, p. 23.** "at most 0.005 of them lie near the midpoint of two training images" holds at ratio 1/3. At ratio 1/2, Table 10 gives 0.007 to 0.029. State the ratio.
- **Reference list.** Pizzi et al. (2022) is cited as an arXiv preprint only; it appeared at CVPR 2022.
- **A.1.** Optionally state the sharper DP consequence δ = 1 (see W5).

### Cross-Disciplinary Reading Recommendations
I confirmed each work's existence, authors and arXiv identifier on its arXiv listing. Except for the InstaHide quotation, I read the abstracts only.
- Huang, Song, Li & Arora (2020), "InstaHide: Instance-hiding Schemes for Private Distributed Learning" (arXiv:2010.02772). It reports that "Mixup alone is shown to be insecure", the most direct precedent for the blend-harm claim.
- Carlini, Deng, Garg, Jha, Mahloujifar, Mahmoody, Song, Thakurta & Tramèr (2021), "Is Private Learning Possible with Instance Encoding?" (arXiv:2011.05315). It gives practical attacks on released image mixtures.
- Huang, Song, Tao, Yin, Zhang & Zhuo (2020), "InstaHide's Sample Complexity When Mixing Two Private Images" (arXiv:2011.11877). It recovers all private images when each release mixes two. Compare it with the odd-cycle identity only after checking their model, which adds masks and random weights.
- Balle, Cherubin & Hayes (2022), "Reconstructing Training Data with Informed Adversaries" (arXiv:2201.04845). It supplies the frame for "a point from which it can be reconstructed".
- Carlini, Chien, Nasr, Song, Terzis & Tramèr (2022), "Membership Inference Attacks From First Principles" (arXiv:2112.03570). It sets true-positive rate at low false-positive rate as the evaluation standard.
- Kairouz, Oh & Viswanath (2015), "The Composition Theorem for Differential Privacy" (arXiv:1311.0776). It gives the hypothesis-testing reading of (ε, δ)-DP behind the A.1 bound.
- Carlini, Jagielski, Zhang, Papernot, Terzis & Tramèr (2022), "The Privacy Onion Effect: Memorization is Relative" (arXiv:2206.10469). It covers outlier exposure, of which the exact field gives a computable instance.
- Meeus, Guépin, Cretu & de Montjoye (2023), "Achilles' Heels: Vulnerable Record Identification in Synthetic Data Publishing" (arXiv:2306.10308). It identifies vulnerable records from distances to neighbours, a counterpart to the self-weight audit.
- Rao, Qu & Moyer (2025), "Score-based Membership Inference on Diffusion Models" (arXiv:2509.25003). It builds a single-query membership attack on the kernel-weighted local mean of trained denoisers.

~~~yaml suggested-references
- title: "InstaHide: Instance-hiding Schemes for Private Distributed Learning"
  authors: ["Huang, Y.", "Song, Z.", "Li, K.", "Arora, S."]
  year: "2020"
  doi: null
  arxiv_id: "2010.02772"
- title: "Is Private Learning Possible with Instance Encoding?"
  authors: ["Carlini, N.", "Deng, S.", "Garg, S.", "Jha, S.", "Mahloujifar, S.", "Mahmoody, M.", "Song, S.", "Thakurta, A.", "Tramèr, F."]
  year: "2021"
  doi: null
  arxiv_id: "2011.05315"
- title: "InstaHide's Sample Complexity When Mixing Two Private Images"
  authors: ["Huang, B.", "Song, Z.", "Tao, R.", "Yin, J.", "Zhang, R.", "Zhuo, D."]
  year: "2020"
  doi: null
  arxiv_id: "2011.11877"
- title: "Reconstructing Training Data with Informed Adversaries"
  authors: ["Balle, B.", "Cherubin, G.", "Hayes, J."]
  year: "2022"
  doi: null
  arxiv_id: "2201.04845"
- title: "Membership Inference Attacks From First Principles"
  authors: ["Carlini, N.", "Chien, S.", "Nasr, M.", "Song, S.", "Terzis, A.", "Tramèr, F."]
  year: "2022"
  doi: null
  arxiv_id: "2112.03570"
- title: "The Composition Theorem for Differential Privacy"
  authors: ["Kairouz, P.", "Oh, S.", "Viswanath, P."]
  year: "2015"
  doi: null
  arxiv_id: "1311.0776"
- title: "The Privacy Onion Effect: Memorization is Relative"
  authors: ["Carlini, N.", "Jagielski, M.", "Zhang, C.", "Papernot, N.", "Terzis, A.", "Tramèr, F."]
  year: "2022"
  doi: null
  arxiv_id: "2206.10469"
- title: "Achilles' Heels: Vulnerable Record Identification in Synthetic Data Publishing"
  authors: ["Meeus, M.", "Guépin, F.", "Cretu, A.-M.", "de Montjoye, Y.-A."]
  year: "2023"
  doi: null
  arxiv_id: "2306.10308"
- title: "Score-based Membership Inference on Diffusion Models"
  authors: ["Rao, M.", "Qu, B.", "Moyer, D."]
  year: "2025"
  doi: null
  arxiv_id: "2509.25003"
~~~
