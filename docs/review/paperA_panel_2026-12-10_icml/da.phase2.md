# Devil's Advocate Review: "Which Interventions Keep the Exact Conditional Flow on Its Training Set?" (ICML 2027 panel, 2026-12-10)

contract_role: da
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "The core logical chain holds, but there are overgeneralised phrasings, unflagged scope shifts between informal and formal statements, under-discussed alternative explanations, or empirical choices that look selective"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Calibration Status

`NOT_CALIBRATED`

This is a seat report. The final panel topology is not known until every seat has finished, so the report is not calibrated.

### Basis of the D3 score

I scored D3 `warn`, not `block`, for these reasons:

- I checked each abstract-level claim against the formal statement it rests on, and each one is entailed as scoped:
  - Theorems 5.1 and 5.2 for "only reweight as t → 1";
  - Proposition 5.5(a) for the intermediate-field condition;
  - Corollary C.15 for the conjunction threshold;
  - Theorem 5.4 for the spectral criterion;
  - Equation (5) and Theorems B.5/B.7 for the hard regimes.
- I spot-checked two proof steps and found no gap:
  - the (S2) lower bound for an arbitrary mixing measure in Theorem 5.1 (Steps 5-6 of Appendix C.4, which use compactness of the closed simplex);
  - the congruence argument for Theorem 5.4(d) (Appendix C.7).
- The defects I found sit one level up, in the paragraphs that turn these limit theorems into statements about memorisation, replication, trained samplers and sampler design. There:
  - a regime that the introduction excludes is silently re-admitted (M1);
  - a classification that is discontinuous in the parameters is used as if it ordered observable behaviour (M2);
  - the stated audience is not served by any result (M3);
  - the main-text learned-field evidence shows the favourable configurations (M4).
- None of these invalidates a headline theorem. Together they mean the interpretive chain does not hold as written.

### What the paper does well

- Scope is unusually explicit:
  - Table 1 maps every intervention across three regimes;
  - the Limitations section names the finite-cutoff mass;
  - the introduction says the results do not describe trained samplers.
- The two-atom threshold wc = 1/sinh²B has a closed form, a pitchfork mechanism and a near-threshold law, and Table 17 confirms them numerically.
- The spectral criterion, with its certified sink balls (Proposition F.2), is a genuine piece of analysis.
- Exceptions to the learned-field results are disclosed in full in the appendix (Tables 18 and 19).

My challenges target how the results are framed and used, not whether the theorems are true.

### Criterion-Bound Judgements

| Dimension / criterion | Criterion source | Judgement | Evidence pointers | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Core thesis challenge | DA agent file, challenge 1 | PARTLY_MEETS | findings M2 and M3; §1 p. 2 "What the answer changes" | The theorems hold as scoped. The premise that the t → 1 endpoint support is the right object for memorisation is not defended against the paper's own finite-cutoff and learned-field evidence. | I did not audit all proofs; I spot-checked Thm 5.1 and Thm 5.4(d) | yes, through the D3 warn |
| Cherry-picking detection | DA agent file, challenge 2 | PARTLY_MEETS | finding M4; Table 2 p. 8 against Tables 18 and 19 pp. 80 | The main-text learned table shows the configurations that fit best. The failures are in the appendix only. | Everything is disclosed in the appendix, so this is selection, not concealment | yes, moderate |
| Confirmation bias detection | DA agent file, challenge 3 | MEETS | §7 p. 8; captions of Tables 13 and 16 | The numerics are repeatedly labelled as consistency checks that cannot test the theorems, and negative learned results are reported. | none identified | no |
| Logic chain validation | DA agent file, challenge 4 | PARTLY_MEETS | findings M1 and M2; minor items MN2 and MN3 | The formal chain holds. Some implication paragraphs extend results to regimes that the introduction excludes, or read a limit classification as a finite-time ordering. | none identified | yes |
| Overgeneralisation check | DA agent file, challenge 5 | PARTLY_MEETS | findings M1 and M3; minor item MN5 | "Does not transfer" rests on two MLP types in d ≤ 2. The memorisation implications are applied to text-to-image results. | none identified | yes |
| Alternative paths analysis | DA agent file, challenge 6 | PARTLY_MEETS | alternatives listed below | A finite-cutoff, δ-neighbourhood formulation that replication criteria actually measure is not considered as the primary object. | none identified | no, advisory |
| Stakeholder blind spots | DA agent file, challenge 7 | NOT_ASSESSED | none | Outside the core remit for a theory paper; brief notes below | not assessed | no |
| So-what test | DA agent file, challenge 8 | PARTLY_MEETS | finding M3 | The contribution to exact-field theory is real. The claimed relevance to designers and to trained-model memorisation is not supported by any result in the paper. | Significance is owned by the editor-in-chief seat (D6) | yes, via the significance argument |
| Field-norm severity calibration | DA agent file, challenge 9 | MEETS | MAJOR table, norm columns | No CRITICAL or MAJOR severity here rests on an external field norm; every one rests on the manuscript's own statements or numbers. | none identified | no |

