contract_role: domain
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "the delta over the closest work is overstated or vague"

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

I read the paper as a researcher in diffusion and flow-matching theory, with a focus on three things: the real delta over Liu & Zuazua (2026) and the other closest convergence theorems, whether cited works are reported with their actual hypotheses, and whether the new d = 8 / d = 32 learned-composition results (Table 17) are consistent with the learned-fields contribution and the abstract. I did not check proof rigour line by line. For the 2026 preprints I compared the manuscript's descriptions with the public arXiv abstract pages only, not the full texts, and I flag where that limits my confidence.

Overall the domain positioning is careful and unusually honest: Appendix B.1 openly concedes that the fixed-strength part of Theorem 5.3(a) follows from Jiang & Ma (2026) plus Liu & Zuazua (2026). The new content, which I believe is real, is the three-field blend (Theorem 5.4), the spectral criterion (Theorem 5.5) and the sign rule (Proposition 5.6). The problems are (i) the delta over Liu & Zuazua (2026) is stated through a "two laws" restriction that their own abstract does not make, (ii) the contributions list and abstract still present the two-field results as part of the contribution without saying they are partly known, and (iii) the learned-network claims, in particular the abstract sentence about tie-centred inputs, go beyond what the d ≤ 2 and the incomplete d = 8 / 32 runs can support. The paper also places itself between "the exact field memorises" and "trained models generalise" a little too firmly on the exact-field side in its practical advice.

### S1: The three-field blend and the sign rule are a genuine addition to the exact-field literature
Earlier exact-field results (Biroli et al. 2024 on speciation and collapse, Wan et al. 2025, Liu & Zuazua 2025/2026) establish convergence and memorisation. As the manuscript reports them, they leave open which equilibria of a signed combination are reached with positive probability. Proposition 5.6 and Theorem 5.5 answer exactly that question for constant-coefficient combinations at a common positive-prior support. The result that a blend at a two-atom tie needs a subtracted field with intermediate restricted log-odds is clean, checkable, and new to me. Identifying the Liu et al. (2022) conjunction with guided label averaging (Eq. (20)) is also correct algebraically for equal weights.
**Evidence Anchor**: equation: Eq. (22) and Proposition 5.6(a)–(c), sign of F' at a profile

### S2: Transparent comparison with the closest convergence theorems
Appendix B.1 and Table 8 set each prior theorem beside the paper's results. They derive the fixed-strength atomicity claim from Jiang & Ma (2026) and Liu & Zuazua (2026) instead of hiding the overlap, and they give the exact change of variables between the heat-flow probability-flow ODE and the linear-interpolant field. This is the right standard for a paper whose closest competitors appeared in the last six months.
**Evidence Anchor**: table: Table 8 — prior results and endpoint claims on finite data, row "Deduction above from the two preceding results"

### S3: The hard-conditioning counterexample correctly locates where positivity matters
Eq. (12) shows that under hard conditioning a fixed average of two exact fields already sends every source to a weighted average of atoms. This correctly separates the positive-prior regime, where two fields cannot blend, from the degenerate one. Many informal claims in the composition literature miss this distinction.
**Evidence Anchor**: equation: Eq. (12), the average of hard-conditioning fields sending every source to z

