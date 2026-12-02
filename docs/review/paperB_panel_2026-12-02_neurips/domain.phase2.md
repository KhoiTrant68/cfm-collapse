contract_role: domain
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "terminology or framing that overstates scope"

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Domain Review Report (Peer Reviewer 2)

**Reviewer Identity.** Senior researcher in diffusion and flow-matching generative models, focused on memorisation versus generalisation: closed-form and empirical-score analyses, critical-time theory, hybrid closed-form samplers, copy-detection work. Hands-on experience training and sampling EDM models.

**Overall Recommendation.** Major Revision (seat view; the decision belongs to the synthesiser).

**Confidence Score.** 4. I know the closed-form and critical-time literature and EDM in practice well. I spot-checked seven cited 2026 or late-2025 preprints online. I did not check every pinpoint reference, and I did not re-derive the appendix proofs.

**Calibration Status.** `NOT_CALIBRATED`

**Criterion-Bound Judgements.**

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D2 domain_accuracy | contract D2 (no venue criteria bound; criteria_binding_unavailable) | PARTLY_MEETS | text: §2 lines 83-87; table: Table 18; text: App. A.2 line 595 | Prior work is cited and mostly paraphrased accurately. The headline reading of the public-model "choice" and of "late landing" claims more than the evidence separates from known facts. | Spot checks covered 7 of about 20 recent preprints | yes: sets D2 at warn |

**Summary Assessment.** The paper swaps the trained EDM denoiser with the exact class-posterior mean on CIFAR-10. The swap runs in both directions: net→exact and exact→net. From these swaps the paper reads two quantities: when the training image is "chosen" and when the network "lands" on it. The experiments are careful. The paper positions itself honestly against Biroli et al. (2024), Bertrand et al. (2025), Liu et al. (2026) and Dodson et al. (2026), and the citations I checked are accurate. From a domain standpoint, the open question is what the two headline facts add to known results.

(i) "The public network fixes its image." For a non-memorising model this readout is essentially geometric. Against an exact field built from test images the network never saw, the public model's =L does not change at all (0.900 seen, 0.896 unseen). So the "image chosen" by the public network is no more a training image than a test image.

(ii) "It does not reach it." A generalising denoiser, handed a state at σ≈1 near a training image, does not return that image. This is close to the definition of non-memorisation. It also underlies reconstruction-based membership inference and the measured train/held-out denoising gaps, and that literature is largely uncited.

The contribution is therefore a careful re-measurement, in swap coordinates, of the known coarse-to-fine, commit-then-refine picture. It also supplies useful quantitative clocks (half chosen by s≈2.5, half landed from s≈0.5). It is not a new qualitative fact about trained diffusion models. The flow-matching framing is broader than the models studied.

### S1: Honest, narrow positioning against the closest prior work
Evidence Anchor: text: §2 line 78 "is thus close to what this concentration predicts, and we do not claim it as new"
The paper concedes that the early decision is predicted by the collapse time and by hybrid samplers. It states its additions narrowly, and it reports a registered control that came out inconclusive rather than spinning it. This is good practice in a crowded subfield.

### S2: Recent citations I could check are accurate
Evidence Anchor: text: App. A.2 line 569 "moves the share of copies from 92.2% to 0% and back"
I checked several claims against the arXiv full texts:
- Dodson et al. (2602.17846): the 92.2%↔0% swap on [0.14, 8.4] and the 78.8%→0.7% gap-training result are both there.
- Li et al. 2026b (2602.07928): 37.34%→30.17% at FID 16.68→35.04, the combined setting at 31.22% with FID 14.35, the late damping at t≥0.6, and the 1/(1−t) singularity all match its Table 4 and text after rounding.
- Bertrand et al. (2506.03719): τ≥0.3, plus the failures near t≈0.15 and t=1, are correct.
- Liu et al. (2512.02826): a switch after t=0.2 resembles training images; t=0 is the prior and the model works in latent space. All correct.
- Liu & Zuazua (2511.05940): v3 is dated 7 Oct 2026. The abstract supports almost-everywhere convergence to the data support.
- Kaiser & Kollmann (2603.13419): v3 is dated 8 Oct 2026.

