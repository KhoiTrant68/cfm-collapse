# Domain Review Report (Peer Reviewer 2)

Reviewer identity: a senior researcher in diffusion and flow-matching theory who works on the memorisation–generalisation transition, the empirical-optimal (closed-form) denoiser, speciation and collapse times, and the inductive biases of trained denoisers. Familiar with the EDM parameterisation and the Heun sampler.

Overall recommendation (domain seat input only; the synthesizer decides): Major Revision.

Reviewer confidence: 4 of 5. The theory and positioning are within my core expertise. I did not rerun any experiment. Confidence describes uncertainty and scope only.

Calibration status: `NOT_CALIBRATED`

contract_role: domain

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "Prior work is cited but its relation to the contribution is understated or imprecise"

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Summary Assessment

The paper swaps EDM's trained class-conditional CIFAR-10 denoiser for the exact empirical posterior mean partway through deterministic Heun sampling, in both directions. It builds the exact field once from the model's training images and once from an equal number of unseen images. It reports that memorising subset models settle on and land on training images from σ = 5, but on unseen images only late. The public 50k model behaves identically for seen and unseen references. The paper also states a per-trajectory landing condition (Theorem 4.1) with a radial identity, a partial converse and a sharpness example, plus EDM-coordinate and Heun-step versions (Propositions C.1 and C.2).

On domain accuracy, prior work is represented faithfully, the attributions are correct, and the proofs I checked are correct. The authors are unusually candid that the choice level is what posterior concentration predicts (Biroli et al. 2024) and that hybrid samplers already describe an early and a late decision.

My concerns are about what remains new and how it is framed:
- The title's "chosen early, landed late" describes the non-copying public model, and the paper shows that behaviour is generic. The models that copy land early.
- The "generic" result is largely predicted by nearest-neighbour posterior geometry, which the authors' own Appendix F shows. It is also predicted by known evidence that generalising diffusion models are insensitive to their specific training set. The latter is not discussed.
- Theorem 4.1 is correct but elementary. Its dichotomy, exact landing versus staying bounded away, is not realised by any trained trajectory, since every network-run endpoint is at a positive distance from its image.

The seen/unseen control and the 2000-image result are genuine contributions. As framed, however, the delta over Biroli et al., Dodson et al., Bertrand et al. and Liu et al. is smaller than the title and contribution list suggest.

### Criterion-Bound Judgements

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D2 domain_accuracy: representation of prior work | contract D2; card focus 1 | MEETS | text: §2 l. 82 "we do not claim it as new" | Collapse time, hybrid samplers and inductive-bias works are attributed correctly | I checked the citations against my knowledge of those works, not against every cited paper | no: no misrepresentation found |
| D2: novelty delta against the closest work | contract D2; card focus 1 | PARTLY_MEETS | text: §2 l. 90 "What we add is the combination" | The seen/unseen control is new, but the public-model result is predicted by geometry and by disjoint-training-set evidence that is not discussed | Some 2026 works cited are unknown to me | yes: drives the warn |
| D2: correctness of formal results | contract D2; card focus 2 | MEETS | equation: Theorem 4.1 (a)–(d) and App. C.1 Steps 1–4 | I verified the radial identity, the Grönwall step, the converse, sharpness, the Heun coefficients, ϱcrit and the Prop. B.2 loss computation | I did not recheck every step of Prop. C.2(d) | no |
| D2: fit between theory hypotheses and trained networks | contract D2; card focus 2 | DOES_NOT_MEET | text: §6 l. 287 "the data support landing to the off-atom criterion, not exact landing" | No trained trajectory meets (b)'s conclusion; the binary outcome does not separate copies from new images | The authors disclose this | yes: Major W3 |
| D2: interpretation of the "generic" finding | contract D2; card focus 3 | PARTLY_MEETS | table: Table 18 — public model seen 0.900 vs unseen 0.896 at s = 1 | The equality is expected from posterior argmax geometry plus non-memorisation | The statistical power of the comparison is a matter for the methodology seat | yes |

