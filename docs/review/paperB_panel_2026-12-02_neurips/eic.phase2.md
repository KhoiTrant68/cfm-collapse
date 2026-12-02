## Journal-Fit Review Report (Phase 2)

Reviewer identity: Area Chair, NeurIPS 2026 main track, generative-modelling area (diffusion and flow-matching models; memorisation and generalisation). Review by the venue's general standards (soundness, presentation, significance, originality, reproducibility) and its 9-page main-text limit; no claim of conformance with formal venue criteria is made (criteria binding unavailable).

Preliminary signal for the synthesizer: Major Revision as a manuscript; at NeurIPS this corresponds to a borderline-to-weak-reject recommendation in its current form. Overall confidence: 4 (core area; proofs not checked line by line).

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
trigger: "heavy pointer traffic into appendices for secondary claims"

### D6: venue_fit_and_contribution
score: block
trigger: "the contribution as delivered is incremental relative to cited prior work or its evidence base is too narrow to support significance at this venue"
block_class: repairable

## Review Body

Summary of the submission as I read it. The paper swaps the trained denoiser of class-conditional EDM models of CIFAR-10 for the exact empirical posterior mean at a noise level s, in both directions. Network-first (net->exact) is used to read which training image the network's state has "chosen" by s; exact-first (exact->net) is used to read whether the network "lands" from a state handed to it. The headline is that the image is chosen by about sigma = 1 (at least 83% on three models) while the public, non-memorising model, handed the exact field's state at s = 1, still ends off the training set for 95.6% of samples; a memorising 500-image model lands from every level. A per-trajectory landing condition (Theorem 4.1, relative error below a fixed fraction of distance to the atom) is offered as an explanation that the authors state is not tested by the measurements.

Overall editorial view. This is an unusually careful and honest mechanism study: every claim is hedged, a negative pre-registered control is reported, robustness to copy criteria is tabulated, and the related-work section states plainly that the authors' delta is "narrower" than the existing early/late picture. The difficulty for NeurIPS main track is significance, not correctness. After the hedges, what remains is (i) a level of image choice that the authors themselves say is not new and that, on the key public model, a never-seen reference set reproduces equally well, (ii) a late non-landing result on one dataset with a training-recipe confound, and (iii) a theorem that is a relative-error version of a classical vanishing-perturbation argument and is not tested. Each element is sound as stated, but together they read as well-executed and incremental rather than as a contribution that changes how the community thinks about memorisation. The repair is real but substantial (second dataset or controlled training-size grid, a test of a prediction derived from the theorem, or a sharper resolution of the tension with Bertrand et al. and Liu et al.), which is why I score D6 as a repairable block rather than warn. Presentation (D5) is compliant with the page limit but leans heavily on a 15-page "material moved from the main text" appendix, and several venue-policy items (companion submission, checklist answers) need attention before the AC can clear the paper.

### S1: Two-direction swap as a genuine intervention
The design of running both net->exact and exact->net from the same latents at the same swept levels is clean and, as far as I know, the network-first direction is new; it turns a correlational early/late story into an interventional one that a reader can reproduce cheaply.
**Evidence Anchor**: table: Table 1, swap fractions for three models and eight levels

### S2: Exemplary candour about what the theory does and does not do
The paper repeatedly and correctly states that Theorem 4.1 explains rather than is tested by the data, which is the right epistemic stance and rare in theory-plus-experiment submissions.
**Evidence Anchor**: text: Section 1, line 42, "The theorem explains the measurement; the measurement"

### S3: Robustness of the qualitative ordering across conventions and criteria
The ordering "half chosen before half land" survives four copy criteria and two switch-level conventions, with Wilson and bootstrap intervals, which makes the main qualitative claim credible on this dataset.
**Evidence Anchor**: table: Table 3, readouts under conventions and four criteria

### S4: A concrete, surprising non-landing number on the public model
Handed the exact field's state at s = 1, the public network ends off the training set for most samples. This is in visible tension with hybrid-sampler results that report copies after an early switch, and is potentially the most interesting finding in the paper.
**Evidence Anchor**: text: Section 2, line 87, "the public network ends off the training set for 95.6% of samples"

### W1: Delta over the collapse-time picture and hybrid samplers is narrow by the authors' own account
**Problem**: The related-work section concedes that the collapse-time literature (Biroli et al. 2024) and hybrid samplers (Bertrand et al. 2025, Liu et al. 2026, Dodson et al. 2026) "already describe an early decision and a late one", that the level at which the image is chosen is not claimed as new, and that the addition is "narrower": the network-first direction, and late non-landing measured at swept levels.
**Evidence Anchor**: text: Section 2, line 83, "What we add is narrower."
**Why it matters**: At NeurIPS the significance bar asks whether the work changes understanding or practice. A new swap direction plus a measurement that a non-memorising model does not land late is a useful refinement of an existing picture, not a new picture; the paper makes no method, detector (explicitly disclaimed) or mitigation claim that would carry it.
**Suggestion**: Make the tension in S4 the centrepiece: explain, with a like-for-like replication of Bertrand et al. or Liu et al. switch times and criteria on the same models, why the public EDM network does not land where their hybrid samplers report copies. A resolved discrepancy would be a significant contribution; the current framing leaves it as a caveat.
**Severity**: Major
**Confidence**: 4 — core area: memorisation in diffusion and flow models