### W1: The delta over Liu & Zuazua (2026) relies on a "two laws" restriction that needs verification
**Problem**: Section 2 says Liu & Zuazua (2026, Theorem 2.5, v2) treat "a mixture or guidance of the scores of two finite atomic laws". The public abstract of arXiv:2605.12231v2 describes "convex or extrapolative combinations of logarithmic heat gradients" and states that for finite atomic measures every deterministic trajectory converges to an equilibrium. It does not restrict to two components. If their Theorem 2.5 allows any finite convex or extrapolative combination, then (a) convergence of every trajectory for finite mixtures in Theorem 5.1, and the convergence part of the three-field composite in Theorems 5.4–5.5, are already covered. The paper's remaining delta would then be the measure-zero/positive-measure classification (the spectral criterion and the sign rule), arbitrary mixing measures Π, and bounded-variation schedules. That delta is still real, but it is narrower than the related-work and Table 8 framing suggests.
**Evidence Anchor**: text: §2 Convergence of the flow "or guidance of the scores of two ﬁnite atomic laws with a constant weight"
**Why it matters**: Stating correctly what the closest prior result covers is the core of the novelty claim for Section 5.
**Suggestion**: Quote the exact hypotheses of Liu & Zuazua (2026, v2) Theorem 2.5 on the number and signs of components. If more than two are allowed, restate the delta as positive-probability classification plus mixing measures and schedules, and revise Table 8 accordingly.
**Severity**: Major
**Confidence**: 3 — checked against the arXiv abstract only, not the full theorem statement

### W2: The contributions list and abstract do not say that the two-field results are partly known
**Problem**: Contribution 1 and the abstract present "fixed combinations of two fields end on an atom a.s." as a result of this paper. Section 2 and Appendix B.1 concede that the fixed-strength guidance case follows from Jiang & Ma (2026) with Liu & Zuazua (2026), and that the hard-conditioning case follows from Liu & Zuazua (2026, Theorem 2.5 and Corollary 3.7). The new parts are the arbitrary sign c ∈ R for general p, q, the bounded-variation schedules, and the arbitrary mixing measures. The headline does not separate these.
**Evidence Anchor**: text: Contributions, item 1 "guidance schedules and ﬁxed combinations of two ﬁelds end on an atom a.s."
**Why it matters**: A reader of the abstract and contributions will credit the fixed-guidance atomicity result to this paper.
**Suggestion**: In Contribution 1, add a clause such as "fixed-strength guidance also follows from [Jiang & Ma; Liu & Zuazua]; new here are arbitrary mixtures and schedules of bounded variation".
**Severity**: Minor
**Confidence**: 4 — the manuscript states the overlap itself in Appendix B.1

### W3: The d = 8 and d = 32 learned-composition runs cannot test the paper's learned-field mechanism
**Problem**: Table 17 has only a velocity network and a data network labelled cfm_x_a. In the two-dimensional appendix, cfm_x_a names a variant with one rescaled input centred at each vertex, which "could not be evaluated". No arm in d = 8 / 32 has the input centred at the tie, which is the only configuration that reproduces the blend in d ≤ 2. So these runs can confirm that networks without the tie input miss the blend, but not that the tie input is what restores it in higher dimension. In addition, between 0.00 and 0.99 of the sources end at neither an atom nor the midpoint, and in four of the ten finished runs trajectories leave the unit ball by orders of magnitude. These networks do not reproduce the exact field even away from the tie. Their failure at the midpoint is therefore confounded with a general failure, and cannot be attributed to the O(ε²) boundary layer that Section 6 and the conclusion invoke. There is no outright contradiction with Contribution 4, but the abstract's "In low-dimensional experiments, standard velocity networks miss these blends" now rests partly on runs that the paper itself calls incomplete and uninformative about where samples go. Only 10 of 27 runs finished.
**Evidence Anchor**: table: Table 17 — only "velocity" and "data (cfm_x_a)" rows, no tie-centred-input arm; off-atom, off-midpoint fraction up to 0.99 (velocity, d = 32, 10wc)
**Why it matters**: The learned-fields contribution is the paper's only bridge from the exact field to trained models. Its mechanism (resolving the tie layer) is supported only in d ≤ 2.
**Suggestion**: Either add a tie-centred-input arm in d = 8 / 32 and report the base-rate fraction ending at atoms, or restrict the abstract sentence and Contribution 4 to d ≤ 2 and present Table 17 as a negative sanity check. Disambiguate the cfm_x_a label between the d = 2 and d = 8 / 32 appendices.
**Severity**: Major
**Confidence**: 4 — direct reading of Table 17, Section 7 and Appendix E.2