### S1: Accurate and candid positioning against collapse-time and hybrid-sampler work
The paper explicitly declines to claim the choice level as new, and Figure 8 ties it operationally to the excess-entropy collapse of Biroli et al. It also concedes that Bertrand et al., Liu et al. and Dodson et al. already describe an early and a late decision. This is a correct reading of those works and avoids the most common overclaim in this subfield.
**Evidence Anchor**: text: §2 l. 81–82 "we do not claim it as new"

### S2: The seen/unseen reference control addresses a real confound in hybrid-sampler readouts
Hybrid samplers built from training images alone cannot distinguish behaviour that is specific to the training set from behaviour any denoiser shows near any image. Building the exact field from an equal-size unseen set is a clean, cheap control, and the field would benefit from adopting it.
**Evidence Anchor**: table: Table 3 — "seen" versus "unseen" columns for =L and half-landing level

### S3: Training-specific landing without full memorisation (2000-image model)
The 2000-image model produces 47% new samples, yet lands on its training images from s = 5 against s = 0.23 for unseen images. This is a new empirical fact. It refines the binary memorise-or-generalise picture of Kadkhodaie et al. (2024) and the training-time accounts of Bonnaire et al. (2025) and Favero et al. (2026), and it is the most interesting result in the paper from a domain standpoint.
**Evidence Anchor**: table: Table 3, row "2000" — half land from s "≥5" seen versus "0.23" unseen

### S4: Correct statements and proofs
I checked the following, and all are correct:
- the radial identity εṅ = ⟨ê, x̂1 − a⟩ − n and its bound via (11);
- the integrating-factor argument in (b);
- the lower Grönwall bound in (c);
- the one-dimensional sharpness example in (d);
- the Heun affine weights κ and κ̄ and the threshold ϱcrit;
- the trapping-ball integration in Prop. C.1(ii);
- the loss computation of Prop. B.2, where the PDF text extraction garbles the fractions but the LaTeX gives 3/2 and 7/6, which are correct.

The remark that ϱ̄ < 1 is sufficient but not necessary (rotating fields) is accurate.
**Evidence Anchor**: equation: Theorem 4.1 (a)–(d), proof in Appendix C.1 Steps 1–4

### S5: Operational link between the swap readout and exact-posterior concentration
Figure 8 compares the =L curves with the share of noised test and training points at which the exact posterior has concentrated. This puts the empirical readout in the language of the statistical-physics collapse analysis and gives readers in that community a direct handle on it.
**Evidence Anchor**: figure: Figure 8 (a)–(c), blue posterior-concentration curves versus vermillion =L

### W1: The title and headline describe the generic behaviour of a non-copying model, not how copying happens
**Problem**: The title promises an account of when trained models copy, under the slogan "chosen early, landed late". The paper's own results are as follows:
- The models that copy (the 500-image models) and the partly memorising 2000-image model choose and land on their training images early, from σ = 5.
- "Landed late" holds for the non-copying public and 1000-image models, and only under exact→net, since the public model never lands on its own.
- The paper then shows that this late landing is the same for unseen images, so it is not about copying.

The slogan therefore labels the behaviour the paper shows to be unrelated to memorisation.
**Evidence Anchor**: text: title and Abstract l. 8 "Chosen Early, Landed Late: When Trained Diffusion" "A model that memorises lands on its training images"
**Why it matters**: Readers in this subfield will take the title as a mechanistic claim about memorisation (early choice, late collapse) that the paper's control refutes for the public model and does not support for the memorising ones.
**Suggestion**: Retitle and reframe around the control and its result: training-specific behaviour appears early (σ ≳ 5) and grows with memorisation, while the early-choice/late-landing pattern of a generalising model is generic.
**Severity**: Major
**Confidence**: 4 — core expertise: memorisation dynamics in diffusion models

