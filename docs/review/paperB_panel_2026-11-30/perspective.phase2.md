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
trigger: "Practical implications are plausible but under-substantiated or under-scoped"

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Reviewer Identity and Scope

Peer Reviewer 3, practitioner perspective: an engineer who deploys image generative models and builds replication-checking tooling (sampling-time mitigation, training-data attribution). My review asks three questions: whether the results can be used for mitigation (for example, swapping or intervening at noise levels from about 0.14 to 1); whether the paper explains why the public model behaves differently from the memorising model; and how far CIFAR-10 class-conditional results carry over to large text-conditioned models. Blind spot: I did not check the proofs in Appendices A and B, or whether the theorems are correct. My comments on Theorem 4.1 cover only what it implies for practice. No review-target criteria were bound for this run, so I make no venue-fit claim.

### Summary Assessment

The paper separates two events along an EDM sampling trajectory. Which training image a trajectory is headed for is fixed around a noise level of 1. Whether the sample actually lands on that image is decided later, by the late field. The paper backs this with a two-direction denoiser swap that is easy for practitioners to follow. It is unusually candid about practical value. It says plainly that the relative error is not a better detector than the distance from the denoiser output to the nearest training image, and that no mitigation is tested. For a tooling engineer, the main gap is that the paper does not spell out what its own data imply for sampling-time mitigation. The memorising network lands from every state it is handed and has already chosen most of its images by a noise level of 5. So, on that evidence, an intervention in the 0.14 to 1 window that keeps the same network would not stop a copy. The Implications paragraph in the Conclusion still says mitigation methods can "therefore" act at two stages. The difference between the public model and the subset models is not isolated from differences in training recipe. Nothing in the paper speaks to text-conditioned or latent-space models, which is where replication tooling is actually deployed. None of this makes the paper misleading, because the hedges are there. But the practical implications are under-substantiated and under-scoped, so I score D4 warn and not block.

### S1: Explicit refusal to claim a detector

The paper reports, and puts up front, that the theory-derived quantity does not beat a simple baseline. For tooling engineers this is the most useful sentence in the paper: it tells us not to build a relative-error detector, and that the distance from the denoiser output to the nearest training image at a noise level of about 1 is enough (AUC 0.988 on the 2000-image model). Few papers on memorisation mechanisms are this direct about practical value.
**Evidence Anchor**: text: §1 Introduction, final paragraph "We do not claim a better detector of memorisation."

### S2: An intervention design practitioners can reuse

The paired net→exact and exact→net swaps at one swept level, with =L and =E bookkeeping, are a clean causal probe. They show which part of the trajectory a hybrid sampler would have to change. The authors also flag that the off-atom column of net→exact is uninformative by construction, which saves readers from a common misreading. Attribution tooling could adopt the same probe to localise where a model commits to a training example.
**Evidence Anchor**: table: Table 1, net→exact =L column and exact→net off column across the eight swap levels for the three models

### S3: Accessible framing for adjacent readers

Figure 1, the airport and landing analogy, Figure 3 and the one-dimensional Figure 4 let a non-theorist follow the two decisions without the proofs. The paper also says in plain words that the exact field needs the training set.
**Evidence Anchor**: figure: Figure 1, the three marks on the noise axis and the two swap directions on the right

### W1: The mitigation reading in the Conclusion goes beyond what the swaps show, and leaves out their negative implication

