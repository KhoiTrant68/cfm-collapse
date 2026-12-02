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
trigger: "asymptotic-to-finite-step extrapolation or quantities that were not recorded"

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Reviewer Identity

I am an applied mathematician working on nonlinear dynamical systems and the numerical analysis of ODE integrators. My interests are the stability of perturbed and non-autonomous flows (Lyapunov and comparison arguments, Grönwall estimates, singular time dependence such as 1/(1-t)) and the contraction and overshoot of explicit Runge-Kutta and Heun schemes on coarse step schedules. I have a side interest in statistical-physics treatments of score-based sampling. I review from outside the ML-memorisation community. I do not know that community's conventions well, and I do not assess privacy or auditing implications or statistical reporting.

### Overall Recommendation

Major Revision. This is my own seat-level view. It is not an editorial decision.

### Confidence Score

4. I am confident about the mathematics and the integrator analysis, and less confident about how the memorisation literature will value the swap experiments. Confidence describes uncertainty and scope only.

### Calibration Status

`NOT_CALIBRATED`

### Criterion-Bound Judgements

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D4 cross_disciplinary_relevance | sprint contract D4 plus my configuration card, focus items 1-3 | PARTLY_MEETS | text: §1 l.42 "The theorem explains the measurement; the measurement"; text: App. E l.1219 "This is close to the boundary case of Theorem 4.1(d)" | The theory is correct and honestly attributed, and the swap design is a clean dynamical intervention. But the asymptotic theorem cannot tell apart the EDM models that were measured. The coordinate gap could be avoided, and the reading of the public model as a boundary case does not follow from the reported contraction. | I did not re-run any experiment. The estimates of effective contraction rely on the hand-over distance that the paper assumes but did not record. | yes: this is the basis of the D4 warn |

### Summary Assessment

The paper asks a question that is easy to state in dynamical-systems terms. The exact field of a finite training set makes each training image a global attractor of its own Voronoi-like basin. A learned field perturbs this flow. Is a non-copy caused by the trajectory entering the wrong basin, or by too little contraction inside the right one? The bidirectional denoiser swap is an elegant intervention for this question. Net→exact reads which basin of the exact flow the network's state lies in. Exact→net tests whether the learned late flow contracts from a given state. The swap results are clear and replicated.

The theory, in contrast, mostly sits beside the experiments rather than under them. I checked Theorem 4.1(a)-(d), Theorem A.1(a), Proposition B.2, Lemma B.3 and Proposition C.2(a), (c), (d), and found them correct. They are, however, short consequences of a single exact identity in logarithmic time, and their asymptotic content (t→1, σ→0) does not discriminate between the trained EDM networks. EDM preconditioning makes every such network approach the identity as σ→0. The σ-time velocity then has a bounded Lipschitz constant, so by the paper's own Lemma B.3 no EDM network lands in the theorem's sense. The finite-horizon statements, Proposition C.1(ii) and Proposition C.2(e), are the ones that could bear on the data, and they sit in the appendix. I recommend a rewrite that:

- states the theorem in a distance that matches the EDM coordinates (a one-line change);
- moves the finite-horizon trapping and certificate statements forward;
- reformulates the reading of the public model as a boundary case, in terms of effective contraction rate over the finite window.

### S1: The bidirectional swap is a genuine dynamical intervention
Running the exact field first or second at a swept level separates two things: membership of the state in a basin of the exact flow, and contraction of the learned late flow. Correlational studies of trajectories cannot separate them. The window swaps add a third, informative variant.
**Evidence Anchor**: text: §5.2 l.190 "by intervention, not only by correlation"

