contract_role: da
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "Secondary claims are stated more strongly or more generally than the evidence supports, or there are local inconsistencies between sections"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Calibration Status
`NOT_CALIBRATED`

No criteria binding was resolved for this panel, so this card makes no venue-alignment claim and contains no criterion-bound judgement table. The only scored dimension is D3; the D3 judgement rests on issues M1 to M4 below, and M5 bears mainly on significance, which the editor seat owns.

### What the paper does well
The paper is unusually candid about its own limits. It runs the swap in both directions, adds a seen-versus-unseen control that prior hybrid-sampler work lacks, states that Theorem 4.1 is not tested, and reports a refuted window-swap expectation instead of hiding it. The replicate seed (Table 17) reproduces Table 1 almost exactly. None of the issues below is a numerical error; they concern what the numbers license.

### Core thesis as I read it
The exact field of a finite training set always copies. A swap of the trained denoiser for the exact field partway through sampling, run against training images and against unseen images, separates what is specific to the training set. Memorising models settle and land on training images early; the public model "chooses early and lands late" equally for unseen images, so for it neither readout is about memorisation.

### Strongest counter-argument
Both public-model clocks are fixed by the exact field and the on-atom threshold, not by the network, so the control returning "no difference" was predictable before it was run. The "choice" readout is the argmax of the exact posterior weights at the network's state: the paper reports that this argmax already matches the learned endpoint for 88.6% of samples at s = 1, against 89.6% after the swap, and Appendix E finds that the choice level coincides with where the exact posterior at noised test images concentrates. Any trajectory that moves smoothly through image space and ends near some image will show this agreement against any dense reference set, so seen = unseen is expected for any model that does not copy. The "landing" readout of exact→net is dominated by the hand-over: the exact field has already contracted the state toward an image, and the median endpoint distance afterwards falls roughly in proportion to s (2.57, 1.37, 0.61 for s = 0.1, 0.05, 0.02), so whether the 1/3 ratio is met is decided mostly by how close the exact field got. The paper says it did not record the hand-over distance, and the half-landing level moves from s = 0.148 to 1.132 across four on-atom criteria. On memorising models, the training-versus-unseen gap follows from the fact that they copy: a network that pulls states toward its own training images will land on them and miss unseen ones. What is left as new is the 2000-image model landing on training images from s = 5, and that is close to what reconstruction-based membership inference from a noised training image measures, a baseline the paper cites but does not run. On this reading the paper's empirical content is "models that copy treat their training images differently; the public model does not". That was already known from its copy rate of zero, and the title's "chosen early, landed late" describes the exact field and the threshold more than the trained sampler.

### Ignored alternative explanations
1. Geometric choice. The early "choice" is the persistence of the state's nearest neighbour in any dense image set, plus the concentration of the exact posterior. The paper concedes the second for the public model but still frames it as the sampler choosing.
2. Hand-over geometry for landing. The exact→net landing level can be predicted from the hand-over distance (on the order of σ times the square root of d) relative to the nearest-neighbour spacing of CIFAR-10, with no reference to the network's late field. No run separates the two (the paper says the control that holds the handed state fixed was not run).
3. Membership-inference equivalence. For subset models, exact→net seen versus unseen is close to a denoising-reconstruction membership test from σ = 5. A same-model MIA baseline would show whether the exact field adds anything.

### Unexamined premise
The paper assumes that a readout which does not differ between seen and unseen images "is not about the training set". A model can memorise in ways the nearest-image readouts cannot see (for example partial or patch-level copying, which the 1/3 ratio criterion classifies as new), so equality on these readouts shows only that these readouts are not training-specific, not that the model's late behaviour is generic.

### Minor issues (not decision-bearing)
- Abstract, lines 10 to 11: the state at σ ≈ 1 "already determines the nearest image for 90% of samples" uses causal wording for an agreement rate, and near-tie samples (d1/d2 of at least 0.98) agree only 77.7% of the time. Suggest "agrees with". Confidence 4 (read the table directly).
- Section 5.2, line 245: "what is specific to the training set grows with memorisation, within one training recipe too" rests on three fully trained subset models at two sizes (one seed at 2000) and an undertrained 1000-image model, while Section 6 and A.7(vi) concede that the size grid has not been run. Scope this to "differs between the models we trained". Confidence 4.
- The 1000-image model is used as the second non-memorising model in Table 1 and Figure 1(b), but its lack of copies is attributed to undertraining (0.5 Mimg). It does not show what a non-memorising, fully trained subset model does, and should not be read as one. Confidence 4.
- Figure 1(a) shows rows selected as the first latent per class whose image changes between s = 5 and s = 0.2. This is disclosed, but the panel therefore shows the transition rather than typical latents; the caption could say how many latents per class pass this filter. Confidence 3.
- Much of what decides the reading (the pre-stated readings and their outcome, the parameterisation null, the criterion sensitivity tables, the posterior-concentration figure) is only in Appendices E and F. A NeurIPS reviewer who reads only the nine pages cannot verify the M2 to M4 caveats. Confidence 3 (presentation judgement).