### Strongest Counter-Argument

The paper classifies the support of the t → 1 endpoint law of the exact conditional flow. That is a discontinuous functional of the field. No fitted model inherits it, and no replication criterion measures it. The paper's own results show this:

- Proposition D.1: every velocity network with an integrable Lipschitz bound has an atomless endpoint law.
- Section 6: matching the exact field at a tie needs a Lipschitz constant of order ε⁻².
- Section 6 again: replication criteria measure δ-neighbourhoods, not atoms.

The classification is also discontinuous in the parameters:

- wc → 0 as labels become confident.
- The blend probability is zero at wc and, at fixed w/wc, falls with B.
- At a practical cutoff, the label average that "only reweights" already leaves 0.32 of the sources within 0.05 of the midpoint (Table 15). At that bandwidth, an imperceptibly small positive w flips the limit classification.

The sign rule holds in a regime that, on the authors' own account, no deployed pipeline uses. In both hard regimes, including the one in which classifier-free guidance is trained, a two-field average already blends. So the "three fields, one subtracted" rule is a property of strictly positive priors, not of guidance or composition.

Trained networks contradict the exact field in both directions: they miss the blends it has, and they leave training images where it does not.

A sceptic concludes that the paper rigorously answers a question whose answer changes nothing that a theorist of trained models, an auditor or a sampler designer could observe. What survives is a clean piece of ODE analysis of signed posterior-mean flows:

- the pitchfork at wc;
- the intermediate-field condition;
- the spectral criterion.

Its value has to be argued as mathematics of the regression target, not as guidance for memorisation practice.

### Logic-chain commentary on the MAJOR findings

**M1 (regime re-admitted).**
- What the introduction says:
  - The results "do not say" that classifier-free guidance trained with condition dropout on shared class or text labels only reweights (p. 2, lines 083-086).
  - Table 1 marks guidance under hard shared labels as not covered.
- What the Impact Statement says (p. 9, lines 466-471):
  - Randomised conditioning and early guidance withholding reduce copying in trained models.
  - The latter is "a schedule in the class of Theorem 5.2".
  - "our result says only that such a reduction does not come from the limiting regression target".
- What Appendix A.1 adds (p. 16, lines 856-860): the same inference, for "trained text-to-image models".
- Why the inference fails as written: Theorem 5.2(c) requires p, q ∈ P_N^+. Only the schedule's shape is in the class; the conditioning regime of the cited systems is not shown to be. The inference holds only if those samplers' conditioning gives strictly positive priors, or identifies each record under hard conditioning. The paper never states that condition at the point where it draws the conclusion.
- Where else this matters: the main-text "What the answer changes" paragraph (p. 2) makes the same move in general form ("a reduction of copying they bring in a trained sampler comes from the fit, the finite cutoff or the discretisation").

**M2 (limit classification read as an ordering).**
- The sign rule is a statement about the order of limits: t → 1 first, at fixed h > 0. The paper's own numbers show it is not uniform in h and is discontinuous in w at wc:
  - Table 15 (p. 74): with label averaging at w = 0, h = 0.05 (B = 400) and ε = 10⁻³, 0.3235 of N(0, 1) sources lie within 0.05 of the midpoint.
  - At that B, wc = 1/sinh²(400) is numerically zero. Any w above it is classified "leaves the training set", w = 0 is classified "only reweights", and the finite-time flow cannot tell them apart, because it is continuous in w.
  - Conversely, at fixed w/wc the limiting blend probability falls with B: 0.406, 0.182 and 0.069 at B = 1, 2, 3 for w = 2wc (Table 17), and the formal law scales as 1/cosh B.
- So the rule's labels do not order the quantity that the Impact Statement and A.1 care about: mass near a non-training point at the cutoff a sampler actually uses.
- What the Limitations admit: the mass "grows as h decreases at fixed ε" and is bounded "neither uniformly in h nor for learned fields".
- What the paper still does:
  - the abstract, the conclusion and the Figure 1 caption ("send almost every source to a training atom") present the dichotomy as the answer to the title;
  - the Impact Statement uses it to rank interventions by replication risk.