### S2: The theory is correct and its debts are stated
I verified the radial identity, the comparison argument for (b) (the substitution u = ε^{-ν} n), the Grönwall lower bound for (c), the linear example for (d), and the variation-of-constants identity in Theorem A.1(a). I also checked the affine form of the Heun step, κ = (1-r)(2r-1)/(2r), the critical ratio ϱ_crit(r), and the discriminant (1-r)^2(r^2-6r+1) behind the 3-2√2 overshoot threshold. Proposition B.2 is a clean counterexample: the loss is dδ(1 + 3A/2 + 7A²/6) and tends to 0 while the endpoint law is N(a, I). The paper says openly that (b) is a classical vanishing-perturbation argument.
**Evidence Anchor**: text: §4 l.160 "Part (b) is a classical"

### S3: The Heun certificate is presented honestly
The authors say that a bound evaluated with the measured ϱ cannot be violated, so that test checks code and not the model. They then use the step-count experiment (18, 36 and 64 steps) to show that failure of the certificate at 18 steps reflects a loose bound, not a change of outcome. This is the right use of an a posteriori bound.
**Evidence Anchor**: text: App. A.6 l.758 "this checks the implementation, not the model"

### S4: The limits of the asymptotic statements are acknowledged
Section 6 states that part (c) cannot be checked on a finite schedule, and that the EDM measurements are not in the theorem's coordinates. For a reader from my field this candour makes the paper credible.
**Evidence Anchor**: text: §6 l.268 "Theorem 4.1(c) is an asymptotic condition that"

### W1: The asymptotic theorem cannot discriminate between the EDM models measured, so "explains the measurement" is overstated
**Problem**: Theorem 4.1(b)-(d) concern the limit t→1 (σ→0). For EDM-preconditioned denoisers, D = c_skip x + c_out F with c_skip→1 and c_out ~ σ, so D - x = O(σ) for bounded F_θ.

- The radial ratio therefore tends to 1, and ϱ tends to 1, for every model. Table 6 and Table 19 show this: on-atom samples of the memorising model reach ϱ = 0.988 at σ = 0.002.
- The σ-time velocity (x - D)/σ tends to -F_θ, whose spatial Lipschitz constant stays bounded as σ→0.
- By the paper's own Lemma B.3, applied in σ-time, the map from x(σ_0) to x(0) is then bi-Lipschitz, so no EDM network lands on an atom.
- Wherever n stays bounded below, the hypothesis of (c) holds automatically, because λ ~ σ|F|/n is integrable against dσ/σ.

Memorising and non-memorising EDM models therefore sit in the same asymptotic regime. The "copies" of the 500-image model approach their training image to a finite distance (median d1 0.45-1.67 in Table 2); they do not land. The difference between the models lies in finite-window contraction, which is what Proposition C.1(ii), Proposition C.2(e) and the measured late contraction C describe.
**Evidence Anchor**: text: §1 l.42 "The theorem explains the measurement; the measurement"
**Why it matters**: The paper's framing, both in the abstract ("states what this requires of the late field") and in §1 and §4, presents the asymptotic dichotomy as the mechanism behind the swap results. For the architecture actually used, that dichotomy is decided by the preconditioning, not by memorisation. An outside reader will conclude that the theory and the experiments sit side by side.
**Suggestion**: State explicitly, preferably in §4, that EDM-preconditioned networks with bounded F_θ fall under Lemma B.3 and do not land exactly. Make the finite-horizon trapping bound (Proposition C.1(ii)) and the on-atom certificate (Proposition C.2(e)) the operative main-text statements, and present Theorem 4.1(b)-(d) as their idealised limit. Planned item (ii), the capture curve, would be a falsifiable finite-schedule test: predict on-atom status from ϱ measured only above some σ*, register the prediction, then check it. Running it would turn the theory into an explanation.
**Severity**: Major
**Confidence**: 4 — core expertise: asymptotics of non-autonomous ODEs; I assume F_θ is bounded and Lipschitz on the region the sampler visits

