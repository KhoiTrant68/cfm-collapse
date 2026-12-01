contract_role: da

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: block
trigger: "a plausible rival explanation of the main result that the paper neither tests nor rules out"
block_class: repairable

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Calibration Status
`NOT_CALIBRATED`

Seat reports always emit NOT_CALIBRATED: the final panel topology is not knowable until every seat has completed.

### Criterion-Bound Judgements

| Dimension / criterion | Criterion source | Judgement | Linked findings | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D3 core thesis survives the strongest rival explanation | contract D3; DA challenge 1 and 4 | DOES_NOT_MEET | C1, M1 | The "chosen early" half has an untested geometric rival; the "landed late" half is close to definitional for a non-memorising model | Rival is argued from the paper's own Figure 8 and Table 12, not from new data | yes: the title claim depends on it |
| D3 inference chain from evidence to headline claims | contract D3; DA challenge 4 | PARTLY_MEETS | M4, M5 | The paper's hedging is honest, but the main theorem is not tested and the only new prediction was refuted | none identified | yes |
| D3 scope of conclusions (overgeneralisation) | contract D3; DA challenge 5 | PARTLY_MEETS | M3, M6 | One dataset, one sampler, one latent seed, confounded model pairs; title and abstract speak of flow and diffusion models generally | none identified | no alone; yes jointly with C1 |
| D3 evidence selection (cherry-picking) | contract D3; DA challenge 2 | PARTLY_MEETS | M2, M3 | The headline 97% figure on the public model rests on 23 of 500 samples; the balanced 2000-image model is left out of the swaps | none identified | no alone |
| D3 "so what?" test | contract D3; DA challenge 8 | PARTLY_MEETS | M7 | The relative-error quantity does not beat the nearest-image baseline and no mitigation is tested | Significance is ultimately the editor seat's call | feeds D6 only |

These judgements are not totalled, weighted, or mapped to severity.

### What the paper genuinely does well

The paper is unusually candid. It states that net-to-exact ends on a training image by construction, that the final-step separations are bookkeeping, that the theorem is not tested, that its one new prediction was refuted, that the relative error is not a better detector, and that the model contrast is confounded by training regime. The network-first swap is a clean intervention, and the paired reporting of both swap directions on the same latents is a good design. None of the challenges below rests on the paper hiding anything; they rest on what the honest caveats leave of the headline.

### Strongest Counter-Argument

The title and abstract say that a trained network "chooses" a training image early and "lands" on it late, and that these are separate events. A sceptic would say neither half is a property of the network.