### W2: The "generic" result is largely predicted by known geometry and by disjoint-training-set evidence that is not discussed
**Problem**: The paper's own measurements show that net→exact =L at s ≤ 1 adds almost nothing to the nearest reference image of the network's state, which is the exact posterior's argmax (88.6% against 89.6% on the public model). For a model that does not memorise, the state is no closer to training than to test images, so equal seen/unseen =L is expected. The same holds for exact→net: equal landing from states the exact field has contracted toward a seen or an unseen image amounts to saying the network has no train/test gap in its late denoising.

Prior work already established that generalising diffusion models are largely insensitive to which training images they saw:
- Kadkhodaie et al. (2024) train denoisers on non-overlapping subsets and obtain nearly identical samples above the memorisation transition. The paper cites them only as an inductive-bias account.
- Zhang et al. (ICML 2024) show the same consistency across models in the generalisation regime.

Neither is discussed in connection with the control. The "combination" claim is therefore accurate, but its information content on the public model is mostly a confirmation.
**Evidence Anchor**: text: §2 l. 90 "What we add is the combination"
**Why it matters**: It determines whether the main public-model finding is a mechanistic discovery or a sanity check. That distinction carries much of the significance argument at NeurIPS.
**Suggestion**:
- Present the public-model equality as the expected outcome under non-memorisation, citing the disjoint-subset results.
- Move the emphasis to the subset models and the 2000-image model, where the control is informative.
- State in the main text that =L is essentially the posterior argmax at the state (Appendix F).
**Severity**: Major
**Confidence**: 4 — core expertise: memorisation–generalisation transition literature

### W3: Theorem 4.1's dichotomy is not realised by trained networks, and its role in the main text is larger than its evidential weight
**Problem**: Theorem 4.1 separates trajectories that reach the atom (Z → a) from those that stay bounded away from it (inf n > 0). On every network-run EDM trajectory, including copies, the endpoint is at a positive distance from its image. The memorising model's own copies have median d1 ≈ 1.7, the relative error rises to about 0.99 at the last step, and the paper concedes that landing holds only "to the off-atom criterion". In the theorem's terms, therefore:
- every trained sample, copy or new, falls in the no-landing case;
- the hypothesis of (b) fails at the end for all of them, since e ≈ n with n not vanishing;
- the observable the paper actually uses, d1/d2 < 1/3, is not a quantity the theorem addresses.

Part (b) is, as the paper says, a classical vanishing-perturbation argument (Khalil, Ch. 9) applied to the radial distance. Yet the main text draws an empirical-sounding conclusion from it: "landing is decided by the contraction that the relative error leaves late in sampling, not by the size of the error".
**Evidence Anchor**: text: §4 l. 169 and §6 l. 287 "landing is decided by the contraction that" "the data support landing to the off-atom criterion, not exact landing"
**Why it matters**: The theorem is listed as one of three contributions and takes about 1.5 main-text pages including Figure 2. A NeurIPS reader will ask what it explains about trained models. As stated, it characterises an idealised exact landing that no trained network exhibits, and its partial converse (c) is on a different quantity, the radial ratio, from the sufficient condition, the relative error.
**Suggestion**: Either (i) state a finite-horizon version that bounds the endpoint distance n_K in terms of the accumulated late contraction C, which is what Prop. C.2(b) and the measurements actually use, and connect it to the d1/d2 criterion, or (ii) move Theorem 4.1 to the appendix and use the freed main-text space for the control and the 2000-image analysis. Rephrase l. 169–170 as a statement about the theorem, not about trained models.
**Severity**: Major
**Confidence**: 4 — core expertise: ODE analysis of exact and learned diffusion flows