### S3: Two-direction swap design with criterion robustness and a cross-paper time axis
Evidence Anchor: table: Table 16
Several features make the readouts interpretable rather than artefacts of a single threshold:
- both directions run at the same levels;
- the window swaps;
- four copy criteria (Table 14);
- the explicit mapping t=1/(1+σ) onto the switch times of Bertrand et al. and Liu et al., with the non-comparability stated.

### W1: For the public model, "the network fixes its image" is not shown to be a property of training images
**Severity**: Major
**Evidence Anchor**: table: Table 18, public row (seen 0.900, unseen 0.896 at s=1; 0.950 vs 0.956 at s=0.5)
**Confidence**: 4 (direct reading of the authors' own control; standard nearest-neighbour geometry in pixel space)

The abstract and conclusion state that the public model "fixes an image and does not reach it". With the exact field rebuilt from CIFAR-10 test images, the public model's =L does not move. Its endpoints are also near-tied (median d1/d2 0.977, so only 23 of 500 samples have d1/d2 < 0.9). The natural reading is the following. At σ≈1 the network's state already determines its pixel-space neighbourhood. Any sufficiently dense reference set's exact posterior then snaps to the reference point nearest that neighbourhood, seen or unseen. That is the standard coarse-to-fine picture: the late trajectory moves less than the inter-image spacing. It does not mean the network selected a training image.

Section 6 calls the control inconclusive "under our registered criterion". For the public model specifically, though, the data are exactly what the geometric reading predicts. The headline language should be reframed accordingly, for example "the state at σ≈1 fixes the sample's neighbourhood". Under that framing the "chosen but not landed" contrast with Biroli et al.'s collapse is much weaker. A collapsed exact trajectory reaches its atom by construction; a model whose state merely lies in some reference point's basin has made no commitment to that point.

Kadkhodaie et al. (2024) and Zhang et al. (2024, reproducibility across models) report the related phenomenon that generalising models map the same noise to nearly the same image regardless of training set. They should be engaged here.

### W2: "Late non-landing" of a generalising network largely restates non-memorisation and overlaps uncited reconstruction-based membership-inference work
**Severity**: Major
**Evidence Anchor**: text: §2 line 86 "not memorise, handed a state whose image is already chosen, lands only late"
**Confidence**: 4 (familiar with the MIA and train/test denoising-gap literature)

The exact field's state at σ=1 is approximately a noised training image. A generalising denoiser that is run from such a state and does not return the training image is the defining behaviour of a model whose denoiser does not overfit at σ≤1. Several bodies of work measure exactly this:
- reconstruction or step-wise-error membership-inference attacks, which noise a training image to an intermediate t, denoise it, and test whether it is recovered (e.g. SecMI, Duan et al., ICML 2023; PIA, Kong et al., ICLR 2024; Matsumoto et al., 2023);
- the train/held-out denoising gap studied by Kaiser & Kollmann (2026), which is cited only for its location in σ;
- SDEdit-style re-generation.

The paper should position the exact→net result against these. It should also state what is new beyond quantifying the σ at which recovery happens. The comparison with the memorising model is informative, but it mostly confirms which models memorise; that is already known from the no-swap off-atom rates. As written, the contribution list presents late non-landing as the first contribution. That overstates its novelty relative to this literature.

### W3: The "intervention, not correlation" framing of net→exact is weaker than stated
**Severity**: Minor
**Evidence Anchor**: text: §5.2 line 190 "by intervention, not only by correlation"
**Confidence**: 3 (follows from the exact field's behaviour once the posterior concentrates; I did not recompute it)

Once the class posterior is concentrated, which the paper shows happens near σ≈1-2 (Figure 8), net→exact at s returns essentially argmax_j q_j(x_s). That is the posterior's top atom at the network's own state, a correlational readout available without any swap. Biroli et al.'s collapse-time measurement and Kaiser & Kollmann's "predictions from intermediate states move closer to training data" are close relatives of this readout. The novelty claim, "network-first direction ... has not been run before", may be literally true. Its informational content beyond evaluating exact posterior weights along network trajectories should still be argued, or shown by comparing =L with the posterior argmax at x_s.

### W4: Flow-matching framing without a flow-matching-trained image model
**Severity**: Minor
**Evidence Anchor**: text: §6 line 270 "On EDM models we measure the quantities of Proposition C.1 in EDM"
**Confidence**: 4 (EDM/FM ODE equivalence is standard)

The introduction and theory are written for flow matching and stochastic interpolants. All image-scale evidence comes from EDM denoisers trained with the EDM loss, measured in EDM coordinates. Planned item (viii), "at least one model trained by the flow-matching loss", has not been run. The probability-flow ODEs are equivalent under t=1/(1+σ), Z=tx, so the framing is not wrong. The empirical claims, however, should be scoped to diffusion (EDM) models, as the title already does, and the abstract's "flow and diffusion models" should be qualified. The public model was also trained with non-leaking augmentation, so its exact minimiser is the posterior over augmented images. Using the un-augmented class-posterior mean as "the exact field" for that model deserves one sentence of justification.

### W5: Dodson et al. result described as "on 2000 CIFAR-10 images"
**Severity**: Minor
**Evidence Anchor**: text: App. A.2 line 595 "lowers it from 78.8% to 0.7% on 2000 CIFAR-10 images"
**Confidence**: 4 (checked against arXiv 2602.17846 full text)

In Dodson et al., the 2k-Baseline / 2k-Gap experiment uses a 2000-image CIFAR-10 car-class subset, not 2000 CIFAR-10 images in general. Please state the subset.

### W6: The "parameterisation null" is attributed to EDM's c_skip when ϱ→1 is generic to any smooth-density denoiser
**Severity**: Minor
**Evidence Anchor**: text: App. A.6 line 739 "so every EDM network tends to the identity, whose relative"
**Confidence**: 3 (Tweedie's formula; the interpretation is mine)

Any denoiser of a distribution with a smooth density tends to the identity as σ→0, since D(x)=x+σ²∇log p_σ(x). That makes ϱ→1 near an atom independent of the parameterisation. The null control is useful. Its framing should say that late ϱ→1 is what any non-atomic learned density implies (consistent with the paper's own Lemma B.3), rather than an EDM-specific artefact. This also clarifies why the landing condition late in sampling is close to restating whether the learned density has atoms.

### W7: Missing related work on memorisation detection and mitigation, reproducibility and hierarchical commitment
**Severity**: Minor
**Evidence Anchor**: absence: References and App. A.2 — expected reconstruction-based diffusion membership inference, cross-model reproducibility, and hierarchical early-commitment phase transitions; checked main-text §2, App. A.2 and the full reference list
**Confidence**: 4 (literature familiarity)

The detection and mitigation coverage is reasonable (Wen et al., Jain et al., Shah et al., Dodson et al.). Missing:
- reconstruction/step-error membership inference (SecMI, PIA, Matsumoto et al.);
- Zhang et al. (ICML 2024), on the reproducibility and consistency of diffusion models across training sets;
- Sclocchi et al. (PNAS 2025), on the phase transition in which high-level classes are decided early and low-level features late. This is the hierarchical version of "chosen early, refined late";
- Scarvelis et al. (2023), on closed-form diffusion models;
- Somepalli et al. (NeurIPS 2023), on understanding and mitigating copying;
- Ross et al., on a geometric framework for memorisation.

### W8: Heavy reliance on very recent preprints, some not verifiable
**Severity**: Minor
**Evidence Anchor**: text: References lines 427-428 "arXiv preprint arXiv:2609.39648, 2026"
**Confidence**: 2 (I could not resolve these IDs; absence of evidence is not evidence of error)

The bibliography contains several preprints from August to November 2026: López Amado et al. 2609.39648, Cheng et al. 2610.27710, Jaziri et al. 2611.01775, Briq et al. 2608.30081, Verma et al. 2610.11670. I did not verify these. The ones I did check were accurate (S2). The paper relies on López Amado et al. for a positioning claim. Please make sure each such entry resolves, and consider whether two-month-old preprints should carry positioning weight.

### Detailed Comments

**Literature review.** The coverage of the closed-form and hybrid-sampler literature is strong and integrated, not merely enumerated. Three gaps stand out: the membership-inference literature (W2), the cross-model reproducibility literature (W1) and the hierarchical-commitment literature (W7). These are exactly the literatures that make the two headline facts look expected.

**Theoretical framework.** The exact class-posterior mean is the correct reference for a class-conditional model trained with hard labels on a fixed subset. Theorem 4.1 is a relative-error vanishing-perturbation argument, and the paper itself declines to test it. I take it as a descriptive device. W6 suggests a domain reading of why ϱ→1 late is generic.

**Academic argument quality.** Terminology is precise and caveats are abundant. The main imprecision is the agentive language: "the network chooses/fixes its image" for a model whose =L is the same against unseen images.

**Contribution to the field.** The contribution quantifies, on one testbed, the σ levels at which a trajectory's neighbourhood is settled and at which a non-memorising network ceases to recover a training image from an exact-field state. It also contrasts these levels with a memorising model. This is useful calibration for hybrid-sampler and mitigation work, for example as a guide to where Dodson-style interventions should act. It is a re-measurement of the known early-commitment/late-refinement picture in new coordinates, not a new qualitative fact. The risk of overclaiming lies in the abstract's "fixes an image and does not reach it".

**Missing key references.**
- Duan et al. 2023, SecMI. Reconstruction-based MIA at intermediate t.
- Kong et al. 2024, PIA. Proximal-initialisation MIA.
- Matsumoto, Miura & Yanai 2023. MIA against diffusion models.
- Zhang et al. 2024. Reproducibility and consistency across models.
- Sclocchi, Favero & Wyart 2025. Hierarchical phase transition in diffusion.
- Scarvelis, Borde & Solomon 2023. Closed-form diffusion models.
- Somepalli et al. 2023b. Understanding and mitigating copying.
- Ross et al. A geometric framework for understanding memorization in generative models [UNVERIFIED venue/year].

~~~yaml suggested-references
- title: "Are Diffusion Models Vulnerable to Membership Inference Attacks?"
  authors: ["Duan, J.", "Kong, F.", "Wang, S.", "Shi, X.", "Xu, K."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "An Efficient Membership Inference Attack for the Diffusion Model by Proximal Initialization"
  authors: ["Kong, F.", "Duan, J.", "Ma, R.", "Shen, H.", "Zhu, X.", "Shi, X.", "Xu, K."]
  year: "2024"
  doi: null
  arxiv_id: null
- title: "Membership Inference Attacks against Diffusion Models"
  authors: ["Matsumoto, T.", "Miura, T.", "Yanai, N."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "The Emergence of Reproducibility and Consistency in Diffusion Models"
  authors: ["Zhang, H.", "Zhou, J.", "Lu, Y.", "Guo, M.", "Wang, P.", "Shen, L.", "Qu, Q."]
  year: "2024"
  doi: null
  arxiv_id: null
- title: "A Phase Transition in Diffusion Models Reveals the Hierarchical Nature of Data"
  authors: ["Sclocchi, A.", "Favero, A.", "Wyart, M."]
  year: "2025"
  doi: null
  arxiv_id: null
- title: "Closed-Form Diffusion Models"
  authors: ["Scarvelis, C.", "Borde, H. S. de O.", "Solomon, J."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "Understanding and Mitigating Copying in Diffusion Models"
  authors: ["Somepalli, G.", "Singla, V.", "Goldblum, M.", "Geiping, J.", "Goldstein, T."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "A Geometric Framework for Understanding Memorization in Generative Models"
  authors: ["Ross, B. L."]
  year: null
  doi: null
  arxiv_id: null
~~~

**Questions for Authors.**
1. On the public model, how often does net→exact =L at s agree with argmax_j q_j(x_s) evaluated at the network's state without any swap? If it agrees almost always, what does the swap add?
2. Given Table 18, what evidence distinguishes "the network chose a training image" from "the state fixed a pixel neighbourhood" for the public model?
3. How does exact→net at s=1 differ from a reconstruction MIA that noises a training image to σ=1 and denoises it with the public network? Would the two give the same recovery rate?
4. For the public model trained with non-leaking augmentation, does the exact field over un-augmented class images remain the right reference?

**Minor Issues.**
- The abstract says "Flow and diffusion models" but the title says "Trained Diffusion Models". Align them with the actual evidence.
- "Liu et al. [2026]" (navigation/refinement) and "Liu and Zuazua" are easily confused in the text. Consider first-author-plus-topic phrasing.
- Section 2 cites Kaiser & Kollmann only for the location of the train/held-out gap. Their finding that intermediate-state predictions approach training data is directly relevant to the =L readout and should be discussed.