**M3 (stated audience not served).**
- The paper says it is addressed "to theorists of memorisation and to designers of guidance and composition rules" (p. 1, lines 041-043). Its own evidence removes every channel through which a designer could use the answer:
  - Proposition D.1: regular velocity networks have no endpoint atoms.
  - Section 6: the blend needs a Lipschitz constant of order ε⁻², so regression loss does not control it.
  - p. 2, lines 078-081: the bandwidth-based log-odds that set the thresholds "have no measured deployed value".
  - Section 7: trained networks miss the blends and leave the CIFAR-10 images where the exact field does not.
- The only designer-facing statements are therefore about an object that designers never sample from:
  - "fixed-step samplers are not a reliable mitigation";
  - "wc ≈ 4e^(−2B)".
- The core mathematics survives this, but the significance argument does not, as written.

**M4 (main-text learned evidence is the favourable subset).**
- What the main text shows: Table 2 shows B = 1 (2wc and 5wc) and the triangle centre at 2wc.
- What the main text says:
  - data predictors with the tie-centred input end "within 0.012 ... in every seed shown and within 0.036 in four of five seeds at B = 3";
  - contribution 4 says networks find the basin "reliably" with that input;
  - Section 7 says standard velocity networks "miss the blend at every guidance strength".
- What Tables 18 and 19 (p. 80) and Appendix F.2 (pp. 76-77) show:
  - At B = 3, seed 0 leaves the midpoint empty up to 5wc, and seeds 1 and 4 leave it empty just above wc. The "fifth seed" is a total miss, not a slightly larger deviation.
  - On the triangle at 5wc, seed 0 is 112 sources (0.055) above the exact count, still rising.
  - At B = 2, the deviation reaches 0.029.
  - The velocity network with the same input returns 0 in one of five seeds at B = 1, 2wc, and 3 of 2048 sources in one triangle seed.
  - At B = 3 the standard velocity networks put 0.048 ± 0.083 of their sources at the midpoint at w = 0, where the exact field puts none. So the learned midpoint mass is uncorrelated with the exact threshold; it is not simply "missing".
- Why it matters: the venue does not oblige reviewers to read the appendix, so the main text overstates reliability and understates spurious learned blends.

No finding reaches CRITICAL:

- I looked for a headline claim that the formal results do not entail, an internal contradiction in a theorem statement, and a numerical result that contradicts a theorem. I found none.
- I checked the abstract claims, Theorems 5.1-5.4, Proposition 5.5, Table 1, Sections 7-9, the Impact Statement, Appendix A.1 and Tables 15-19.
- Each MAJOR item leaves the core theorems standing.

### Minor issues

- **MN1. B is called both the log-odds and half the log-odds.**
  - The abstract says the conditions have "log-odds ±2B".
  - Contribution 2 and the text after Proposition 5.5 give "log-odds B, 0, −B" and "restricted log-odds ±B, 0".
  - Table 3 defines B as half the log-odds.
  - A reader who takes contribution 2 literally computes wc = 1/sinh²(log-odds), which is wrong by a factor of two in the argument.
  - Evidence anchor: text: §1 contribution 2, p. 2, lines 105-107 "with log-odds B, 0, −B"; abstract, p. 1, line 031 "log-odds ±2B, it sends positive". Confidence 5 (direct comparison of definitions).
- **MN2. "Fixed by the number and signs" overstates what is proved.**
  - The number and signs of the combined fields are necessary only:
    - Proposition 5.5 is "necessary, not sufficient";
    - Figure 5(b) shows a bounded region;
    - Appendix A.3 shows that opposing preferences alone can leave the midpoint repelling for every w ≥ 0.
  - The sentence should say they fix when the support stays on the atoms.
  - Evidence anchor: text: §1 "What the answer changes", p. 2, lines 099-101 "the support of the regression target is fixed by the"; "number and signs of the combined fields". Confidence 5.
- **MN3. "Elsewhere it is sufficient" has no referent.**
  - Theorem 5.4(d) assumes the common equilibrium Mav(ξ⋆) = Mu(ξ⋆) = z. Wherever that holds, Γ(ξ⋆) ≺ 0 exactly when w > wc (Step 2 of its proof, by congruence), so the threshold is exact for ξ⋆ in every such configuration, symmetric or not.
  - Where the common equilibrium fails, (d) does not apply at all.
  - The sentence conflates "exact for this profile" with "exact for the blend". The second fails because other profiles, such as the simplex face centroids at 0.97 to 1.14 wc, may attract below wc.
  - Evidence anchor: text: §5.4, p. 6, lines 289-292 "is suﬀicient, not exact"; §1 contribution 2 "elsewhere it is suﬀicient". Confidence 4 (read against the proof in Appendix C.7).