### W2: The coordinate gap is avoidable with a one-line change of distance
**Problem**: The paper lists as a limitation, and as planned item (iv), that the EDM measurements use n = |x - a| while Theorem 4.1 uses n_t = |Z_t - a| with Z = tx. The tracked distance m_t = |Z_t - t a| = t|x - a| satisfies exactly the same radial identity: ε ṁ = ⟨ê, x̂_1 - a⟩ - m, with ê = (x - a)/|x - a|, which is the EDM unit vector. The prediction x̂_1 = D is the same in both coordinates, so e_t is the same, and q_i is coordinate-free. With m_t in place of n_t, the theorem's relative error equals ϱ_EDM/t. This tends to ϱ_EDM as t→1, so hypotheses (b) and (c) are identical in the two coordinate systems. Proposition C.1 is then the same statement written in σ, not merely an analogue of it.
**Evidence Anchor**: text: App. A.5 l.1268 "we did not record those"
**Why it matters**: An adjacent-field reader is told that the theorem's own quantities were never measured. The truth is better than the paper states. The quantities measured are the theorem's quantities up to the factor t, provided the theorem tracks the moving target t·a, which is also the natural choice for a flow along which the atom's image is t·a.
**Suggestion**: Restate Theorem 4.1 with n_t = |Z_t - t a|, or add a remark proving the equivalence. Then remove limitation item (iv) and the coordinate caveat in Section 6 and Appendix A.5.
**Severity**: Minor
**Confidence**: 5 — direct computation; I derived the identity in both coordinates

### W3: The finite contraction factor does not support reading the public model as the ϱ≈1 boundary case
**Problem**: Appendix E estimates that the late network steps of exact→net shorten the distance by a factor of about 2-3, or 1.4-2.2, and calls this close to the boundary case of Theorem 4.1(d). Over the network's part of the late swaps, from σ≈0.06 or 0.023 down to 0.002, the log-time span is about 2.4-3.4 units of log(1/σ).