### W4: "Reliably" in the abstract overstates the d ≤ 2 evidence
**Problem**: In d ≤ 2, velocity networks given the tie-centred input fail in some seeds (one of five at B = 1, 2wc; three of five at B = 2, 5wc; all at B = 3). The data predictor with the input fails one seed at B = 3. Conversely, a data predictor without the input reaches the exact value in one seed (0.415 against 0.406 at B = 1, 2wc). The defensible statement is narrower: data-predicting networks with a tie-centred input reproduced the blend in every seed at B ∈ {1, 2} and at the triangle centre, but not at the triangle's edge midpoints.
**Evidence Anchor**: text: Abstract "a network reproduces one reliably only when given an input centred at the tie"
**Why it matters**: The abstract is what practitioners will quote about whether trained samplers blend.
**Suggestion**: Name the parametrisation (data prediction), the B range, and the dimension in the abstract sentence.
**Severity**: Minor
**Confidence**: 4 — from Table 4, Table 16 summary and Appendix E.2 text

### W5: The practical advice attributes copying reductions in trained models to "error of the learned field"
**Problem**: The "What this means in practice" bullet says that the reduction of copying reported by Somepalli et al. (2023a) comes from the error of the learned field and not from the knob. This leans too far towards the exact-field side of the memorisation/generalisation divide. Training-time knobs (label noise, caption randomisation) change the regression target and the training dynamics, so they act through the learned field, not alongside it. The literature the paper cites (Kadkhodaie et al. 2024; Kamb & Ganguli 2025; Bonnaire et al. 2025) treats the departure of trained networks from the empirical optimum as the source of generalisation, not as a residual error. In addition, Somepalli et al. randomise text captions, a conditioning without a common finite positive-prior support. That setting is outside Theorem 4.2 and Theorem 5.1.
**Evidence Anchor**: text: §1 What this means in practice "a reduction of copying in trained networks (Somepalli et al., 2023a) comes from the error"
**Why it matters**: This is the sentence most likely to be cited, and it turns a statement about the exact field into a causal claim about trained models, which the paper's own Section 7 does not support (trained image networks do not follow the reference).
**Suggestion**: Rephrase as: under the exact field these knobs only reweight, so any reduction observed in trained models must arise through how the knob changes the learned field, a mechanism the exact field does not capture.
**Severity**: Major
**Confidence**: 4 — standard reading of the cited generalisation literature

### W6: The image-scale departure from the label-noise reference is left unexplained despite an available explanation
**Problem**: Section 8 says that the CIFAR-10 networks do not follow the reference and that the authors "do not identify why". With N = 2000 images, a 35.75M-parameter U-Net and 60000 iterations (Appendix E.1), the memorisation-onset timescale that Bonnaire et al. (2025) find grows linearly with N is an obvious candidate. The observed off-support fractions and the sublinear slopes are what one expects in the generalisation window before memorisation. Bonnaire et al. is cited in Section 2 but not used here.
**Evidence Anchor**: absence: Section 7 and Appendix E.1 discussion of the CIFAR-10 departure — expected engagement with the memorisation-onset timescale of Bonnaire et al. (2025) given N = 2000 and 60000 iterations; checked §2, §7, §8, Appendix E.1
**Why it matters**: It would place the image experiment correctly in the trained-models-generalise regime instead of leaving it as an anomaly.
**Suggestion**: Report the variance ratio against training iterations, or at least discuss the training-time regime in light of Bonnaire et al. (2025).
**Severity**: Minor
**Confidence**: 3 — inference from reported training budget; not tested