- **MN4. The equal-scale negative-prompt example is chosen where equal scales never blend.**
  - §5.5 reports that "equal scales ... never blend there" at (B_pos, B_neg) = (2, 1/4).
  - Appendix F.2 shows that equal scales do blend at (2, 1) for s ∈ [0.97, 1.06], and at (3, 2) for s ∈ (1.07, 5.70).
  - The main text should give both.
  - Evidence anchor: text: §5.5, p. 7, lines 372-376 "bility 0.316, and equal scales". Confidence 4.
- **MN5. "Does not transfer" is generalised beyond the evidence.** The claim rests on two MLP types, d ≤ 2 and three to five seeds (Limitations). The paper's own data-predictor parametrisation:
  - reproduces the blend with the tie-centred input;
  - reaches it in one seed without that input (B = 1, 2wc).
  - Evidence anchor: text: §1, p. 3, lines 136-139 "blend dichotomy does not transfer". Confidence 4.
- **MN6. Table 1 understates the shared-label regime.**
  - Table 1 marks positive field mixtures under hard shared labels as not covered.
  - Yet the conjunction row's "every w ≥ 0" includes w = 0, where the conjunction is an equal two-field positive mixture that charges a two-class tie (Theorem B.7(c)).
  - So in the regime closest to deployment, a positive mixture of two fields already leaves the training set. That bears directly on where the sign rule fails, and the table should say so.
  - Evidence anchor: table: Table 1, p. 3, row "Positive field mixtures", column "Hard, shared labels". Confidence 4.
- **MN7. The CIFAR-10 contrast compares a finite cutoff with a limit.**
  - §7 contrasts trained label-noise networks at ε = 10⁻⁴ (RK4) with the exact field's limit ("where the exact field ends on an image").
  - The exact field is not evaluated at the same cutoff and integrator, so the contrast confounds learned-field error with truncation.
  - Appendix A.4 concedes the confound, but the main text does not.
  - Evidence anchor: text: §7, p. 8, lines 403-405 "images, where the exact field ends on an image". Confidence 3 (the size of the confound is not quantified in the paper).

### Ignored Alternative Explanations/Paths

1. **Blends as an artefact of strict positivity.**
   - The "three fields, one subtracted" requirement can be read as a statement about when strictly positive priors force symmetry breaking at a tie, rather than about guidance or composition.
   - The hard limit, where any two-field average blends (equation (5)), and wc → 0 as h → 0 both fit this more parsimonious reading.
   - The paper should say which reading it intends.
2. **Non-transfer as a parametrisation artefact.**
   - The learned-field failure may come from the input encoding and output parametrisation of small MLPs, not from an intrinsic regularity barrier.
   - The tie-centred input with data prediction recovers the blend.
   - Data-prediction (denoiser) parametrisations are common in practice.