**Problem**: The Introduction is careful: the results only suggest at which noise levels a method could act, and no method is tested. The Implications paragraph of the Conclusion then states that methods against memorisation can therefore act at two stages: where the image is chosen, and late, where landing is carried out. The methods cited there are other authors' methods. The paper's own data, read from a deployer's side, cut against a simple sampling-time fix with the same network. Handed the exact field's state, the memorising 500-image model lands every sample at every swap level. Its 19 non-copying samples avoid landing only because of the state the network reaches above a noise level of 5, and 93% of its images are chosen by a noise level of 5. On a memorising model, then, the late field contracts onto whatever image is nearby. An intervention in the 0.14 to 1 window that keeps the same network should not prevent the copy. Only replacing the late field (for example with a generalising model's denoiser) or changing the state before a noise level of about 5 would. No swap with a non-memorising network as the late field was run, so even that route is untested.
**Evidence Anchor**: text: §7 Conclusion, Implications paragraph "memorisation can therefore act at two stages"
**Why it matters**: An engineer skimming Conclusion and Implications could read a two-stage sampling-time recipe into it. The paper's own exact→net data on the memorising model point the other way for late-window interventions that reuse the memorising network.
**Suggestion**: Rewrite the Implications paragraph so that it says what the swaps imply for a deployer. On a memorising network, late-window interventions must replace the late field and not perturb the state, and early choice happens above a noise level of 5. Label the two-stage statement as a hypothesis. If feasible, add one cheap swap: the public network as the late field below s, on the memorising model's states. This is the hybrid a practitioner could actually deploy.
**Severity**: Major
**Confidence**: 4. Core expertise: sampling-time mitigation and hybrid samplers.

### W2: Why the public model differs is not separated from training-recipe differences

**Problem**: The contrast at the centre of the paper is between the public model, which never lands from the exact field's state at a noise level of 1 and lands half of its samples only from about 0.5, and the 500-image model, which lands from every state. The subset models were trained here for 10 Mimg without augmentation and with batch size 128. As far as I know, the public EDM CIFAR-10 checkpoint was trained with a different recipe: a much longer schedule, a larger batch, and EDM's non-leaky augmentation with augmentation conditioning. Appendix D does not state the public model's recipe. The paper therefore cannot attribute the public model's non-contracting late field to training-set size alone. Augmentation and training length are plausible causes in their own right, since augmentation makes the effective training set larger than 50000. The only intermediate model, the 1000-image model, was stopped at 0.5 Mimg and is described as likely undertrained, which confounds size with training time again. The Open questions list locality, smoothing and normalisation as candidate causes, but not the recipe.
**Evidence Anchor**: text: §5.2 Landing in EDM image models "with the same architecture trained here for 10 Mimg without augmentation on class-balanced subsets"
**Why it matters**: To a practitioner, "why the public model does not copy" is the actionable question: which training choice buys a non-contracting late field. As written, the reader cannot tell whether dataset size, augmentation or schedule length is responsible.
**Suggestion**: State the public checkpoint's training recipe in Appendix D. List augmentation and training length as confounds in §6. Planned experiment (vi) already includes one augmented model; promote it, or at minimum cite it explicitly as the test of this confound. Avoid wording that implies the size difference alone explains the contrast.
**Severity**: Major
**Confidence**: 3. Practitioner familiarity with the EDM release; I did not verify the public checkpoint's exact configuration against its release notes.

### W3: No discussion of transfer to text-conditioned or latent-space models

**Problem**: The title and abstract speak of trained diffusion models in general. All image evidence comes from class-conditional, pixel-space CIFAR-10 models with 50 to 5000 images per class, and the scale item among the planned experiments is still class-conditional (full CIFAR-10 or ImageNet-64). Replication in deployed systems is largely a text-conditioned, latent-space phenomenon, driven by duplicated training images and specific prompts, and shaped by classifier-free guidance. Three points matter for transfer, and the paper discusses none of them. (a) With near-unique captions, the exact conditional field is close to the paper's own identifying-label case, where every trajectory copies. So the reference against which landing is measured changes character, and the class-posterior picture of a choice made among many images may not apply. (b) In latent diffusion, the field acts on autoencoder latents. Landing in latent space and copying in pixel or perceptual space can differ. (c) The exact field over a web-scale training set cannot be computed as a full posterior mean, so the swap probe itself would need an approximation (for example, nearest neighbours) that the paper does not discuss.
**Evidence Anchor**: absence: §6 Limitations and planned experiments and §7 Conclusion — expected a discussion of how the two-decision picture and the exact-field probe transfer to text-conditioned latent diffusion models with near-unique captions; checked Abstract, §1, §2, §6 including planned items (vii) and (viii), §7, Broader impact statement
**Why it matters**: The audience most likely to act on "where landing is decided" is deployers of text-to-image systems. Without a scoping paragraph, they may assume the noise-level thresholds (about 1 for choice, about 0.14 for loss of contraction) carry over.
**Suggestion**: Add a short paragraph to §6 that says the noise-level numbers are specific to EDM's CIFAR-10 schedule and class conditioning, and that covers points (a) to (c). Consider narrowing the title or abstract to class-conditional image models, or add one small text-conditioned or latent-space pilot.
**Severity**: Major
**Confidence**: 4. Core expertise: deploying text-to-image models and building replication checks on them.

### W4: The copy criterion is not the one replication tooling uses

**Problem**: A sample counts as a copy when its pixel-space L2 distance to the nearest training image of its class is less than one third of its distance to the second nearest. In practice, replication checks use perceptual or copy-detection embeddings, and they also flag partial or content-level copies that pixel L2 misses. The paper cites structural memorisation work, but does not relate its criterion to these metrics. On the public model the learned endpoint is almost equidistant from its two nearest images (median d1/d2 0.977), so the ratio criterion is also sensitive to neighbour density.
**Evidence Anchor**: text: §5.2 Measurement protocol, On-/off-atom bullet "class is less than 1/3 of that to the second nearest"
**Why it matters**: The "no copies on the public model" result and the AUC values may not match what a deployment-side copy detector would report.
**Suggestion**: Report the main swap and detection results also under one embedding-based copy metric, or state explicitly that the results hold for exact pixel-space copies only.
**Severity**: Minor
**Confidence**: 4. Core expertise: replication-detection metrics.

### W5: Framing it as "audits rather than deployment" leaves out a concrete use the data supports

**Problem**: The Broader impact statement places the relative error in audits and not in deployment, on the grounds that it needs the training set. But a model provider does hold its training set, and the paper's own baseline (the distance from the denoiser output to the nearest training image at a noise level of about 1, AUC 0.988) suggests a cheap sampling-time filter: check partway through sampling, then resample or redirect flagged trajectories before the late steps. The paper does not quantify this. It reports no false-positive rate at a usable operating point, no compute saving compared with checking the final output, and no nearest-neighbour cost at scale. It also does not say whether the check needs anything beyond a standard nearest-neighbour index.
**Evidence Anchor**: text: Broader impact statement "training set and so suits audits rather than deployment"
**Why it matters**: The finding that is most deployable here sits in the baseline, not in the theory. The paper's framing hides it.
**Suggestion**: Add two or three sentences, and if possible one table row, on the baseline used as a mid-trajectory filter: an operating point, the share of flagged samples that would have copied, and the cost relative to an end-of-sampling check. Revise the audit-versus-deployment sentence so that it separates third-party auditors from model providers.
**Severity**: Minor
**Confidence**: 4. Core expertise: building sampling-time replication filters.

### W6: The swap evidence covers a narrow sampling setting and leaves out the most deployment-like model

**Problem**: All swaps use one latent seed, the deterministic 18-step Heun sampler and no guidance. The balanced 2000-image model is left out of the swaps, as are stochastic samplers, few-step solvers and guided sampling. That model, on which about half of the samples copy, is the regime closest to partial memorisation in deployed models. The window swaps cover only the public model.
**Evidence Anchor**: text: §6 Scope of the experiments "They leave out the 2000-image model, on which half of"
**Why it matters**: Practitioners sample with stochastic or few-step solvers and with guidance. The crossover levels (half land from 0.51, choice by about 1) may move under those settings.
**Suggestion**: Run planned item (iii) at least on the 2000-image model. Report one stochastic-sampler variant of the exact→net swap.
**Severity**: Minor
**Confidence**: 4. Core expertise: sampler configuration in deployed systems.

### Questions for Authors

1. With the public network as the late field and the memorising 500-image network above s, do the memorising model's copies stop landing? At which s?
2. What was the public checkpoint's training recipe (duration, batch, augmentation), and do you expect augmentation to change the late-field contraction?
3. How would you define or approximate the exact field for a text-conditioned model whose captions are nearly unique, and does the two-decision picture survive in that regime?
4. At an operating point with a 1% false-positive rate, what share of eventual copies does the nearest-image distance at a noise level of about 1 catch on the 2000-image model?

### Cross-Disciplinary Reading Recommendations

Practitioner work on replication detection with copy-detection embeddings, and on mitigation in text-to-image models (caption and prompt interventions, training-data deduplication), would help situate the Implications paragraph. Wen et al. (2024) and Somepalli et al. (2023), already cited, are the natural anchors for the text-conditioned scoping paragraph suggested in W3.