### W2: The "choice" readout on the public model is not specific to the training set
**Problem**: The abstract says the network's state "already fixes the training image" and calls the unseen-image control "inconclusive". The control's actual result is that on the public model =L is unchanged when the exact field is rebuilt from the CIFAR-10 test set (0.900 seen vs 0.896 unseen at s = 1), and all five models reach 0.81 to 0.91 against unseen images.
**Evidence Anchor**: table: Table 18, public-model row at s = 1 (seen 0.900, unseen 0.896)
**Why it matters**: For the non-memorising model, which carries the "chosen early, landed late" headline, the "choice" is reproduced equally well by images the network never saw, so it is at least as well described as nearest-image basin geometry of the state as a choice of a training image. That removes much of the novelty of the network-first direction for the model that matters most; "inconclusive under our registered criterion" is accurate but undersells this in the abstract.
**Suggestion**: State the unseen-reference result for the public model in the abstract and Section 5.2, rename the readout (for example, "basin of the endpoint's nearest image") and reserve "chosen training image" for the memorising models where the fall is observed.
**Severity**: Major
**Confidence**: 3 — reading of the reported control; no independent re-analysis

### W3: The theory adds little that the experiments can use
**Problem**: Theorem 4.1 is described as a classical vanishing-perturbation argument with a relative perturbation; it is not tested; it is measured in EDM coordinates rather than its own (the authors did not record the theorem's quantities); and its landing hypothesis holds on the finite schedule for most samples that do not land.
**Evidence Anchor**: text: Section 6, line 286, "so these measurements do not separate the two outcomes"
**Why it matters**: A theory section that neither generates a tested prediction nor separates the outcomes it explains does not raise the paper's significance at a venue that values theory-practice integration; it consumes main-text space that could carry evidence.
**Suggestion**: Either derive and register one quantitative prediction from Theorem 4.1 or Proposition C.1 (the "capture curve" the authors list as planned) and test it, or shorten Section 4 to a proposition with a pointer and use the space for the appendix experiments.
**Severity**: Major
**Confidence**: 4 — standard judgement of theory-experiment integration; proofs not checked

### W4: Single dataset and a training-recipe confound limit generality
**Problem**: All trained-network evidence is CIFAR-10 32x32 class-conditional EDM with one deterministic sampler; the memorising subset models (10 Mimg, no augmentation) and the public model (200 Mimg, augmentation) differ in recipe as well as training-set size, and the 1000-image model is undertrained.
**Evidence Anchor**: text: Section 6, line 281, "between them is therefore not a contrast in training-set size alone"
**Why it matters**: The paper's contrast between memorising and non-memorising models is the backbone of the landing claim, and it is confounded; with one dataset, a NeurIPS reader cannot tell whether "chosen early, landed late" is a property of trained diffusion models or of this pair of recipes.
**Suggestion**: Run at least items (v) and (vi) of the authors' own planned list (second dataset; training-size grid with matched recipe and seeds), or a stochastic sampler, before claiming a general mechanism.
**Severity**: Major
**Confidence**: 4 — core area

### W5: Main text relies on a 15-page appendix labelled as moved from the main text
**Problem**: Appendix A is introduced as material "the conference version moves out of the main text" and holds the transfer theorem (cited as a contribution), the 1-D mechanism figure, the trained-network collapse experiments and the along-trajectory contraction analysis. The main-text Limitations discuss EXP-1, inpainting samples and Appendix D, none of which the main text introduces.
**Evidence Anchor**: text: Organisation of the appendix, line 505, "Appendix A holds the material that the conference version moves out of the main text."
**Why it matters**: Reviewers are not obliged to read appendices. The core swap claims can be judged from Sections 5.2 and Tables 1 to 3, but contribution bullet 3 and much of Section 6 cannot, and the framing invites the perception that the page limit is being circumvented.
**Suggestion**: Make the main text self-contained for what it claims: drop Theorem A.1 from the contribution list or bring a one-paragraph statement in; rewrite Section 6 so it refers only to experiments the main text describes; retitle Appendix A neutrally ("Supplementary results") and remove "conference version" language.
**Severity**: Major
**Confidence**: 4 — routine AC judgement on NeurIPS presentation

### W6: Companion submission overlap cannot be verified by the AC
**Problem**: Three background statements and a lemma with its proof are taken from an anonymous companion submission cited as "title withheld"; the paper does not say that an anonymised copy is provided in the supplement.
**Evidence Anchor**: text: Section 3, line 127, "Overlap with the companion submission. Propositions 3.1 and 3.2 and Theorem 3.3 are also the"
**Why it matters**: NeurIPS dual-submission policy turns on whether concurrent submissions are substantially similar. The declared overlap is small and openly disclosed, which is good practice, but without the companion the AC and reviewers cannot confirm it, and an anonymous "title withheld" reference is not normally sufficient.
**Suggestion**: Include the anonymised companion manuscript in the supplementary material and state so in the overlap paragraph; consider citing the lemma rather than reproducing its proof.
**Severity**: Major
**Confidence**: 3 — venue-policy reading; I have not seen the companion

### W7: Internal-planning residue and unverifiable "registration"
**Problem**: The text refers to a "registered criterion" in the abstract and Section 6 without a timestamped, verifiable registration, and the appendix contains internal language such as a reference to a numbered plan item that is not run.
**Evidence Anchor**: text: Appendix A.2, line 561, "planned item (vi), is not run."
**Why it matters**: Without a verifiable record, "registered" reads as an internal commitment and should not be given evidential weight in the abstract; plan-list residue reads as a working document rather than a paper.
**Suggestion**: Either give an anonymised timestamped registration (e.g. a hashed file in the supplement) or replace "registered" with "stated before the run"; recast the planned-experiments list as Future Work.
**Severity**: Minor
**Confidence**: 4 — presentation judgement

### W8: Checklist answers inconsistent with the paper
**Problem**: Q2 justification speaks of the control "planned" for the geometric reading, but Section 6 and Appendix F report it as run; Q5 answers Yes although the subset-model weights needed to rerun the EDM measurements are not released (the justification admits this); Q8 answers No while giving partial compute information.
**Evidence Anchor**: text: Checklist Q2, line 1395, "reading of the choice measurement with the control planned for it."
**Why it matters**: Checklist inconsistencies are flagged by reviewers and ACs and erode trust in an otherwise careful paper; Q8 = No is a self-inflicted negative that a short compute paragraph would fix.
**Suggestion**: Update Q2; either release the subset-model weights (anonymised) or answer Q5 with an accurate partial justification; complete the compute report and answer Q8 Yes.
**Severity**: Minor
**Confidence**: 5 — direct comparison of checklist and text

### W9: Broader-impact claims about audits are thin and one-sided
**Problem**: The statement positions the relative error as suited to audits by a party holding the training set, but the paper's own result is that the nearest-image distance is the better and cheaper detector; no negative impact (for example, use of choice levels to target extraction) is discussed although checklist Q10 answers Yes.
**Evidence Anchor**: text: Broader impact, line 472, "needs the training set and so suits audits rather than deployment"
**Why it matters**: No privacy seat is on this panel; as AC I note that the audit framing slightly overstates the practical value, and Q10 asks for both positive and negative impacts.
**Suggestion**: State plainly that audits should use the nearest-image distance, that the relative error is explanatory only, and add one sentence on possible misuse and its limits.
**Severity**: Minor
**Confidence**: 3 — adjacent area: privacy audits

### W10: Title and opening scope exceed the evidence
**Problem**: The title promises a general account of when trained diffusion models copy, and the abstract opens with flow and diffusion models, while the main-text evidence is one dataset with EDM diffusion models; flow-matching evidence is appendix-only and small-scale.
**Evidence Anchor**: text: Abstract, line 14, "Flow and diffusion models trained on a finite dataset"
**Why it matters**: A title and abstract broader than the hedged body is a common reviewer complaint and conflicts with checklist Q1.
**Suggestion**: Qualify the title (for example, adding "on CIFAR-10" or "a swap study") and open the abstract with the EDM setting.
**Severity**: Minor
**Confidence**: 4 — presentation judgement

### W11: Dense, notation-heavy exposition limits reach
**Problem**: The abstract and Section 5.2 rely on private shorthand (=L, =E, off-atom, lands, net->exact) and long multi-clause sentences; a reader outside the immediate subfield has to reconstruct the protocol from Figure 1's 13-line caption.
**Evidence Anchor**: text: Abstract, line 11, "it fixes an image and"
**Why it matters**: NeurIPS readership in generative modelling is broad; the core idea is simple and would land better with plainer prose.
**Suggestion**: Rewrite the abstract in plain terms and give a three-line protocol box before Table 1.
**Severity**: Minor
**Confidence**: 4 — presentation judgement

Dimension notes. D5 (warn): the main text is within nine pages and the core swap claims are judgeable from it, so this is not a block; the warn reflects W5, W7, W8, W10 and W11, all fixable without new results. D6 (block, repairable): in scope and policy-compliant on its face (overlap disclosed), so not fatal; but W1 to W4 together leave the contribution below main-track significance as delivered, and the fixes require new results (second dataset or matched training-size grid, a tested prediction, or a resolved comparison with prior hybrid samplers) rather than reframing alone. W6 must be cleared by supplying the companion before any acceptance.