3. **A finite-cutoff object.**
   - An alternative primary object is the mass within δ of a non-training point at t = 1 − ε, bounded uniformly in h.
   - It is what replication criteria measure (the paper's own §6 point), and it is continuous in w and h.
   - A result of this kind would answer M2 and part of M3.

### Missing Stakeholder Perspectives

- Practitioners who use data-prediction or denoiser parametrisations: the transfer conclusions are drawn mainly from velocity MLPs.
- Black-box auditors: Appendix A.1 notes that they cannot use the record ranking, but the Impact Statement frames the risk from the data holder's side.

### Unexamined Premise

The whole paper assumes that the support of the limiting endpoint law is the right formalisation of "staying on the training set". Section 6 itself concedes that an atomless law can put almost all its mass within any δ of the atoms, and that replication criteria measure exactly that. By the paper's own argument, then, the atom-versus-blend distinction is not the replication-relevant quantity, and the choice of object needs a defence the manuscript does not give.

### Observations (Non-Defects)

- **The 143-of-3841 check is a sanity check.** All 143 signed combinations with a sink profile subtract an intermediate prior, but this only confirms a proven necessary condition and cannot test sufficiency. The appendix says so; the main text presents it under "Numerical evidence".
- **Positive probability can be negligible in higher dimension.**
  - The certified lower bounds of Proposition F.2 are good practice.
  - In d = 8 they are of order 10⁻²⁹ to 10⁻³⁹, and sampling puts the simplex basins at 1.1 and 2 wc below about 10⁻⁴.
  - The main-text "in any dimension" claim is qualitative and correctly stated, but readers should not infer that the blend mass is material in higher dimension.
- **CIFAR-10 pair selection.** The eight CIFAR-10 pairs chosen for their margin give 0.224 at 2wc, against 0.050 for the twelve random pairs. The selection is disclosed, and the main text gives no magnitude, so this is not a defect.

#### CRITICAL

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|---|---|---|---|---|---|

#### MAJOR

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|---|---|---|---|---|---|
| M1 | Logic chain / internal consistency (D3) | The Impact Statement and Appendix A.1 apply Theorem 5.2 to copying reductions reported for trained text-to-image samplers: randomised captions, and early guidance withholding called "a schedule in the class of Theorem 5.2". They conclude that such reductions do not come from the limiting target. The introduction says the results do not speak to classifier-free guidance on shared class or text labels, and Theorem 5.2(c) requires strictly positive priors. Fix: state the condition under which the inference holds (positive priors, or identifying labels under hard conditioning), and either show that the cited settings meet it or withdraw the inference there. | text: Impact Statement, p. 9, lines 466-471 "which with a fixed onset is a schedule in the class"; §1, p. 2, line 085 "shared class or text labels, and our results do not say that" | 4 (direct comparison of the paper's own scope statements with the theorem's hypotheses) | n/a: severity rests on an internal contradiction, not on a field norm | n/a |
| M2 | Overgeneralisation / alternative explanation (D3) | The "only reweight" versus "leaves the training set" dichotomy is a property of t → 1 at fixed h. It is non-uniform in h and discontinuous in w at wc. Table 15 gives 0.3235 of the sources within 0.05 of the midpoint at ε = 10⁻³ under w = 0 (h = 0.05, B = 400), where wc is numerically zero, so the finite-time flow cannot separate a "reweighting" from a "blending" intervention. At fixed w/wc the limiting blend probability falls with B (Table 17). The title, the abstract, the Figure 1 caption and the Impact Statement still use the dichotomy to rank interventions by replication relevance. Fix: add a finite-cutoff statement uniform in h (or in B), or reframe the interpretive claims as limit-only and remove the risk ranking. | text: §8 Limitations, p. 8, lines 414-419 "of the sources lie within 0.05 of the midpoint at"; "we bound it neither uniformly in h nor for learned" | 4 (computed from the paper's own Tables 15 and 17 and continuity of the finite-time flow in w) | n/a: rests on the paper's own numbers | n/a |
| M3 | So-what test (D6-adjacent) | The paper is addressed to designers of guidance and composition rules, but its own results remove every channel through which they could act. Regular velocity networks have no endpoint atoms (Proposition D.1). The blend needs a Lipschitz constant of order ε⁻², which regression loss does not control. The thresholds' log-odds "have no measured deployed value". Trained networks contradict the exact field in both directions (Section 7). The sign rule holds only in the positive-prior regime, and fails in both hard regimes, where a two-field average already blends. Fix: either restrict the audience and the significance claim to the mathematics of the regression target, or add a result that links a quantity fitting does control (for example δ-mass at a finite cutoff under an error or Lipschitz budget) to the sign rule. | text: §1, p. 1, lines 041-043 "The results are addressed to theorists of"; §1, p. 2, line 081 "thresholds have no measured deployed value" | 4 (the argument uses only the paper's own propositions and admissions) | n/a: rests on the paper's stated audience versus its own results | n/a |
| M4 | Cherry-picking (D3) | Main-text Table 2 and Section 7 show the configurations where learned networks fit best. They claim agreement "in every seed shown" and, in contribution 4, a "reliably" found basin. Tables 18 and 19 show that at B = 3 seed 0 leaves the midpoint empty up to 5wc and seeds 1 and 4 leave it empty just above wc. They also show 0.055 excess in a triangle seed at 5wc, a velocity-oracle seed at 0, and spurious midpoint mass (0.048 ± 0.083) from velocity networks at w = 0 at B = 3. Fix: add the B = 2 and B = 3 rows and the triangle rows at 5wc and 10wc to Table 2, drop "reliably", and report the spurious w = 0 mass in the main text. | text: §7, p. 8, line 438 "same sources in every seed shown and within 0.036 in four"; §1 contribution 4, p. 2 "networks find its basin reliably only with" | 4 (per-seed counts read directly from Tables 18 and 19) | n/a: rests on the main-text claims versus the appendix data | n/a |