"Chosen early" is a property of the exact posterior, not of the network. At sigma near 1 on CIFAR-10 class subsets, the exact posterior mean evaluated at almost any point, including noised test images that no network produced, already puts most of its weight on one training image (Appendix D, Figure 8: half of noised test points at sigma 3.8 and 90% at sigma 2.0, against the network's 2.5 and 0.95). Net-to-exact then lands on the training image nearest to the state at the switch; the network's own endpoint is a small continuation of that same state, so its nearest training image agrees with high probability. The =L share therefore measures path continuity plus the exact field's basin geometry. Any smooth sampler, trained or not, would show an "early choice" on the same clock. For the public model the "chosen" image is the nearest neighbour of a novel output that is almost equidistant from two training images (median d1/d2 of 0.977); calling it the image the network chose is a label, not a finding.

"Landed late" is close to definitional. A model that does not memorise its training images cannot reconstruct a specific training image from a state at sigma 1 (heavy noise in [-1, 1] pixels); if it could, it would be memorising at that level. That the public model fails to land from the exact field's state, while a 500-image model trained for 10 Mimg without augmentation succeeds, restates which model memorises.

What remains is a conditional landing theorem that the paper says its data do not test, and a contraction statistic that does not beat the nearest-image distance. Read this way, the paper describes known geometry with a new vocabulary and does not yet show that the network makes a choice that the training-set geometry did not already make.

### Ignored Alternative Explanations

1. Posterior-concentration null (attacks C1). The =L clock equals the exact posterior's concentration clock at arbitrary points. A null control is missing: re-noise each network endpoint to level s and hand it to the exact field, or run net-to-exact from the states of a non-memorising non-network smoother (for example a Gaussian-kernel or patch-based denoiser). If =L is equally high, the "choice" is generic proximity.
2. Underfitting of training-image detail (attacks M1). Landing failure of the public model from the exact state can be explained by a denoiser that has not stored high-frequency detail of specific training images, without any special "late contraction" property. A control would compare exact-to-net from noised training images against exact-to-net from noised held-out images at the same level: if landing (to the respective target) is similar, the late field is not specifically failing to contract toward training images.
3. Training-regime confound (attacks M3). Augmentation, 20x more training, and undertraining (the 1000-image model at 0.5 Mimg) each predict the observed landing contrasts without reference to the sampling-time story.

### Missing Stakeholder Perspectives

- Holders of training data that a deployed model might reproduce (the audit framing addresses auditors only).
- Practitioners who need a mitigation rather than a description; the implications paragraph offers only untested hypotheses.

### Unexamined Premise

The paper assumes that the nearest training image in raw pixel distance within the class is the right referent for "the image the sampler heads for" and for "a copy". With 5000 images per class and median d1/d2 near 1 on the public model, the identity of the nearest image is unstable, and the d1/d2 < 1/3 threshold is a relative criterion whose landing levels move with the threshold (Table 13). Every "choice" and "landing" number inherits this premise. Perceptual or feature-space distances, which the replication literature uses, are not tried, and the stored outputs cannot support them (Table 12 caption).

### Logic-chain notes and minor issues (non-table)

- The window-swap result (landing depends on the handed state, not on the late field alone) cuts against the clean two-decision story; the paper absorbs it by restating the claim as "late field and handed state", which is less falsifiable than the original framing (see M5).
- For the memorising model, a trajectory's outcome can be fixed above sigma 5, and its 19 own off-atom samples fail because of the state reached above sigma 5. So the two decisions separate only for non-memorising models and only at model level; the abstract's "separate events" reads as general.
- Section 5.1 (collapse under hard, identifying labels) is a setting where each label names one training example; collapse there is expected, and the section is not needed for the main thesis. In a 9-page version it is the obvious cut.
- The theorem's quantities are defined in flow-matching coordinates, the measurements in EDM coordinates; the bridge (Proposition B.1) is in the appendix and the theorem-coordinate quantities were not recorded.
- The disclosure states that a last-step hypothesis added to Proposition B.2 has been checked only by model-based audits. The certificate in Section 5.4 relies on it; the paper says the certificate checks implementation only, which limits the damage, but a stated proposition with an unverified hypothesis should be flagged in the statement itself.
- Page limit: the paper still stands after a cut to 9 pages only if Table 1, Table 2 (or Figure 6), Table 12's near-tie split and Table 4 stay in the main text; the planned-experiments list, the Section 5.1 collapse study and the Heun certificate can move. Once cut, the hedges carry more of the main text and the positive contribution becomes thinner, which sharpens M7.

### Observations (Non-Defects)

- The candid reporting of a refuted prediction is a strength of scientific practice, even though it weakens the thesis.
- The 87.9% versus 2.6% split among samples whose learned and exact images differ does rule out "the latent decides"; it does not rule out "the state's location decides" (C1).

### Issue List

#### CRITICAL

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|---|---|---|---|---|---|
| C1 | D3 core thesis; stronger counter-narrative | The headline "choice" result (network fixes the image by sigma near 1) has a simpler rival that the paper reports but does not test as a rival: the exact posterior concentrates on one training image at the same levels at arbitrary points, including noised test images no network produced, and net-to-exact lands on the training image nearest to the handed state, which by path continuity is the network endpoint's nearest image. The =L share then measures continuity plus training-set basin geometry, not a choice by the network. Since the paper's claimed novelty is that the network-first direction shows a network can fix an image and not reach it, this rival, if it holds, removes the "chosen early" half of the title claim. Repairable by a null control (re-noised endpoints or a non-network smoother handed to the exact field) and by reframing if the null matches. | text: Appendix D, Choice and the exact posterior "On the public model the network’s choice falls in this range" | 4 — core argument analysis from the paper's own Figure 8 and Table 12; no new data | — | — |

#### MAJOR

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|---|---|---|---|---|---|
| M1 | D3 so-what; alternative explanation | The "landed late" evidence (the public model handed the exact state at s = 1 ends off the training set for 95.6% of samples) is close to definitional: a model that does not memorise cannot reconstruct a specific training image from heavy noise. The paper needs a held-out control (exact-to-net from noised held-out images versus noised training images) to show the late field fails specifically at contracting toward training images rather than simply not storing their detail. | table: Table 1, public model, exact→net "off" column at s = 1 and s = 0.5 (0.956, 0.492) | 4 — reasoning from the paper's swap design | — | — |
| M2 | D3 cherry-picking | The abstract's "at least 97% of samples whose output is not nearly equidistant" figure is, on the public model, computed on 23 of 500 samples; 95% of public-model outputs are near-tied and those samples carry the gap down to about 83%. Presenting the 97% figure alongside the 83% figure in the abstract gives the small subset equal weight. | text: Table 12 caption "23, 133 and 488 samples" | 5 — numbers read directly from Table 12 | — | — |
| M3 | D3 confound and evidence selection | The memorising and non-memorising models differ in training length, augmentation and (for the 1000-image model) undertraining, and the balanced 2000-image model, the one model where the outcome is mixed and the test would be most discriminating, is left out of the swaps. The model-level separation claim therefore rests on contrasts that the training-time account explains equally well. | text: §6 Scope of the experiments "They leave out the 2000-image model, on which half of the samples land" | 4 — design reading | — | — |
| M4 | D3 logic chain (theory to evidence) | Theorem 4.1 is called the main result, yet its hypothesis (b) holds on the finite schedule for most samples that do not land, part (c) is asymptotic and uncheckable on 18 steps, and the measured quantities are in different coordinates. The theorem therefore does not discriminate the outcomes the experiments measure, so the paper's main result and its main evidence are logically disconnected. Either demote the theorem or add a test whose outcome it predicts (e.g. planned item ii). | text: §6 Scope of the experiments "for most samples that do not land, so these measurements do not separate the two outcomes" | 4 — reading of theorem statement against §5.4 | — | — |
| M5 | D3 internal consistency | The only prediction that did not restate earlier runs (median d1 depends only on the lower window edge) was refuted: the window (0.1, 0.5] leaves 21% off-atom versus 0.2% for (0.1, infinity). Landing thus depends on the state handed from above, which is the early phase. This undercuts "separate events": the early field influences whether landing happens, not only which image. The post hoc restatement to "late field and handed state" is not tested by a control that fixes the handed state and varies only the late field, which the paper says is not run. | table: Table 2, window rows, σlo = 0.1, σhi = 0.5 (off-atom 21 [18, 25], median d1 4.16) | 4 — read from Table 2 and §5.3 | — | — |
| M6 | D3 overgeneralisation | Title and abstract speak of trained diffusion models and flow models in general; the image-scale evidence is one dataset at 32x32, one architecture family, class-conditional EDM, one deterministic sampler and one latent seed, with no image-scale flow-matching model. The claims should be scoped in title and abstract, or a second dataset (planned item v) added. | text: §6 Scope of the experiments "experiments use one dataset, three fully trained subset models" | 4 — scope reading | — | — |
| M7 | D3 so-what | The paper's own measurements show the relative error and late contraction do not detect copies better than the nearest-image distance (AUC 0.983 versus 0.990), no mitigation is tested, and the theorem is untested. For a conference audience the remaining contribution is a descriptive vocabulary for two swap curves; the paper does not state what a practitioner or theorist would do differently. | table: Table 4, 2000 images, AUC baseline versus C (0.990 / 0.983) | 3 — significance judgement overlaps with the editor seat | — | — |