### Observations (non-defects)
- The refuted window-swap expectation (Appendix E) is the most informative experiment for the hand-over confound in M1: windows that hand over at σhi of at most 1 end farther from the image than exact→net to the same σlo. Bringing it forward and running the fixed-handed-state control would be the cheapest way to answer M1.
- The detector comparison (nearest-image distance beats the relative error) is reported honestly against the paper's own quantity.

#### CRITICAL
| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|

#### MAJOR
| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| M1 | D3 | The "landed late" clock (half land from s of about 0.56 on the public model, abstract and title) is read as a property of the network's late field, but exact→net landing is confounded with how far the exact field has already contracted the state at hand-over. The median endpoint distance scales roughly with s, the hand-over distance was not recorded, the control that fixes the handed state was not run, and the half-landing level spans s = 0.148 to 1.132 across on-atom criteria. The seen versus unseen equality survives, but the absolute "late" landing level and the title's attribution to the sampler do not follow without a hand-over analysis. | text: Section 5.2, line 252 "contracted, so its landing level reflects that hand-over as well as the late field; we did not record the" | 4 (follows from Tables 2, 8, 16 and the stated protocol) | not norm-dependent | not norm-dependent |
| M2 | D3 | The "chosen early" readout is presented as the sampler choosing its image, but the paper's own evidence shows it is the argmax of the exact posterior at the state (the swap adds 1 point at s = 1), at the level where the exact posterior at noised test images concentrates (Appendix E). For the public model "choice" is therefore a property of the exact field and of nearest-neighbour geometry, and seen = unseen equality is expected for any non-copying model. The title and abstract framing should be weakened to match; as stated, the readout cannot carry the agency the title gives it. | text: Section 5.2, line 220 "the argmax of the exact posterior weights there, already equals that of the learned endpoint for 88.6%" | 4 (direct reading of Section 5.2, Appendix E and Appendix F) | not norm-dependent | not norm-dependent |
| M3 | D3 | Selective reporting of the control. The readings stated before the seen versus unseen run concerned =L at s = 1 and 0.5, and Appendix F reports that neither stated reading holds. The main text instead leads with =L at s = 5 (0.93 against 0.45), the level with the largest gap, which was not pre-stated, and Section 6 says only that the pre-stated readings "concerned =L only" without saying they failed. The landing comparison carrying the abstract was also not stated in advance. The direction of the effect is consistent at s = 1, so the core survives, but the main text must disclose the failed readings and the post-hoc choice of level. | text: Appendix F, line 1311 "Neither stated reading holds as written." | 5 (both passages quoted; comparison is mechanical) | not norm-dependent | not norm-dependent |
| M4 | D3 | Theory and experiments are decoupled, yet the theorem is one of three listed contributions and takes a main-text section. The paper states that the hypothesis of Theorem 4.1(b) holds on the finite schedule for most samples that do not land, that the relative error's rise to one late is set by EDM's parameterisation for every network, that measurements are in different coordinates from the theorem, and that the data support only threshold landing, not the exact landing the theorem concerns. The theorem therefore cannot tell landing from non-landing trajectories in the studied models, and statements such as "landing is decided by the contraction" are not supported by the paper's evidence. | text: Section 6, line 289 "finite schedule for most samples that do not land, so these measurements do not separate the two" | 4 (follows from Section 6, A.5 and A.6 as written) | not norm-dependent | not norm-dependent |
| M5 | D3, D6 | The added value of the exact-field control over existing train versus held-out comparisons is asserted but not shown. On memorising models the seen versus unseen gap follows from copying itself. The one non-trivial case (the 2000-image model landing 86% from s = 5 on training images) closely resembles a reconstruction-based membership test from a noised training image, which the paper cites as prior work but does not run on the same models. Without that baseline, "what we add is the combination" is not shown to add information beyond MIA-style tests and the copy rate. | text: Section 2, line 90 "What we add is the combination: the swaps with the exact field" | 3 (logical argument; the MIA comparison is my inference, not tested) | not norm-dependent | not norm-dependent |
