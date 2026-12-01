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
trigger: "the main text relies heavily on the appendix to be followed"

### D6: venue_fit_and_contribution
score: warn
trigger: "its delta over the closest prior work is stated but under-argued"

## Review Body

Reviewer identity: Journal-Fit Reviewer, configured as an area chair for generative models and memorisation. Review focus: whether the main contribution is a theorem or a measurement; whether title and abstract match the results; whether the explicit "not a better detector" statement helps or hurts; whether the paper clears a top-conference novelty bar against Bonnaire et al. (2025) and Kadkhodaie et al. (2024). Declared blind spot: I did not check the proofs in Appendices A and B. Calibration status: `NOT_CALIBRATED`. Criteria binding was unavailable for this panel, so I make no venue-specific compliance claim; my D6 judgement is about field-general maturity and originality only. Preliminary signal to the synthesizer: major revision (this is a signal, not a decision).

Summary assessment. The paper asks which property of a learned field's error decides whether a sampling trajectory ends on a training image. It offers (i) a conditional landing theorem stated in terms of the relative error e/n and a radial ratio (Theorem 4.1), with an endpoint-transfer bound (Theorem 4.2) and a Heun-step certificate (Prop. B.2), and (ii) a set of measurements on class-conditional CIFAR-10 EDM models, chiefly bidirectional denoiser swaps between the trained network and the exact posterior mean. The empirical headline is that the training image is chosen by about sigma = 1 while landing on it is decided later, and that a memorising model lands from every swap level while the public model does not. The work is careful, unusually candid about what is bookkeeping, and the swap design is a clean intervention. My concerns are editorial: the paper does not settle whether it is a theorem paper or a measurement paper, the theorem's hypotheses are acknowledged not to be verified on trained models, the explicit admission that the ratio is not a better detector removes the practical payoff without supplying a predictive one in its place, and the delta over the closest prior two-stage and hybrid-sampler work is stated in one sentence rather than argued.

On review focus (1), theorem or measurement. Read as an area chair, the main contribution is the measurement. The abstract calls the relative condition "our main result", but the paper itself says Theorem 4.2(a) is elementary, Prop. B.2 holds by construction when measured along the trajectory, the hypothesis of Theorem 4.1(c) is asymptotic and cannot be checked on a finite schedule, and the EDM measurements are not taken in the coordinates of Theorem 4.1. What survives as novel and checkable is the swap experiment and the late-contraction measurement. The paper would be stronger if it said so in the front matter and presented Theorem 4.1 as the organising lens for the measurement, not as the headline.

On review focus (2), title and abstract. The abstract's numbers match the body where I checked them (88% choice by sigma about 1 against Table 1 =L of 0.896 and 0.880; half landing at s about 0.5 against 0.51 in Table 2; approach to one from sigma about 0.14 against Table 3). The mismatch is one of kind, not of number: the title promises "when" models copy, which reads as a predictive criterion, while the body delivers a descriptive mechanism and explicitly declines a detection claim. The abstract also ends on a negative sentence, which is honest but leaves the reader without a stated payoff.

On review focus (3), the "not a better detector" statement. It helps credibility and should stay; a reviewer who discovered it from Table 4 would have scored the paper down harder. But it weakens the significance case unless something replaces detection as the payoff. The natural replacement is prediction: a registered, model-level or sample-level prediction that the relative-error account makes and the nearest-image baseline does not. The paper attempted one such prediction (window swaps) and reports it refuted, and lists the capture-curve prediction only as planned. As submitted, the statement removes one payoff without delivering the other.

On novelty against Bonnaire and Kadkhodaie. The question is orthogonal in principle: Bonnaire et al. study when memorisation emerges over training time, Kadkhodaie et al. study which inductive bias produces generalisation, and this paper locates the decision along sampling time. That orthogonality is a genuine angle. However, the manuscript does not use it. Bonnaire et al. appear once in related work and once in a planned experiment; Kadkhodaie et al. appear as an untested candidate for the late error. The model contrast that carries the main finding (500 images at 10 Mimg versus the public 50000-image model) is exactly the contrast that Bonnaire's training-time scaling already predicts, so the paper needs to say what the sampling-time decomposition explains that the training-time account does not. Against the two-stage literature (Biroli et al. 2024, speciation and collapse; Liu et al. 2026, navigation and refinement; Bertrand et al. 2025 and Dodson et al. 2026, hybrid and swapped samplers), the explicitly claimed first is the network-first swap direction. The more interesting new observation, that a trained network can fix its image and still not reach it, contrary to the exact-score picture, deserves to be the stated contribution.

Criterion-bound judgements (no venue criteria bound; contract dimensions only). D5 writing_and_structure: PARTLY_MEETS; anchors W6, W7, W8; decision bearing yes (warn). D6 venue_fit_and_contribution: PARTLY_MEETS; anchors W1 to W5; decision bearing yes (warn, mandatory dimension). These are not totalled or mapped mechanically to a recommendation.