### W4: "Choice" of a training image is semantically weak for a model whose endpoints are near-tied
**Problem**: For the public model, the "chosen" image is the nearest training image of an endpoint that is almost equidistant from its two nearest training images (median d1/d2 = 0.977). For those samples =L falls to 0.777. Calling this a choice, as in Figure 1(b), "image chosen", imports a memorisation reading that the paper itself later retracts with "=L is not a choice of a training image".
**Evidence Anchor**: text: §5.2 l. 223 "almost equidistant from its two nearest training images"
**Why it matters**: Terminology precision. Readers will conflate a nearest-neighbour index of a novel image with commitment to a training example.
**Suggestion**: Use "nearest-reference agreement" or similar for non-memorising models, and reserve "choice" for models whose endpoints are on-atom.
**Severity**: Minor
**Confidence**: 4 — core expertise

### W5: The parameterisation-null interpretation is imprecise
**Problem**: c_skip → 1 does not by itself force ϱ → 1. Because c_out ≈ σ, the network term c_out F_θ is O(σ), the same order as n on a trajectory that truly lands (n ∝ σ). A network with bounded F can therefore keep ϱ < 1, as the exact field does. ϱ → 1 follows instead from the endpoint lying at a finite distance from a together with the consistency of any denoiser (D(x,σ) → x as σ → 0 once n ≫ σ√d). That is a property of the outcome, not of EDM's parameterisation.
**Evidence Anchor**: text: App. A.6 l. 754 "therefore set by the parameterisation and says nothing about the sample"
**Why it matters**: Misattributing the effect to the parameterisation obscures the real point: the late relative error is largely bookkeeping on the final distance. This bears on how the "Not a better detector" paragraph is read.
**Suggestion**: Rephrase as follows: any consistent denoiser has ϱ → 1 at states whose distance to a stays bounded away from zero, and the c_skip x null shows that the network adds no contraction toward a beyond identity there.
**Severity**: Minor
**Confidence**: 4 — core expertise: EDM preconditioning

### W6: The setting of Section 3 (identifying labels, label noise) is not the regime of the experiments
**Problem**: Section 3 develops hard conditioning with identifying labels (Assumption 1(iii)) and label-noise exact fields, which is material shared with the companion submission. The experiments use class labels shared by 5000 images, that is, the unconditional exact field restricted to one class. That is the Biroli et al. and Kadkhodaie et al. setting, and only the posterior-mean form of m⋆ is used.
**Evidence Anchor**: text: §5.1 l. 182 "The class label is not identifying, so Theorem A.1(a) does not apply"
**Why it matters**: Main-text space and clarity of the theoretical frame. Card focus 3 asks whether class-conditional exact fields change the comparison with the unconditional theory. They do not, but the paper frames the setting as conditional theory that does not apply.
**Suggestion**: State upfront that class conditioning reduces to the unconditional empirical field per class, and move Propositions 3.1–3.2 and Theorem 3.3 to the appendix.
**Severity**: Minor
**Confidence**: 4 — core expertise

### W7: The main text states the theorem in flow-matching coordinates but measures in EDM coordinates
**Problem**: The measurements are of Proposition C.1's quantities, with n = |x − a|, not of Theorem 4.1's, where n_t = |tx − a|. At mid-range σ these differ by a term of order σ|a|/(1+σ). Prop. C.1 is a correct EDM analogue, so this is not an error, but the operative statement is in the appendix.
**Evidence Anchor**: text: §6 l. 272 "On EDM models we measure the quantities of Proposition C.1 in EDM"
**Why it matters**: Readers who check Section 5 against Section 4 find a mismatch in the very quantity measured.
**Suggestion**: State the main-text theorem in EDM coordinates (Prop. C.1 form), or give the coordinate change once in Section 4.
**Severity**: Minor
**Confidence**: 4 — core expertise