- A factor of 2-3 over that span corresponds to an effective constant relative error ϱ_eff of roughly 0.7-0.8 in the model n ∝ σ^{1-ϱ}. The 1.4-2.2 range gives about 0.8-0.9.
- A constant ϱ in this range is strictly below 1. Under Theorem 4.1(b) such a trajectory does land as σ→0, only slowly (compare the paper's own Figure 5(b), where ϱ = 0.6 "still copies").
- The off-atom outcome is therefore equally consistent with a slow but genuine contraction cut off by the finite schedule. The ϱ values near 1 that the paper cites for the public model at σ ≤ 0.023 (0.997, 1.000) are those imposed by the parameterisation null of Table 19 (0.998, 1.000).
- The hand-over distance behind the factor was assumed, not recorded.

**Evidence Anchor**: text: App. E l.1219 "This is close to the boundary case of Theorem 4.1(d)"
**Why it matters**: "Fixes an image and does not reach it" is the paper's central dynamical reading. A dynamics reader will see two possible mechanisms: a short horizon with a moderate rate, or a vanishing rate. The data do not separate them, and the main text's wording ("the network's late field stops contracting", l.248) chooses one.
**Suggestion**: Record the hand-over distance n(σ_lo) in the swap runs, report the effective exponent ∫(1 - R) d log(1/σ) / log(σ_lo/0.002) for each swap level, and compare it with the exact field (exponent 1) and the parameterisation null. Replace "boundary case" and "stops contracting" with a statement about rate times horizon. A longer or denser schedule near the end, or continuing the ODE below σ = 0.002 with the network, would test directly whether n keeps shrinking.
**Severity**: Major
**Confidence**: 3 — the arithmetic is mine; it relies on the paper's assumed hand-over distance σ√d

### W4: The "choice" readout lacks a kinematic null, and the network's image is ill-defined for near-tied endpoints
**Problem**: =L asks whether the network's state at s lies in the exact-flow basin of the training image nearest the network's own endpoint. On the public model that endpoint is almost equidistant from two images (median d1/d2 0.977). "The network's image" is therefore one of two near-equal neighbours, and =L is high whenever the network's late displacement does not move the state across a basin boundary that the exact flow sharpens. Weak late contraction, which the paper itself reports, also makes =L high, without any "choice" in the sense of a decision made by the network's dynamics. The paper's rival reading in Section 6 concerns the geometry of the training set (the unseen-reference control). That is not the same alternative.
**Evidence Anchor**: text: §5.2 l.212 "the learned endpoint is almost equidistant from its two nearest training images"
**Why it matters**: "Chosen early" is the title claim. Basin membership of the exact flow, evaluated on the network's state, is well defined. Calling it the network's choice needs a baseline showing that a field with no selective dynamics would give a lower =L.
**Suggestion**: (i) Report argmax_j q_j(x(s), s) along the network's own trajectory. This is ζ of Theorem 4.1, a no-intervention readout of the basin, and it ties "choice" directly to the theorem's hypothesis ζ_t→0. (ii) Run net→exact with a null field (c_skip x, or EDM's preconditioning with F = 0) below s, compare =L curves, and report =L on the d1/d2 < 0.9 subset with the null alongside. (iii) In the main text, define choice as basin membership of the exact flow and landing as contraction within the basin. Theorem 4.1(b) already has exactly this two-condition form (ζ_t→0 and ϱ̄ < 1), and saying so would be the cleanest bridge the paper has.
**Severity**: Major
**Confidence**: 3 — dynamical argument; I have not seen per-sample displacement data

### W5: No Heun step of the 18-step schedule meets the overshoot condition
**Problem**: For a linear field, Proposition C.2(d) gives overshoot past the atom only when r < 3 - 2√2 ≈ 0.172. The smallest Heun step ratio of the 18-step EDM schedule is 0.266 (Table 10), and the final Euler step returns D, which does not overshoot under a linear field. For r < 1/2, κ < 0 is extrapolation in the weights of the affine combination, not extrapolation past the atom.
**Evidence Anchor**: text: §4 l.164 "whose last steps can extrapolate past the atom (Proposition C.2)"
**Why it matters**: Numerical-analysis readers will read "past the atom" as overshoot.
**Suggestion**: Write "the last five steps put negative weight on the first denoiser output", and note that the linear-field overshoot threshold is not reached on this schedule. Only the nonlinear worst case c⋆ in C.2(d) can exceed it.
**Severity**: Minor
**Confidence**: 5 — recomputed the schedule ratios (ρ = 7, σ ∈ [0.002, 80])

### W6: The window-swap "refutation" is what any weakly contracting non-autonomous flow predicts
**Problem**: Suppose the same late field produced the same median d1 regardless of σ_hi. That would require the late flow to forget its initial condition, that is, strong contraction, which the paper's premise denies. The exact field contracts n in proportion to σ. A window (σ_lo, σ_hi] therefore hands over n(σ_lo) ≈ (σ_lo/σ_hi)·n(σ_hi), and the network's n(σ_hi) includes its offset from the image. A shorter window then predictably hands over a farther state. A toy estimate n(σ_lo) ≈ σ_lo·√(d + o²/σ_hi²), with offset o ≈ 20, gets the direction right (ratio of about 0.82 against 0.60 observed).
**Evidence Anchor**: text: §5.2 l.230 "landing thus depends on the state it is handed and not on the late field alone"
**Why it matters**: The result is presented as a refutation of an expectation. To a dynamics reader it is a consistency check of weak contraction, and it could have been a registered quantitative prediction.
**Suggestion**: Present the window result as confirming weak late contraction. Next time, register a quantitative prediction from a linear-contraction model with the measured hand-over distance.
**Severity**: Minor
**Confidence**: 4 — standard ODE reasoning; the toy model is mine

### W7: The theory can be stated as one exact identity, and its novelty should be framed that way
**Problem**: Let τ = log(1/ε), or log(1/σ). Part (a) gives d log n/dτ = -(1 - R_τ), where R is the radial ratio. Hence n(τ) = n(τ_0)·exp(-∫(1 - R) dτ), and while n > 0 the trajectory lands if and only if ∫^∞(1 - R) dτ = ∞.

- (b) follows by bounding R ≤ ϱ̄ + (γ + ζ)/n.
- (c) is the case where the integral is finite, the Levinson/Grönwall-type statement that integrable perturbations preserve asymptotic behaviour.
- (d) and the remark at l.970 about rotation follow because R, not ϱ, is the decisive quantity.
- The 1/(1-t) singularity disappears in log-time.

**Evidence Anchor**: text: §1 l.52 "A trajectory lands if its error stays a fixed fraction"
**Why it matters**: The contribution bullet presents a landing condition as a result. Readers from my field will see it as a reformulation of comparison and ISS-type results, which is fine if the paper says so. The exact identity also gives a sharper, necessary-and-sufficient statement.
**Suggestion**: Put the log-time identity and the iff criterion in the main text, derive (b) and (c) as corollaries in two lines, and cite comparison and converging-input-converging-state results alongside Khalil.
**Severity**: Minor
**Confidence**: 4 — core expertise

### W8: The correlation between the decrease of log n and the radial integral is the integrated identity
**Problem**: The reported correlation of at least 0.993 between the decrease of log n_t and ∫(1 - R) is the integrated form of the radial identity evaluated on the discrete sampler. It measures discretisation fidelity, not mechanism. In the same way, the AUC of C is constrained by n at σ = 0.585 and the endpoint distance, since exp(-∫(1 - R)) is exactly the ratio of n at the end of the window to n at its start.
**Evidence Anchor**: text: App. A.6 l.731 "radial ratio (trapezoidal rule) have correlation at least 0.993 across the samples of each model"
**Why it matters**: Without the label "a discretisation check of an identity", a reader may count this as empirical support for the mechanism.
**Suggestion**: Label it as a discretisation check. For mechanism, use the predictive-anchor quantities measured only above a cut-off level.
**Severity**: Minor
**Confidence**: 4 — direct consequence of Theorem 4.1(a)

### Detailed Comments

#### Assumption Audit
- **Explicit assumptions**: The continuity and C^1 settings of Theorem 4.1 are appropriate. The hypothesis ζ_t → 0 in (b) is not innocuous. It requires the exact posterior at the state to concentrate on a, which is the basin-selection condition, so (b) is "selected basin plus contraction ⇒ landing". This is a strength if made explicit (W4(iii)).
- **Implicit assumptions**: That the σ→0 tail of the flow is where landing is decided. For EDM preconditioning that tail is dynamically inert, because the endpoint lies within O(σ_0) of x(σ_0) (W1). Also, that "on-atom under d1/d2 < 1/3" is a proxy for landing. It is a finite-distance threshold, and the paper concedes the point.
- **Paradigmatic assumptions**: ML practice treats the 18-step schedule as the object of study. Numerical analysis would separate properties of the flow from properties of the discretisation. The 36- and 64-step runs do this for the certificate. The same separation should be done for the swaps (do landing levels move with step count?).

#### Cross-Disciplinary Connections
- **Parallel research**: Converging-input converging-state and input-to-state stability (Sontag) are the natural frame for (b). Levinson-type asymptotic integration (Coppel) frames (c). Exponential-integrator analysis (Hochbruck and Ostermann) and DPM-Solver-type samplers rewrite the EDM step in log-σ, where the extrapolating weights of the Heun step become transparent. The statistical-physics speciation and collapse picture (Biroli, Bonnaire, de Bortoli and Mézard) is already cited and fits the "choice" readout well.
- **Borrowing opportunities**: Use the log-time identity (W7) and a finite-time Lyapunov exponent along the radial direction as the per-trajectory diagnostic. Per-step Dahlquist-style linear stability of the EDM Heun map (C.2(d) is essentially this) could be shown as a stability-region figure.
- **Methodological borrowing**: Continuation in step count and in final cut-off σ_min, standard in numerical analysis, would separate flow properties from discretisation and horizon effects (W3).

#### Practical Impact
- **Real-world application**: The practical message, "landing is late and depends on the handed state", is plausible and useful for designing late-stage interventions. The paper rightly does not overclaim detection.
- **Implementation feasibility**: The suggested additions (hand-over distances, argmax q readout, null-field swap, step-count continuation) reuse existing runs or need minutes of GPU time by the paper's own compute figures.
- **Stakeholders**: Outside my remit.

#### Broader Implications
- **Ethical dimensions**: Not assessed (blind spot declared).
- **Social impact**: Not assessed.
- **Future directions**: A finite-horizon theory that predicts the on-atom fraction from measured radial ratios above σ*, together with a test at several step counts, would make the theory predictive and of interest beyond the memorisation community.

### Cross-Disciplinary Reading Recommendations
- Khalil, Nonlinear Systems (already cited): Lemmas on vanishing and non-vanishing perturbations, for an exact correspondence with (b).
- Sontag (1989), "Smooth stabilization implies coprime factorization": the origin of input-to-state stability. The converging-input converging-state property is what (b) states in log-time.
- Coppel (1965), Stability and Asymptotic Behavior of Differential Equations: Levinson-type results that integrable perturbations preserve asymptotic behaviour, as in (c).
- Hochbruck and Ostermann (2010), "Exponential integrators", Acta Numerica: a frame for the EDM Heun step in log-σ.
- Lu et al. (2022), "DPM-Solver: A fast ODE solver for diffusion probabilistic model sampling in around 10 steps": exponential-integrator samplers, useful as a second sampler to check that landing levels are not artefacts of Heun.

~~~yaml suggested-references
- title: "Nonlinear Systems"
  authors: ["Khalil, H. K."]
  year: "2002"
  doi: null
  arxiv_id: null
- title: "Smooth stabilization implies coprime factorization"
  authors: ["Sontag, E. D."]
  year: "1989"
  doi: null
  arxiv_id: null
- title: "Stability and Asymptotic Behavior of Differential Equations"
  authors: ["Coppel, W. A."]
  year: "1965"
  doi: null
  arxiv_id: null
- title: "Exponential integrators"
  authors: ["Hochbruck, M.", "Ostermann, A."]
  year: "2010"
  doi: null
  arxiv_id: null
- title: "DPM-Solver: A fast ODE solver for diffusion probabilistic model sampling in around 10 steps"
  authors: ["Lu, C.", "Zhou, Y.", "Bao, F.", "Chen, J.", "Li, C.", "Zhu, J."]
  year: "2022"
  doi: null
  arxiv_id: "2206.00927"
~~~

### Questions for Authors
1. Do you agree that EDM-preconditioned networks with bounded F_θ satisfy the hypotheses of Lemma B.3 in σ-time, so that none of your EDM models lands exactly? If so, which of your results distinguishes the memorising model dynamically, other than finite-window contraction?
2. Can you restate Theorem 4.1 with n_t = |Z_t - t a| and confirm that the EDM measurements then coincide with the theorem's quantities up to the factor t?
3. What hand-over distances n(σ_lo) do the exact→net runs actually reach, and what effective contraction exponent does the network achieve below each swap level, compared with the parameterisation null?
4. Do the exact→net landing levels move when the schedule has 36 or 64 steps, or when σ_min is lowered?
5. How does =L compare with argmax_j q_j(x(s), s) along the network's own trajectory, and with a null-field net→exact run?

### Minor Issues
- In l.248, "stops contracting" contradicts the contraction factor of 2-3 reported in Appendix E. Prefer "contracts too slowly over the remaining horizon".
- Figure 2(b) caption: "nt stops shrinking" describes the σ→0 limit. On the actual schedule n keeps shrinking slowly. Make the distinction explicit.
- Proposition C.2(b) uses the triangle inequality and loses direction. A version stated with the radial ratio, which is measurable, would be tighter and would explain the 18-step looseness without needing the c⋆ discussion.