### S1: Explicit and correct calibration of the detection claim
The paper states up front that it does not offer a better memorisation detector and backs this with a paired comparison against the nearest-image baseline (Table 4). This is the right call for credibility and pre-empts the most obvious reviewer objection.
**Evidence Anchor**: text: Section 1, Contributions "We do not claim a better detector of memorisation."

### S2: Bidirectional swap as an intervention, not a correlation
Running net-to-exact and exact-to-net at the same swept level cleanly separates which image is reached from whether it is reached. The table makes the two clocks readable across three models, including the memorising one where exact-to-net lands everywhere.
**Evidence Anchor**: table: Table 1, columns net-to-exact =L and exact-to-net off for the public, 1000-image and 500-image models

### S3: Disclosed bookkeeping and by-construction results
The authors repeatedly flag where an apparent result is guaranteed by construction (net-to-exact always lands; the Heun certificate holds along measured trajectories; late separation is partly set by the endpoint anchor). This makes the paper trustworthy to read and shows the authors know where the evidence is thin.
**Evidence Anchor**: text: Section 5.3 "This holds by construction rather than as a"

### S4: A finding that departs from the exact-score picture
On the public model the network commits to an image at the levels where the exact posterior concentrates, yet does not reach it. In the exact-score theory a collapsed trajectory reaches its image. This is the most original empirical observation in the paper.
**Evidence Anchor**: text: Section 2, Two times "its image at these levels and still does not reach it"

### S5: Reproducibility affordances
Every number is tied to a named script, and the figures to named plotting scripts.
**Evidence Anchor**: text: Reproducibility statement "The anonymised supplementary code regenerates every number in the paper."

### W1: The paper does not decide whether it is a theorem paper or a measurement paper
**Problem**: The abstract and introduction present Theorem 4.1 as the main result, but the body concedes that its hypotheses are not verified on trained models: the measurements are consistent with, but do not verify, part (c), part (b)'s hypothesis is not violated for most non-copying samples on a finite schedule (34 of 41 off-atom and 195 of 200 public samples keep the relative error below one throughout), the EDM quantities are not those of Theorem 4.1's coordinates, and Theorem 4.2(a) is described by the authors as elementary.
**Evidence Anchor**: text: Section 5.4 "consistent with, but does not verify"
**Why it matters**: A reader judging the paper as theory will find a conditional result whose bite on real models is not shown; a reader judging it as measurement will find the measurement framed as secondary. Either way the contribution is undersold or oversold.
**Suggestion**: Choose. Most defensible: lead with the swap measurement and the choose-early/land-late decomposition as the contribution, present Theorem 4.1 as the lens that names what to measure, and run planned item (iv) so at least one measurement is in the theorem's own coordinates.
**Severity**: Major
**Confidence**: 4 — core area: memorisation in diffusion models; I did not check proofs

### W2: Delta over the two-stage and hybrid-sampler literature is asserted, not argued
**Problem**: Speciation and collapse times (Biroli et al. 2024), navigation and refinement stages (Liu et al. 2026), closed-form-first hybrid sampling (Bertrand et al. 2025) and sigma-range network swaps (Dodson et al. 2026) together cover much of the choose-early/land-late picture. The only explicit novelty claim relative to them is the network-first swap direction, given in one sentence.
**Evidence Anchor**: text: Section 2, Hybrid samplers "To our knowledge, the direction with the network"
**Why it matters**: A top-venue reader will ask what is learned here that was not already implied by these works. The title's two-decision message reads as a re-measurement of known stage structure unless the paper says what is new.
**Suggestion**: Add a short positioning paragraph or table stating, per closest work, what it measured, on which models, and what this paper adds; promote the observation in S4 (image fixed but not reached, contrary to the exact-score picture) to a named contribution.
**Severity**: Major
**Confidence**: 4 — core area: generative-model memorisation literature

### W3: No engagement with the training-time account (Bonnaire) or the inductive-bias account (Kadkhodaie)
**Problem**: The central model contrast (memorising 500-image model trained 10 Mimg versus the non-memorising public model) is the contrast that the training-time scaling of Bonnaire et al. already predicts. The paper cites that work only in passing and defers a training-set-size and training-time grid to planned work. The inductive biases that would explain why networks stop contracting late are listed as candidates and left untested.
**Evidence Anchor**: text: Section 2, Two times "on a time scale that grows with the training set"
**Why it matters**: Without this, the sampling-time locus could be read as a downstream symptom of the training-time regime rather than an independent explanatory variable, which is the crux of the novelty question against Bonnaire. Against Kadkhodaie, the paper identifies where the error acts but not what it is, which leaves the "why" to prior work.
**Suggestion**: State explicitly what the sampling-time decomposition predicts beyond the training-time account (for example, a swap level at which landing starts that varies with N at fixed training time), and run at least a small part of planned item (vi) to separate the two. One untested-candidate sentence on inductive biases is fine if the positioning is otherwise clear.
**Severity**: Major
**Confidence**: 4 — core area: diffusion memorisation dynamics