### W7: A directly relevant support-under-guidance result is discussed only in the appendix
**Problem**: Cao et al. (2026) is in the reference list and is summarised only in Appendix B.1, with hypotheses (disjoint convex supports with interior, density bounded below, finite data excluded). Its arXiv abstract makes a broader-sounding claim ("guided diffusion processes almost always generate samples that remain close to the target support", for DDIM and DDPM with exact scores) and states no convexity hypothesis. The appendix characterisation may be correct for its Theorem 3.1, but this is the closest work on support preservation under guidance and should appear in Section 2 with its hypotheses stated.
**Evidence Anchor**: text: Appendix B.1 "ﬁnite data are excluded"
**Why it matters**: Readers of Section 2 will not see the nearest competitor on the very question the title asks.
**Suggestion**: Move a one-sentence description of Cao et al. (2026) with its exact hypotheses into the Guidance or Convergence paragraph of Section 2.
**Severity**: Minor
**Confidence**: 3 — compared with the arXiv abstract only

### W8: The composition paragraph does not say that state-dependent AND operators fall outside the theory
**Problem**: Section 2 lists Skreta et al. (2025) as defining AND and OR operators. Their AND uses position- and time-dependent weights chosen with the Itô density estimator. Theorem 5.5 and Proposition 5.6 assume constant coefficients. The statement that the authors know no analysis of where composition ends on the exact field is fine, but the reader should be told that adaptive-weight compositions (SuperDiff AND, and possibly CompFlow, Miglior et al. 2026) are not covered by the sign rule.
**Evidence Anchor**: text: §2 Composition "deﬁne AND and OR operators for diﬀusion and ﬂow ﬁelds"
**Why it matters**: The sign rule can be over-generalised to all composition operators.
**Suggestion**: Add a sentence that the results cover constant-coefficient compositions and that state-dependent weights are open.
**Severity**: Minor
**Confidence**: 4 — known construction of the SuperDiff AND operator

### W9: Contribution 4 frames Proposition 6.1(a) one-sidedly
**Problem**: Proposition 6.1(a) shows that a network with integrable Lipschitz bounds gives an absolutely continuous endpoint law. Such a network puts no mass on a blend, but it also puts no mass on any training atom. The contribution sentence mentions only blends, which suggests a memorisation/blend asymmetry that the proposition does not contain. Its real content is that exact atoms of either kind need non-integrable Lipschitz growth, which is the trained-models-generalise side of the divide.
**Evidence Anchor**: text: Contributions, item 4 "A network with integrable Lipschitz bounds puts no mass on a blend"
**Why it matters**: It affects how the paper is placed between memorisation and generalisation.
**Suggestion**: State that such a network puts no mass on atoms or blends, so the question is mass near them at a finite cutoff.
**Severity**: Minor
**Confidence**: 4 — follows from the stated proposition

### W10: The literature on compositional generalisation in trained diffusion models is missing
**Problem**: The open question at the end of the abstract (whether trained compositional samplers reach such blends) has an empirical literature on how trained diffusion models compose concepts on synthetic tasks (for example Okawa et al., NeurIPS 2023, on multiplicative emergence of compositional abilities). It is not cited, and only Kamb & Ganguli (2025) is cited on the mechanism side.
**Evidence Anchor**: absence: §2 Composition and §9 Open questions — expected citations to empirical studies of compositional generalisation in trained diffusion models; checked §1, §2, §8, §9, reference list
**Why it matters**: It would connect the exact-field blends to what is known about trained compositional behaviour.
**Suggestion**: Add a short pointer to that line of work in Section 2 or the open questions.
**Severity**: Minor
**Confidence**: 3 — field knowledge; relevance is indirect

### Other comments without severity
Descriptions of Biroli et al. (2024), Raya & Ambrogioni (2023), Aithal et al. (2024), Chidambaram et al. (2024), Du et al. (2023), Bradley & Nakkiran (2025) and Benton et al. (2024) match my understanding of those works. I could not check the quoted theorem numbers of Azangulov et al. (2026, Theorem 3) and Jiang & Ma (2026, Theorems 4.2–4.3), because their abstracts do not state them; the editor may wish to have one seat check the full texts.
