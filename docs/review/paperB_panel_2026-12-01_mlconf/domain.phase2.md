contract_role: domain

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "a theorem is correct but its link to the main message is loose"

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Reviewer Identity
Peer Reviewer 2 (Domain). Diffusion-theory researcher with a statistical-physics background: speciation and collapse times, the empirical-optimal score and generalisation, error analysis of denoisers and ODE solvers along the sampling trajectory. Possible blind spots: practical relevance and experimental scale.

### Seat Recommendation
Major revision. Read against general ICLR/ICML/NeurIPS standards (no single venue's call was confirmed), this is a borderline paper in its current form.

### Confidence Score
4 of 5. Core expertise for the theory and the collapse-time literature; less weight on the experimental protocol, which the methodology seat owns. Confidence states my scope only and changes no finding.

### Calibration Status
`NOT_CALIBRATED`

### Criterion-Bound Judgements
| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D2 domain_accuracy | sprint contract reviewer/reviewer_full/v2, D2 | PARTLY_MEETS | W1 to W8, S1 to S5 (anchors below) | Prior work is cited fairly and the theorems I checked are correct. However, the main theorem is elementary, has no content that a finite sampling schedule can check, and is only loosely tied to the empirical message. The "choice" finding is largely what collapse-time theory predicts. The relative-error measurements ignore the denoiser parameterisation, which forces the ratio toward one. | I did not rerun any experiment. The EDM-preconditioning point is an analytic argument that needs a cheap check by the authors. | Yes. It supports warn, not block: the core swap results survive, and the fixes are reframing plus one inexpensive control. |

### Summary Assessment
The paper asks why a trained diffusion sampler sometimes copies a training image when the exact empirical-optimal denoiser always does. It answers in two parts. The first is an intervention study on class-conditional EDM models of CIFAR-10: the trained denoiser is swapped for the exact posterior mean partway through sampling, in both directions. The second is a per-trajectory "landing condition" (Theorem 4.1) plus a contraction bound for the Heun solver (Proposition B.2). The empirical part is careful, and its claims are scoped honestly. The bidirectional swap is a clean way to separate which image is reached from whether it is reached.

From a domain standpoint I have three concerns. (i) The headline "chosen early" result is largely what the Biroli–Mézard collapse picture predicts for states below the collapse noise level. The paper says this in Related Work and Appendix D, but the title and abstract do not. (ii) Theorem 4.1 is billed as the main result, but it is a vanishing-perturbation (Grönwall) lemma in logarithmic time. Its hypothesis holds for most samples that fail to land, its no-landing half is asymptotic, and the paper says correctly that the measurements do not test it. The theorem is therefore not needed for the empirical message as written. (iii) The relative-error measurements do not account for EDM's VP preconditioning, under which the denoiser output tends to its input as σ goes to 0. That alone drives the relative error to one for any state that is not already on a training image, so part of the "mechanism" reading is structural.

A 9-page conference version needs to decide which paper it is. Collapse-time theory explains the choice. The novel content is the late failure to land of a generalising network that starts from the exact field's state. My recommendation is to make that the centre, with a quantitative finite-horizon form of the landing bound that the experiments can actually test.

### S1: Honest statement that the theory is untested
Throughout (abstract, Section 5.4, Section 6, conclusion), the paper says that its measurements are compatible with Theorem 4.1 but do not test it, and that the relative error is not a better copy detector than the distance from the denoiser output to the nearest training image (Table 4). This is the right epistemic stance, and the paper is unusually candid about bookkeeping effects near σ = 0.
**Evidence Anchor**: text: Abstract, "Our measurements do not test this condition"

### S2: The network-first swap separates choice from landing by intervention
Net→exact shows which exact basin the network's state lies in. Exact→net shows whether the network's late field lands from a state the exact field hands it. The paper states correctly that net→exact lands by construction, and it reads only the =L column. As far as I know, the network-first direction has not been reported in prior hybrid-sampler work (Bertrand et al. 2025 and Liu et al. 2026 run exact-first).
**Evidence Anchor**: table: Table 1, net→exact =L and exact→net off columns for the three models

### S3: Fair representation of the two-times literature
Related Work maps the speciation and collapse times of Biroli et al. (2024) correctly onto a class-conditional setting: with the class fixed, the individual-image decision is the collapse. It also concedes that hybrid samplers and the collapse picture already contain an early and a late decision.
**Evidence Anchor**: text: Section 2, "already describe an early decision and a late one. What we add is narrower."

### S4: The Heun contraction analysis is correct and useful
I checked Proposition B.2(a)–(c). The affine form of the step holds, with r + κ + κ̄ = 1. For r below 1/2 the identity |κ| + κ̄r = κ̄(1 − r) gives exactly the stated ϱcrit(r). The observation that EDM's last five steps have r below 1/2, so the step extrapolates and a relative error below one no longer certifies contraction, is a real solver-level point. The 36- and 64-step check rightly shows that this is a looseness of the bound and not of the sampler. I also checked Theorem 4.1(a)–(d) (the radial projection, the u = ε^(−ν) n integrating factor, the lower bound in (c) and the linear counterexample in (d)). I found no gap.
**Evidence Anchor**: equation: Eq. (7), one-step contraction factor c_k and threshold ϱcrit(r) of Proposition B.2(c)

### S5: An operational collapse measurement on the real training sets
Appendix D evaluates how concentrated the exact posterior is at noised test and training images and sets this against the network's choice level. This is the right comparison for placing the findings within collapse-time theory.
**Evidence Anchor**: text: Appendix D, "This concentration is an operational counterpart of the collapse of Biroli et al. (2024)"

### W1: Theorem 4.1 is presented as the main result, but it is an elementary stability lemma that the paper's message does not need
The introduction calls Theorem 4.1 the main result. Part (b) is the classical vanishing-perturbation argument. The nominal field (a − z)/ε contracts at rate 1/ε, and a perturbation bounded by ϱ̄ n/ε with ϱ̄ below 1 preserves the contraction (Grönwall in the time variable log(1/ε)). Part (a) is the radial projection of the ODE, part (c) is the matching lower bound, and part (d) is the one-dimensional linear example. All four are correct, but none would be seen as a new technical contribution at a top ML venue. The paper does not position them against standard perturbation and contraction results (see W5). The empirical message (choice by σ ≈ 1, no landing from the exact field's state for a generalising network) is established entirely by the swaps and stands without the theorem. As written, the paper reads as two papers joined by vocabulary.
**Why it matters**: The headline contribution and the main result point to different things. Reviewers will judge the theorem's novelty against textbook stability theory and find it thin.
**Suggestion**: Demote Theorem 4.1 to a proposition that explains the radial ratio and contraction quantities. Cite the classical perturbation lemma. State the empirical intervention as the primary contribution. Alternatively, strengthen the theory (see W2) so that it makes a prediction the swaps test.
**Severity**: Major
**Evidence Anchor**: text: Section 1, "Our main result is a landing condition for one trajectory at a time (Theorem 4.1)."
**Confidence**: 5 — core expertise: ODE stability and diffusion trajectory analysis

### W2: As stated, the landing condition makes no prediction that a finite schedule can check, so it cannot be connected to the data
Part (b) is asymptotic: it needs γ + ζ to tend to 0 and a fixed ϱ̄ below 1 up to t = 1. Part (c) needs an integrability condition at t = 1. On the 18-step schedule, the hypothesis of (b) holds for 34 of the 41 samples that do not land, and for 195 of the 200 public-model samples. So the theorem's sufficient condition, read on the data, does not separate landing from non-landing. What does separate them is the late contraction C, the integral of (1 − ϱ) d log(1/σ). This is a quantity from the proof (the integrating factor), not from the theorem's statement. Proposition B.1(ii) already contains a finite-horizon bound with constant ϱ̄. A version with time-varying ϱ would give a distance bound of the form n(σ) at most n(σ1) exp(−∫(1 − ϱ) d log(1/σ)) plus forcing terms, and that bound could be compared quantitatively with measured distances and with the hand-over distances of the exact→net swaps. The paper does not do this, which is why it can only say "compatible with".
**Why it matters**: The honest disclaimer (S1) is accurate, but it signals that the theory and the experiments do not meet. My review focus (3) asks whether the paper is honest that its measurements do not test the theorem. It is. The deeper problem is that the theorem in its present form cannot be tested by these measurements.
**Suggestion**: State a finite-horizon, time-varying-ϱ version (in EDM coordinates, i.e. promote Proposition B.1). Record the hand-over distance in the exact→net runs, which is currently not recorded. Then test, or pre-register and test, the predicted endpoint distance for each sample. This is planned item (ii). Making it the paper's test would connect the two halves.
**Severity**: Major
**Evidence Anchor**: text: Section 5.4, "the hypothesis of Theorem 4.1(b) fail, since 34 of the 41"
**Confidence**: 4 — core expertise; the claim about the proposed bound follows from the paper's own integrating-factor proof

### W3: The relative error measurements ignore EDM preconditioning, which forces the ratio toward one near σ = 0
The models use EDM's VP preconditioning, under which (Karras et al. 2022, Table 1) the skip coefficient is 1 and the output coefficient is −σ. The denoiser is therefore D = x − σF for the raw network output F, and D − x tends to 0 as σ tends to 0 for any bounded F. At the last levels the exact field returns the nearest training image a, so e = |D − m⋆| is close to |x − a| = n, and ϱ = e/n tends to one for every state not already within about σ|F| of a training image. The radial ratio likewise equals 1 − σ⟨ê, F⟩/n. Two observations in the paper follow from the parameterisation rather than from anything the network learned about the data: the rise of ϱ to about 0.99 at the last step, including for on-atom samples of the 2000-image model, and the description of new samples as those that "approach ϱ = 1" from σ ≈ 0.14. The same fact means the asymptotic no-landing hypothesis of Theorem 4.1(c) is met by construction for bounded F, which is consistent with the paper's bi-Lipschitz remark. The paper calls some of this "bookkeeping" but never names the cause.
**Why it matters**: Section 5.4's account of how landing happens rests on ϱ approaching one. Readers need to know which part is structural and which part is learned. The informative window is probably σ ≳ 0.1, which the paper's predictive-anchor analysis partly addresses.
**Suggestion**: State the parameterisation and its consequence explicitly. Add a cheap control: the ϱ and radial-ratio curves of a null denoiser D = x (F = 0), or of F with matched norm and random direction, along the same trajectories. Then report only the excess over this control as the learned contraction.
**Severity**: Major
**Evidence Anchor**: absence: Sections 5.2–5.4, Algorithm 2 and Appendix D — expected a statement that EDM VP preconditioning (skip coefficient 1, output coefficient −σ) makes the relative error tend to one as σ tends to 0 for off-atom states; checked main text, Algorithm 2, Table 3 and Figure 7 captions, Appendix D, and a search for skip, precondition and parameterisation
**Confidence**: 4 — core expertise in EDM parameterisation; the size of the effect at σ ≈ 0.14 needs the authors' check

### W4: The "chosen early" finding is largely predicted by collapse-time theory, and the title and abstract do not say so
For a class of N images in d = 3072 dimensions, collapse theory (Biroli & Mézard 2023; Biroli et al. 2024) says the following. Below a collapse noise level, which rises as N falls, the exact posterior at almost any state concentrates on one image, and that image is essentially the nearest one to the state. Net→exact at swap level s therefore reads, to good approximation, whether the nearest training image of the network's state at σ = s is still the nearest training image of the network's output. Appendix D and Figure 8 show this directly. On the public model the choice level (=L at 50% at s ≈ 2.5, 90% at s ≈ 0.95) falls at the concentration of the exact posterior at noised test images. The memorising 500-image model chooses earlier, as the N-dependence of the collapse time predicts. The second ingredient is also established: networks in the generalisation regime do not reproduce the empirical score below the collapse time (Biroli et al. 2024; Kadkhodaie et al. 2024; Bonnaire et al. 2025). Together these make "fixes an image and does not reach it" the expected outcome for a generalising network. What the paper adds is a measurement of how far the late field fails to contract from the exact field's state (Table 2), together with the window-swap refutation. That is real but narrower than the title suggests. The sentence that in the exact-score picture a collapsed trajectory always reaches its image contrasts the network with the exact score. It is not a contrast with the collapse-theory account of trained networks.
**Why it matters**: My review focus (2) asks whether collapse theory already predicts "image chosen at medium noise". It largely does, and a domain reviewer will say so. The novelty claim must rest on the exact→net and window results.
**Suggestion**: Say in the abstract and introduction that the choice level reproduces the collapse level. Compute the Biroli–Mézard collapse-time estimate for each class-subset size and set it against s at =L = 0.5 and 0.9 for the 500-, 1000- and 50000-image models. Frame the contribution as quantifying the generalising network's late non-contraction from a state that has already collapsed.
**Severity**: Major
**Evidence Anchor**: figure: Figure 8, network choice (=L, vermillion) against the exact-posterior concentration curves (blue) on the three models
**Confidence**: 4 — core expertise in collapse-time theory; the quantitative collapse-time comparison is a suggestion, not a computed result

### W5: Missing positioning against classical stability theory and ODE-sampler error bounds
Theorem 4.1(b) and Proposition B.1 are instances of perturbation results for exponentially stable or contracting systems (vanishing perturbations; contraction analysis). Proposition A.2 (a small regression loss does not control the deterministic endpoint) is the flow analogue of the known need for derivative control in convergence analyses of the probability-flow ODE. The paper cites Benton et al. (2024), but not the diffusion-ODE line that makes the same point for score-based samplers. Sclocchi et al. (2025), on a phase transition at intermediate noise that fixes high-level features, is also directly relevant to the claim that decisions are taken at medium noise.
**Why it matters**: Without these references, readers will overrate the theoretical novelty.
**Suggestion**: Add the references listed under Missing Key References, each with one sentence saying what is classical and what is specific here (the 1/ε time singularity and the posterior-weight term ζ).
**Severity**: Minor
**Evidence Anchor**: absence: Section 2 and Section 4 — expected citations of classical perturbation and contraction stability results and of probability-flow ODE error analyses requiring Jacobian control; checked the reference list, Section 2, Section 4, Appendix A.2 and Appendix B
**Confidence**: 4 — core expertise; these are not field-norm claims, only positioning

### W6: On the public model, the meaning of "chosen image" is weak, and the strongest number rests on 23 samples
The public model's own outputs are nearly equidistant from their two nearest training images (median d1/d2 = 0.977). The nearest training image of a new sample in 3072 dimensions is therefore barely defined, and "the image the network chose" is the one that is marginally nearest. The abstract's "at least 97% of samples whose output is not nearly equidistant" rests, for the public model, on the 23 of 500 samples with d1/d2 below 0.9. Under the geometric-mean switch convention, =L at σ = 1 falls to about 0.83. For a generalising model, the domain-correct reading is that the network's late trajectory preserves the nearest-image ordering of its state at σ ≈ 1. That is a geometric statement, not evidence that the network headed for a particular training image.
**Why it matters**: This changes what the headline claims for the one model that matters most (the generalising one).
**Suggestion**: Report the per-model subset sizes in the abstract or drop the 97% figure for the public model. Rephrase "fixes the image" for near-tied outputs as preservation of the nearest-image ordering. Consider a top-2 or perceptual-feature version of =L (the paper notes that the stored outputs do not allow this).
**Severity**: Major
**Evidence Anchor**: table: Table 12, column =L for d1/d2 below 0.9, public model kept on 23 of 500 samples
**Confidence**: 4 — domain reading of high-dimensional nearest-neighbour geometry; the methodology seat owns the statistics

### W7: "Collapse" is used with two meanings
Section 5.1 uses "collapse" for training-time variance collapse of a learned conditional field at a finite cutoff. Section 2 and Appendix D use it for the sampling-time collapse of Biroli et al. These are different phenomena, on different axes (training iterations and noise level).
**Severity**: Minor
**Evidence Anchor**: text: Section 5.1, "Trained networks collapse at hard conditioning, late in training."
**Confidence**: 5 — terminology of the collapse literature

### W8: One proof step has been checked only by model-based audits, and the theorem's coordinates differ from the measured ones
The disclosure says the last-step hypothesis of Proposition B.2(b) and (e) has been checked only by model-based audits. I checked that step (the bound on n_K below g/4 implies on-atom) and found it correct, but authors should not submit a proof component that no author has verified. Separately, all EDM measurements use Proposition B.1 in EDM coordinates and not Theorem 4.1's quantities. This is another reason to make the EDM-coordinate result the stated theorem (W2).
**Severity**: Minor
**Evidence Anchor**: text: Section 4.2 measurement protocol, "These are not the quantities of Theorem 4.1 in the coordinates"
**Confidence**: 4 — I verified the step myself; the coordinate point is acknowledged by the paper

### Detailed Comments

#### Literature Review
- Coverage: Strong on recent memorisation work (2025–2026) and on closed-form and hybrid samplers. Weaker on classical dynamical-systems foundations and on ODE-sampler error analysis (W5).
- Integration quality: Synthesis is critical and precise, including careful caveats on cross-paper time axes (Table 15).
- Research gap: Persuasive for the network-first and exact→net-from-collapsed-state measurements. Overstated for "choice" as such (W4).

#### Theoretical Framework
- Appropriateness: The empirical-optimal-score reference is the right framework.
- Application depth: The exact field is used as an intervention, not only named. This is a good use of it.
- Alternative framings: Collapse-time theory with an explicit N-dependent collapse level, and the trained-score deviation picture of Bonnaire et al. and Kadkhodaie et al., give a ready explanation of the choice result that the paper should adopt as the null account.

#### Academic Argument Quality
- Factual accuracy: I found no factual error in the representation of prior work. The theorems I checked are correct.
- Argument logic: The leap is from an asymptotic sufficient condition to a "description of how landing happens" on a finite schedule where the condition does not separate outcomes (W2). The EDM parameterisation confound is W3.
- Terminology: "collapse" (W7). "Landing" is defined relative to the d1/d2 criterion and not as exact landing; the paper states this correctly.

#### Contribution to the Field
- Incremental contribution: An intervention-based measurement of where a generalising network's late field fails to contract from an already-collapsed state. The window-swap evidence that landing depends on the handed state and not on the late field alone. A correct Heun-step contraction analysis showing that EDM's last steps extrapolate.
- Positioning: Honest in the body, stronger in the title and abstract than the body supports.
- Overclaiming: Calling Theorem 4.1 the "main result" (W1). "Chosen early" as a finding instead of a reproduction of the collapse level (W4).

#### Missing Key References
- Khalil, Nonlinear Systems (3rd ed., 2002), chapter on stability of perturbed systems (vanishing perturbations), for Theorem 4.1(b) and Proposition B.1.
- Lohmiller & Slotine (1998), "On contraction analysis for non-linear systems", Automatica, for the contraction reading of the radial ratio.
- Chen, Chewi, Lee, Li, Lu & Salim (2023), "The probability flow ODE is provably fast", NeurIPS, and Li, Wei, Chen & Chi (2024), "Towards non-asymptotic convergence for diffusion-based generative models", ICLR. Both show that deterministic-sampler guarantees need more than an L2 score error, which places Proposition A.2.
- Sclocchi, Favero & Wyart (2025), "A phase transition in diffusion models reveals the hierarchical nature of data", PNAS, on decisions at intermediate noise.
- [UNVERIFIED] Search lead: statistical-physics work from the Ambrogioni and Lucibello groups on geometric memorisation and on spectral phases of generative diffusion (2024). Check whether it bears on the late non-contraction.

~~~yaml suggested-references
- title: "Nonlinear Systems"
  authors: ["Khalil, H. K."]
  year: "2002"
  doi: null
  arxiv_id: null
- title: "On contraction analysis for non-linear systems"
  authors: ["Lohmiller, W.", "Slotine, J.-J. E."]
  year: "1998"
  doi: null
  arxiv_id: null
- title: "The probability flow ODE is provably fast"
  authors: ["Chen, S.", "Chewi, S.", "Lee, H.", "Li, Y.", "Lu, J.", "Salim, A."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "Towards non-asymptotic convergence for diffusion-based generative models"
  authors: ["Li, G.", "Wei, Y.", "Chen, Y.", "Chi, Y."]
  year: "2024"
  doi: null
  arxiv_id: null
- title: "A phase transition in diffusion models reveals the hierarchical nature of data"
  authors: ["Sclocchi, A.", "Favero, A.", "Wyart, M."]
  year: "2025"
  doi: null
  arxiv_id: null
- title: "Dynamical regimes of diffusion models"
  authors: ["Biroli, G.", "Bonnaire, T.", "de Bortoli, V.", "Mézard, M."]
  year: "2024"
  doi: "10.1038/s41467-024-54281-3"
  arxiv_id: "2402.18491"
- title: "Generative diffusion in very large dimensions"
  authors: ["Biroli, G.", "Mézard, M."]
  year: "2023"
  doi: null
  arxiv_id: "2306.03518"
- title: "Why diffusion models don't memorize: The role of implicit dynamical regularization in training"
  authors: ["Bonnaire, T.", "Urfin, R.", "Biroli, G.", "Mézard, M."]
  year: "2025"
  doi: null
  arxiv_id: "2505.17638"
- title: "Generalization in diffusion models arises from geometry-adaptive harmonic representations"
  authors: ["Kadkhodaie, Z.", "Guth, F.", "Simoncelli, E. P.", "Mallat, S."]
  year: "2024"
  doi: null
  arxiv_id: null
- title: "Elucidating the design space of diffusion-based generative models"
  authors: ["Karras, T.", "Aittala, M.", "Aila, T.", "Laine, S."]
  year: "2022"
  doi: null
  arxiv_id: null
~~~

### Questions for Authors
1. What is the Biroli–Mézard collapse-level estimate for 50, 100 and 5000 images per class, and how does it compare with the s at which =L reaches 0.5 and 0.9?
2. For a null denoiser D = x, what are ϱ and the radial ratio along the same trajectories at σ = 0.585, 0.14 and 0.023 (W3)?
3. Can the exact→net runs record the hand-over distance, so that a finite-horizon contraction bound can be checked for each sample?
4. Is the theorem needed for the conference version, or would a proposition in EDM coordinates serve the message better?
5. Given the companion submission restates Section 3, how will the overlap be handled under dual-submission rules?

### Minor Issues
- Theorem 4.1's ζ_t tending to 0 is, in effect, the exact-field "choice" event. Saying this explicitly would tie the theorem's two hypotheses to the paper's two decisions (ζ for choice, ϱ̄ for landing).
- The statement that "a field that rotates Z − a while contracting it can land with e_t = n_t" is correct and worth keeping in the main text, as it bounds how far the theorem can be read as a converse.