### W4: After declining the detection payoff, no predictive payoff replaces it
**Problem**: The paper says the relative error describes the mechanism and is not a better detector, and the exact-to-net swaps tie landing to the late field. But the only registered prediction that did not restate earlier runs was refuted, and the capture-curve prediction is listed as planned.
**Evidence Anchor**: text: Section 5.4, Not a better detector "We read Theorem 4.1 as the mechanism of landing,"
**Why it matters**: The significance case then rests on explanation alone, with an ex post quantity that needs the training set. That is a thin payoff for a general ML venue.
**Suggestion**: Keep the "not a better detector" statement, but add one successful forward prediction (planned item (ii), or a model-level prediction of memorisation rate from the swap level at which landing starts) and lead with it.
**Severity**: Major
**Confidence**: 4 — core area; judgement on significance

### W5: Generality of the title claim rests on one dataset, one sampler and few models
**Problem**: The EDM evidence is CIFAR-10 only, one deterministic sampler, three fully trained subset models, one undertrained model and the public model, with swaps on one latent seed.
**Evidence Anchor**: text: Section 6, Scope of the experiments "The EDM experiments use one dataset, three fully trained subset models"
**Why it matters**: The title speaks of trained diffusion models in general; the evidence supports a CIFAR-10 EDM case study.
**Suggestion**: Either narrow the title and abstract to the case studied or add the second dataset (planned item (v)) and at least the reverse swap on the 2000-image model (planned item (iii)).
**Severity**: Major
**Confidence**: 4 — standard expectation for empirical generalisation claims

### W6: A list of eight planned experiments reads as work in progress
**Problem**: Section 6 devotes a subsection to experiments not run, including ones that would settle the paper's own open points.
**Evidence Anchor**: text: Section 6, Planned experiments "none is reported here, and no claim of this paper depends on them."
**Why it matters**: It signals to reviewers that the authors know what is missing; listing it in this form invites a "come back when done" verdict.
**Suggestion**: Run the cheapest items that bear on W1 and W5 (iii and iv need no new training), and fold the rest into two or three sentences of future work.
**Severity**: Minor
**Confidence**: 4 — editorial convention

### W7: Title and abstract frame a different kind of result than the body delivers
**Problem**: The title promises when models copy, which reads as a predictive criterion; the abstract names the theorem as the main result; the body delivers a descriptive measurement and declines a detection claim, and the abstract ends on that negative.
**Evidence Anchor**: text: Abstract "Our main result is a relative condition."
**Why it matters**: The numbers in the abstract are correct, so this is not misleading on facts, but it sets the reader to evaluate the wrong contribution first.
**Suggestion**: Align the three: name the measurement as the contribution in the abstract's second sentence, keep the theorem as the explanatory frame, and end the abstract on the positive finding with the detection caveat before it.
**Severity**: Minor
**Confidence**: 4 — editorial judgement

### W8: Length and reliance on the appendix
**Problem**: At about 25800 words with an 18-page main text, key steps for following the experiments (the measured radial identity, the EDM-coordinate form of the theorem, the Heun certificate) live in Appendices B and D.
**Evidence Anchor**: text: Section 5.2, Measurement protocol "as in the proof of Proposition B.1"
**Why it matters**: A reader cannot follow Sections 5.2 to 5.4 without the appendix, and any page-limited conference format would require heavy compression.
**Suggestion**: Move Theorem 4.2(b), Prop. A.2 discussion, the Heun certificate and Section 5.1's synthetic results to the appendix; bring the EDM-coordinate statement used in measurement into the main text.
**Severity**: Minor
**Confidence**: 4 — editorial convention; format target not bound for this panel

### W9: A stated result relies on a proof step not yet human-verified
**Problem**: The disclosure says the last-step hypothesis added to Prop. B.2(b) and (e) has been checked only by model-based audits.
**Evidence Anchor**: text: Use of large language models "which so far has been checked only by model-based audits"
**Why it matters**: The disclosure is commendable, but a submitted result should not carry an unverified step. The certificate section depends on it, though the core claims do not.
**Suggestion**: Verify that step before submission, or drop parts (b) and (e) of Prop. B.2 from the claims. I did not check this proof myself.
**Severity**: Minor
**Confidence**: 3 — editorial maturity judgement; proofs outside my review scope

Questions for authors. (1) What does the sampling-time account predict that the training-time account of Bonnaire et al. does not, and which experiment would separate them? (2) Is the main contribution the theorem or the swap measurement, and would you rewrite the abstract accordingly? (3) Can the swap level at which landing starts be used to predict a model's memorisation rate before sampling, and have you tried it on the 2000-image model? (4) Why was the manuscript built in TMLR style if the target is a page-limited conference, and which material would move to the appendix?