### W8: "Does not depend on the training set" needs scoping against membership-inference evidence
**Problem**: Membership-inference work reports train/held-out signals on CIFAR-10 diffusion models (Carlini et al. 2023; Duan et al. 2023), and the paper cites a train/held-out denoising gap at medium noise (Kaiser and Kollmann 2026). The readouts here are coarse: the nearest-image index and the d1/d2 threshold. With 500 samples, a seen/unseen difference of a few points cannot be excluded (Wilson intervals of about ±3 points). The paper's sentence generalises from these readouts to independence from the training set.
**Evidence Anchor**: text: §5.2 l. 212 "A readout that is the same for both sets does not depend on the training set."
**Why it matters**: Without the qualifier, the claim reads as being in tension with established membership signals.
**Suggestion**: Scope the sentence to these readouts, state the resolution of the comparison, and add one sentence reconciling it with the membership-inference results.
**Severity**: Minor
**Confidence**: 3 — adjacent subfield: membership inference

### W9: Missing related work on when decisions are made during sampling
**Problem**: Several relevant works are absent:
- Sclocchi, Favero and Wyart (PNAS 2025) show a phase transition at intermediate noise beyond which high-level features are fixed. This is a direct theoretical counterpart to an "early choice".
- Wang and Vastola (TMLR 2024) show that at moderate to high noise the learned score is dominated by its Gaussian approximation and at small noise by a coarse-grained mixture approximation of the training data. This is relevant to why an early choice is generic.
- Zhang et al. (ICML 2024) are relevant as noted under W2.
**Evidence Anchor**: absence: §2 and Appendix A.2 — expected discussion of phase-transition and Gaussian-score accounts of when sample features are fixed; checked §1, §2, Appendix A.2, Appendix E, reference list
**Why it matters**: Completeness of the comparison set for the "early choice" claim.
**Suggestion**: Add these works to the "Two times" paragraph of Appendix A.2 and briefly in Section 2.
**Severity**: Minor
**Confidence**: 4 — core expertise

### Detailed Comments

#### Literature review
- **Coverage**: Strong on exact-field memorisation, collapse times, hybrid samplers and inductive bias. Missing are the disjoint-training-set and reproducibility evidence (W2) and phase-transition and Gaussian-score accounts (W9).
- **Integration**: There is genuine synthesis, not enumeration. Table 16's mapping of the Bertrand and Liu switch times onto the EDM axis is useful, and its caveats are correct.
- **Gap argument**: Persuasive for the control. Weaker for the public-model conclusion (W2).

#### Theoretical framework
- **Appropriateness**: The radial-distance and relative-error framework is natural and correctly executed.
- **Application depth**: The theory is stated but, by the authors' admission, not tested. Its dichotomy is not observed (W3).
- **Alternatives**: A finite-horizon bound on n_K through the late contraction C would connect to the data.

#### Argument accuracy
- **Facts**: I found no factual misstatements about prior work. The Proposition 3.1 attribution to Baptista et al. (Theorem 6.4) and the Theorem 3.3 attribution to Wan et al. (Theorem 5.3) are appropriate.
- **Terminology**: "Choice" (W4), the parameterisation attribution (W5), and "collapse" used for both a training-time variance collapse and the sampling collapse time. The last is flagged in Appendix A.2 but could confuse readers.

#### Contribution to the field
- **Incremental contribution**: (i) a seen/unseen control for exact-field swaps; (ii) evidence that training-specific landing precedes full memorisation (2000-image model); (iii) an elementary, correct landing condition.
- **Overclaiming**: The title and the contribution bullet on the theorem (W1, W3). The body text is otherwise well hedged.

#### Missing key references
- Zhang, Zhou, Lu, Guo, Wang, Shen and Qu, "The Emergence of Reproducibility and Consistency in Diffusion Models", ICML 2024 (arXiv:2310.05264). Generalising models give nearly the same output from the same noise regardless of training details, which bears on W2.
- Sclocchi, Favero and Wyart, "A phase transition in diffusion models reveals the hierarchical nature of data", PNAS 2025 (arXiv:2402.16991). A theory of when features are fixed during sampling (W9).
- Wang and Vastola, "The Unreasonable Effectiveness of Gaussian Score Approximation for Diffusion Models and its Applications", TMLR 2024 (arXiv:2412.09726). Early sampling is governed by a Gaussian approximation of the data (W9).
- Kadkhodaie et al. 2024 (already cited): cite also for the disjoint-subset experiment (W2).
- Carlini et al. 2023 and Duan et al. 2023 (already cited): use them to scope the "does not depend on the training set" claim (W8).

~~~yaml suggested-references
- title: "The Emergence of Reproducibility and Consistency in Diffusion Models"
  authors: ["Zhang, H.", "Zhou, J.", "Lu, Y.", "Guo, M.", "Wang, P.", "Shen, L.", "Qu, Q."]
  year: "2024"
  doi: null
  arxiv_id: "2310.05264"
- title: "A phase transition in diffusion models reveals the hierarchical nature of data"
  authors: ["Sclocchi, A.", "Favero, A.", "Wyart, M."]
  year: "2025"
  doi: "10.1073/pnas.2408799121"
  arxiv_id: "2402.16991"
- title: "The Unreasonable Effectiveness of Gaussian Score Approximation for Diffusion Models and its Applications"
  authors: ["Wang, B.", "Vastola, J. J."]
  year: "2024"
  doi: null
  arxiv_id: "2412.09726"
- title: "Generalization in diffusion models arises from geometry-adaptive harmonic representations"
  authors: ["Kadkhodaie, Z.", "Guth, F.", "Simoncelli, E. P.", "Mallat, S."]
  year: "2024"
  doi: null
  arxiv_id: null
- title: "Extracting training data from diffusion models"
  authors: ["Carlini, N.", "Hayes, J.", "Nasr, M.", "Jagielski, M.", "Sehwag, V.", "Tramèr, F.", "Balle, B.", "Ippolito, D.", "Wallace, E."]
  year: "2023"
  doi: null
  arxiv_id: "2301.13188"
- title: "Are diffusion models vulnerable to membership inference attacks?"
  authors: ["Duan, J.", "Kong, F.", "Wang, S.", "Shi, X.", "Xu, K."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "Dynamical regimes of diffusion models"
  authors: ["Biroli, G.", "Bonnaire, T.", "de Bortoli, V.", "Mézard, M."]
  year: "2024"
  doi: "10.1038/s41467-024-54281-3"
  arxiv_id: "2402.18491"
- title: "Nonlinear Systems"
  authors: ["Khalil, H. K."]
  year: "2002"
  doi: null
  arxiv_id: null
~~~

### Questions for Authors
1. On the public model, how large a seen/unseen difference in =L or in the half-landing level could your 500-sample comparison detect? Is the null result consistent with the membership signals reported for CIFAR-10 diffusion models?
2. Can you state a finite-step bound on the final distance n_K in terms of the late contraction C, and check it against the measured d1? That would connect Theorem 4.1 to the off-atom criterion.
3. For the 2000-image model, do the samples that land on training images under exact→net from s = 5 coincide with the model's own on-atom samples? Or does the network land on training images it would not reach on its own?
4. Does the seen/unseen gap at σ = 5 on the subset models persist when the unseen set is matched in nearest-neighbour density to the training set, that is, with comparable d1/d2 distributions at noised points?

### Minor Issues
- The public model's half-landing level is 0.51 in Table 2 (all 5000 training images per class) but 0.56 in Table 3 and the abstract (a 1000-per-class seen set). State the difference where both numbers appear.
- Line 165 calls (b) "a classical vanishing-perturbation argument". Consider also citing Pidstrigach (2022) at that point as the closest diffusion-specific predecessor of a perturbation-to-endpoint result.
- "Collapse" is used both for training-time variance collapse (Section A.4) and for sampling-time collapse (Biroli et al.). Use distinct terms in the main text.
