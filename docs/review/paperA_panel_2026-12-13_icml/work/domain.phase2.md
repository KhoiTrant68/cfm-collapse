contract_role: domain
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "Localised inaccuracies that leave every main conclusion intact"

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

criteria_binding_unavailable

Reviewer: Peer Reviewer 2 (domain seat), configuration card #3. Confidence in this card: 4 of 5 (I work on the exact empirical optimum, guidance and composition; I did not check the proofs line by line). Calibration status: `NOT_CALIBRATED`.

**Domain verdict on D2 (warn).** The domain core is stated correctly. I checked the following and found them right: the exact minimiser as a posterior mean over the atoms (eq. (3), Fact 4.1); the split between hard conditioning, where the field is constrained only at observed labels, and Gaussian label noise, which gives a Nadaraya-Watson reweighting; the hyperplane exceptional set of Example A.1, which I re-derived; the two-atom threshold 1/sinh^2 B, about 4e^{-2B}; the reading of the conjunction of Liu et al. (2022) as eq. (11); the fact that combinations whose coefficients sum to one agree in score and velocity form; and the Hopfield identification of the posterior mean. None of the problems below changes a theorem or the positive-prior novelty (the sign rule, the conjunction threshold, the spectral test). They sit in the layer that describes and credits prior work, and that layer is less reliable than the mathematics:

- prior work gets more credit than the paper's own deduction supports (W1), or less than it is due (W2, W3);
- several works are cited for claims they do not make (W4, W6, W7, W8, W11);
- a mechanism is misdescribed (W5);
- recent, closely related analyses are missing (W9);
- the results are applied to text-to-image studies through a transfer the paper never states (W10).

All seventeen findings are Minor, each fixable with a sentence or a citation. Together they keep D2 at warn rather than pass.

**Reference date and coverage.** Reference date: `unknown`. The manuscript gives no submission or version date: page 1 says only that it is under review at ICML, and the latest dated item it cites is version 2 of Liu & Zuazua (2026), revised 29 October 2026. The coverage date is therefore the review date, 2026-12-13. Missing works from the 12 months before that date carry the note may postdate the manuscript.

**Card focus.**
1. Positioning against the closest prior results on the exact field and on guidance. Accurate for the works I checked myself, Liu & Zuazua (2026, version 2), Azangulov et al. (2026) and Bertrand et al. (2025), with the exceptions in W1, W2, W5, W8, W9, W13, W16 and W17.
2. Classifier-free guidance as trained in practice. Table 1 places it correctly, and the text says plainly which results do not apply to it (S2). The one gap is the unstated transfer to variance-preserving noise-prediction models (W10).
3. Composition. Liu et al. (2022), Du et al. (2023), Bradley et al. (2025) and Skreta et al. (2025) are represented correctly. The claim that the blends belong to the score-sum conjunction and not to the product of experts is right (S3). A principled product-of-experts sampler from 2025 is missing (W9).
4. Learned-field experiments.
   - What the text claims matches Table 2 and Appendix F.2. Standard velocity MLPs miss the blend. Their midpoint mass at B = 3, which appears even at w = 0, is a fitting error, as F.2 says. Data predictors given the tie-centred input asinh(tx/ε^2) track the exact fraction at B ≤ 2 with seed standard deviations of at most 0.007, and at most 0.023 on the triangle.
   - From the domain side, that input hands the network both where the tie is and the t/ε^2 scale of the posterior logits. No practical sampler has either, and the paper says so. The runs therefore show only that a regular network can represent a blend basin when told where it is, in d ≤ 2 with two or three atoms.
   - Whether the design and seed counts are adequate is for the methodology seat.

**Gap between the exact field and trained networks.** The paper limits itself to the regression target throughout. It reports that its own trained networks do not follow the reference: CIFAR-10 variance slopes are 0.32 to 0.43 against 1, and 0.168 and 0.276 of samples fall outside the memorisation test where the exact field puts none. Its results therefore say which interventions can change the support of the target as t → 1. They do not say how often trained text-to-image samplers copy. The Impact Statement hedges this correctly, apart from W10.

### S1: The exact target, its conditioning regimes and their exceptional sets are stated correctly
Eq. (3) gives the posterior-mean velocity of the coupling of a prior p with the atoms. Fact 4.1 and Section 3 separate two regimes correctly. Under hard conditioning the field is (a_i − x)/ε and is defined only at observed labels. Under label noise it is a Nadaraya-Watson reweighting that never ends off the atoms. The time convention, the singular endpoint and the null exceptional sets are explicit, including the hyperplane case of Example A.1, which passes through the source mean. I re-derived that case.
**Evidence Anchor**: equation: Eq. (3), Section 3, p. 4 — v_p and the posterior weights q_{p,j}

### S2: Table 1 puts classifier-free guidance as trained in practice in the right regime and says what does not apply to it
CFG trained with condition dropout on class or caption labels is hard conditioning (h = 0). The unconditional field has a uniform prior on all atoms, and a class label gives a prior supported on that class. Table 1 accordingly lists guidance with shared labels under Liu & Zuazua (2026) as ending at a class atom or a tie of class atoms, with the mass at ties left open. Section 1, Appendix A.1 and the Impact Statement state that the positive-prior reweighting results do not cover this regime. The paper also correctly classes the deployed negative prompt, which replaces the unconditional branch, as a two-field combination (Table 6).
**Evidence Anchor**: text: Section 1, p. 2 "is not the regime of classifier-free guidance trained with"

### S3: Composition is mapped onto the cited recipes and literature correctly
Eq. (11) is the equal-weight conjunction of Liu et al. (2022). Any equal-weight conjunction has this form, and its coefficients sum to one, so the velocity and noise-prediction forms agree. Du et al. (2023) is represented correctly: summed scores are not the scores of the noised product. The inference that the blends come from the score-sum conjunction and not from the product target is sound. A product of strictly positive priors on the atoms is again a strictly positive prior, so Theorem 5.1 sends its exact field to an atom.
**Evidence Anchor**: text: Section 2, p. 3 "conjunction, not to the product of experts it does not sample (Du et al., 2023)"

### S4: Version-pinned comparison with the closest convergence theorems
The numbering of both Liu & Zuazua papers differs between arXiv versions, and the manuscript pins the versions it cites. I checked Liu & Zuazua (2026, version 2) myself: Theorem 2.5 (finite atomic laws, any λ ≥ 0, every trajectory converges to a finite equilibrium set), Remark 2.7 and Section 7(iv), which leaves selection probabilities open. Apart from W1, W16 and W17 the descriptions in Appendix A.2, Appendix C.1 and Table 8 are accurate. The change of variables to the heat-flow ODE is correct.
**Evidence Anchor**: table: Table 8, App. C.1, p. 36 — rows for Liu & Zuazua (2025, Thm. 3.7), Liu & Zuazua (2026, Thm. 2.5) and Jiang & Ma (2026, Thms. 4.2–4.3)

### S5: Claims are confined to the regression target, and the gap to trained networks is reported
The paper states that a network with integrable Lipschitz bounds has no endpoint atoms (Proposition D.1). It reports negative learned-field results: standard MLPs miss the blend, and its CIFAR-10 networks do not follow the label-noise reference. It also declines to read reports on trained models as evidence about the exact field. This is the right epistemic stance for an analysis of the empirical optimum.
**Evidence Anchor**: text: Section 9, p. 8 "statements concern the regression target, not what a trained sampler returns"

### W1: Prior work is credited with fixed positive two-field mixtures that the cited deduction does not cover
Contribution 3 says that "mixtures and fixed two-field combinations" only reweight, and that this follows from Jiang & Ma (2026) with Liu & Zuazua (2026) "for two laws at fixed strength". It claims only arbitrary mixing measures and bounded-variation schedules as new. Appendix C.1 opens by saying the fixed-strength claim of Theorem 5.2(a) "can also be deduced".

The deduction in C.1, however, is stated only for 1 + w ≥ 1, and by swapping p and q it also covers c ≤ 0. It does not cover a fixed positive mixture c v_p + (1 − c) v_q with c in (0, 1), for example Theorem 5.1(e) with w in [−1, 0):
- The exponent in the Jiang & Ma density ratio becomes +c(1 − c) times the integrated squared score gap. Along characteristics near a tie this gap grows like 1/s.
- Hölder's inequality then gives Z_T ≤ 1, so no uniform bound on the guided density follows.
- Liu & Zuazua (version 2, Theorem 2.5(i)) give only convergence to an equilibrium, and their Section 7(iv) leaves reachability open.

So in the c in (0, 1) case only the paper's own Theorem 5.1 delivers the result. Two further points:
- Section 5.1 sends the reader for the "fixed-strength core" to Section 2, which points back to Section 1.
- Appendix A.2 and Table 8 restrict the deduction correctly to fixed w ≥ 0.

The error understates the paper's contribution. The fix is one clause: the prior-work route covers c outside (0, 1).
**Severity**: Minor
**Evidence Anchor**: text: Section 1, Contributions item 3, p. 2 "This follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2) for two laws at fixed strength"
**Confidence**: 4 — I checked the sign in the C.1 deduction and read Liu & Zuazua v2 Theorem 2.5 and Section 7 myself; I did not read Jiang & Ma.

### W2: The qualitative core of Theorem B.5 follows from Liu & Zuazua (2026, Theorem 2.5(i)) and is not credited
The reduction to Liu & Zuazua takes four steps:
- By eq. (5), the hard conjunction at identifying labels equals (1 + w) times the exact field of the point mass at z = Σ λ_k a_{i_k}, minus w times the unconditional field. That is a combination of two finite atomic laws with positive weights, at λ = 1 + w.
- After the change of variables in Appendix C.1, which holds for every weighted empirical law, this is exactly the hypothesis of Liu & Zuazua's Theorem 2.5: any λ ≥ 0, with unrelated supports allowed.
- Their equilibrium set reduces to the points x with (1 + w)z − x in w conv nn(x). By Theorem B.5(a) that set is the single point x*_w.
- Their theorem therefore already gives that every trajectory converges to x*_w, so the endpoint law is the point mass at x*_w from every source. At a two-atom tie this is the midpoint for every w ≥ 0, which is the first sentence of B.5(e).

Theorem B.5 cites no prior work. The C.1 paragraph listing hard-conditioning consequences of Liu & Zuazua leaves this case out, and Section 1 presents B.5 and B.7 as the "operative results". B.5 does add the proximal characterisation, a quantitative bound, and parts (c) and (d). The paper should credit Liu & Zuazua for the qualitative core.
**Severity**: Minor
**Evidence Anchor**: table: Table 1, Conjunction row, Hard identifying-labels cell, which cites only Thm. B.5
**Confidence**: 4 — I checked the hypotheses of Theorem 2.5 and the definition of the equilibrium set in Liu & Zuazua v2; the reduction is a two-line computation.

### W3: The hard-conditioning label-averaging blend of eq. (5) was derived by Dasgupta et al. (2026), whom the paper cites only for another section
Dasgupta et al. (version 3, Section 3.2, eqs. (32)–(41)) take a partition-of-unity basis that interpolates the training labels. They show that the minimiser is the weighted training mean minus the state, divided by 1 − t, and that every sample arrives at that weighted mean at t = 1. Their Section 3 introduction describes this as collapse to a single point that interpolates several training samples.

This is the identity of eq. (5). It also gives the Table 1 entries for label averaging and for fixed affine two-field combinations under identifying hard labels, because their step uses only the fact that the weights sum to one. The manuscript states this result in the Abstract and Conclusion without credit and cites Dasgupta et al. only for Section 3.3 (cell-conditioned flows). Dasgupta et al. also obtain the interpolating collapse in an overtrained network queried between training labels. That bears directly on the paper's open question of whether trained samplers reach blends.
**Severity**: Minor
**Evidence Anchor**: equation: Eq. (5), Section 5.1, p. 5 — the average of hard fields equals (z − x)/ε with z the weighted average of atoms, so every source ends at z
**Confidence**: 5 — I read Dasgupta et al. v3, Section 3.2.

### W4: Biroli & Mézard (2023) is cited three times for a result it does not contain
Section 1, Section 2 and Appendix A.2 cite Biroli & Mézard (2023) for the claim that the empirical minimiser memorises and that the exact flow returns training examples almost surely. That paper (J. Stat. Mech. 2023; arXiv:2306.03518v3) does not contain this claim. It studies a Gaussian model with a linear-regression score and the Curie-Weiss model with the population score, and its subjects are symmetry breaking and how many data are needed relative to dimension. It says nothing about the empirical score collapsing onto training points. The claim is carried by the co-cited Gao & Li (2024), Gu et al. (2025) and Bertrand et al. (2025); Biroli et al. (2024) is probably the intended reference.
**Severity**: Minor
**Evidence Anchor**: text: Section 2, p. 3 "The empirical minimiser memorises (Gu et al., 2025; Biroli & Mézard, 2023; Bertrand et al., 2025)"
**Confidence**: 4 — I read the abstract and searched the full text for memorisation, collapse and empirical-score statements.

### W5: Wan et al. (2025) are said to analyse the flow-matching ODE directly, but they use the same change of variables as Appendix C.1, which C.1 does not credit
Wan et al. (arXiv v4, Proposition 2.2) set x_σ = x_t/α_t with σ = β_t/α_t. They show it solves dx_σ/dσ = −σ times the score of the smoothed data law, and they state their results in σ precisely to be independent of the schedule. With α_t = t and β_t = 1 − t this is exactly the change of variables of C.1: y = x/t and ς = ε/t. So Wan et al. analyse the same heat-flow ODE that C.1 credits to Liu & Zuazua, not the flow-matching ODE directly, and C.1 presents this change of variables without a citation. No result depends on it.
**Severity**: Minor
**Evidence Anchor**: text: App. C.1, p. 34 "Wan et al. (2025) instead analyse"
**Confidence**: 5 — I read Wan et al. v4, Propositions 2.1 and 2.2.

### W6: Wu et al. (2024) is cited for a claim it does not make
Section 2 and Appendix A.2 cite Chidambaram et al. (2024) and Wu et al. (2024) for the claim that guidance does not sample the guided target law. Wu et al. prove something else, for Gaussian mixtures: guidance raises classification confidence and lowers differential entropy. They make no statement about the tilted law. The claim belongs to Chidambaram et al. and to Bradley & Nakkiran (2025, Theorem 2), which is already in the bibliography and states that neither the deterministic nor the stochastic CFG sampler produces the powered distribution.
**Severity**: Minor
**Evidence Anchor**: text: Section 2, p. 3 "Guidance does not sample the guided target law (Chidambaram et al., 2024; Wu et al., 2024)"
**Confidence**: 4 — I read the abstract of Wu et al. v1 and searched the full text; I checked Theorem 2 of Bradley & Nakkiran.

### W7: The predictor-corrector reading of Bradley & Nakkiran is stated without its restriction to stochastic sampling
Appendix A.2 says that, with exact denoisers, guidance acts as a predictor-corrector. Bradley & Nakkiran prove this only in the SDE limit and only for the stochastic CFG variant (Theorem 3). In their Section 5.2 they say they do not know how to extend it to the deterministic variant, which can behave very differently in theory. This manuscript analyses only the deterministic flow (Section 8). A reader would therefore wrongly carry the predictor-corrector reading over to the guided flows studied here.
**Severity**: Minor
**Evidence Anchor**: text: App. A.2, Guidance paragraph, p. 18 "With exact denoisers it acts as a"
**Confidence**: 5 — I read Theorem 3 and Section 5.2 of Bradley & Nakkiran v2.

### W8: Kim et al. (2026) is described as a report on trained models, but the cited version is a theory of guided reproduction by the exact predictor
The Impact Statement groups Kim et al. with Jain et al. as reports that guidance raises memorisation in trained models, and concludes that such reports "do not single out" the exact field. Appendix A.2 likewise says they "link it to memorisation in trained models".

The NeurIPS 2026 version (arXiv v2) is a theory paper:
- It assumes that both CFG branches make Bayes-optimal (posterior-mean) predictions, and it notes that a finite empirical set of training latents is admissible.
- It shows that the conditional prediction reproduces the paired training latent, and that guidance amplifies the latent's deviation from the data mean.

That is an analysis of the exact regression target under guidance, for discrete denoising steps and hard prompt conditioning. It is the nearest prior theory for Theorem 5.2(b) and for the hard identifying-label guidance cell of Table 1. It proves no almost-sure atomic endpoints and does not treat composition, so the paper's novelty stands. The positioning should nonetheless engage it rather than file it as evidence about trained models.
**Severity**: Minor
**Evidence Anchor**: text: Impact Statement, p. 9 "with reports that guidance raises memorisation in trained models (Jain et al., 2025; Kim et al., 2026)"
**Confidence**: 4 — I read the abstract and the Section 3 setup of v2; I did not read its proofs.

### W9: Recent, closely related analyses are not discussed
None of these pre-empts the positive-prior results; each bears on a specific statement of the paper.
- Pierret, Hertrich, Hurault & Delon (2026, arXiv:2605.07513) study the exact semi-discrete flow-matching field from a Gaussian to finitely many atoms. They show that the terminal assignment regions are homeomorphic to a ball, and that they can be non-convex with curved boundaries, unlike Laguerre cells. This is the basin geometry of the paper's single-field reference (Fact 4.1, Theorem 4.2, Figure 1(a), Example A.1). May postdate the manuscript.
- Jin, Shi & Gu (ICLR 2026, arXiv:2509.22007) analyse CFG for multimodal Gaussian-mixture conditionals. Their Theorem 3.3 gives a basin of the weaker mode that does not depend on the guidance weight: CFG does not redirect trajectories across basins. This is the nearest published analogue, outside finite data, of "guidance only reweights".
- Ventura, Achilli, Ambrogioni & Lucibello (NeurIPS 2026, arXiv:2602.00716) analyse CFG distortions with exact scores. They propose the schedule w(t) = w0 + ωt with w0 in [−1, 0), which is negative near the data end. That is exactly the class Section 8 lists as not covered. May postdate the manuscript.
- Skreta, Akhound-Sadegh et al. (ICML 2025, Feynman-Kac Correctors, arXiv:2503.02819) sample product-of-experts and geometric-average targets from pretrained scores. That is the principled sampler for the product target that, as A.2 says, the score-sum conjunction does not sample. A.2 credits only Du et al. (2023) here.
**Severity**: Minor
**Evidence Anchor**: absence: Section 2 and App. A.2 — expected discussion of exact semi-discrete flow-matching basins (Pierret et al. 2026), basin-level and exact-score analyses of classifier-free guidance (Jin et al. 2026, Ventura et al. 2026) and Feynman-Kac product-of-experts samplers (Skreta, Akhound-Sadegh et al. 2025); checked Section 2, App. A.2, App. C.1 with Table 8, Table 1 caption, Section 8 and the reference list
**Confidence**: 4 — I read the abstracts of all four and the cited theorem or section of Jin et al. and Ventura et al.

### W10: Applying the results to text-to-image studies relies on a transfer from the linear-interpolant velocity field that the paper does not state
Assumption 1(ii) fixes the linear interpolant, and every theorem is about its velocity field. Yet Appendix A.1 and the Impact Statement apply the results to Somepalli et al. (2023a) and Jain et al. (2025) and draw a conclusion about a reduction of the copy share in those studies. Those studies use Stable Diffusion models: variance-preserving latent diffusion with noise or v prediction.

The transfer is true for deterministic samplers, for two reasons:
- The exact probability-flow ODE of any Gaussian path, reparametrised by its noise-to-signal ratio, is the heat-flow ODE of C.1 (Wan et al., 2025, Propositions 2.1–2.2).
- Guidance and composition coefficients sum to one, so a combination is the same in noise, data, score or velocity form.

The paper states neither step, and it does not say whether those studies sampled deterministically. Its own restriction to the deterministic flow (Section 8) makes that necessary. One paragraph would close the gap.
**Severity**: Minor
**Evidence Anchor**: text: App. A.1, p. 16 "the exact-field result says that a reduction of the copy share does not come from the limiting regression target"
**Confidence**: 4 — this rests on the standard reparametrisation, which I checked in Wan et al.; I did not check the samplers used by Somepalli et al. and Jain et al.

### W11: The score-smoothing route misgroups Aithal et al. and leaves out the closed-form barycentre endpoints of Scarvelis et al.
Section 2 lists Aithal et al. (2024) as one of two closed-form routes off the training set. Their study is empirical, on trained networks. They attribute mode interpolation to the network's smooth approximation of the score, and they find none when the true score is used (their Section 4.3). Appendix A.2 describes them correctly.

Conversely, Scarvelis et al. (2025, Theorem 5.1) build a closed-form, training-free smoothed field whose samples converge to barycentres of tuples of training points. Those are closed-form off-atom endpoints, but the manuscript cites the paper only as a kernel reading. Relating them to the paper's blends would show that the sign rule depends on fixed priors and constant coefficients.
**Severity**: Minor
**Evidence Anchor**: text: Section 2, p. 3 "Two closed-form routes leave"
**Confidence**: 4 — I read Section 4.3 of Aithal et al. and Theorem 5.1 of Scarvelis et al.

### W12: The glossary limits blends to signed combinations, which contradicts the paper's own hard-conditioning results
The notation table defines a blend as occurring only under a signed combination of fields. Under hard conditioning, though, the paper's own unsigned two-field average sends every source to a weighted average of atoms (eq. (5), Table 1), and class-label averaging at w = 0 puts positive mass on a two-class tie (Theorem B.7(c)). The qualifier is true only with positive priors and should say so.
**Severity**: Minor
**Evidence Anchor**: text: Table 3, p. 14 "but of the exact field and only under a signed combination of fields"
**Confidence**: 5 — I compared the entry with eq. (5) and Theorems B.5 and B.7.

### W13: Appendix A.2 sets Vastola (2025) beside Bertrand et al. (2025) without saying that they disagree
A.2 lists Vastola among works in which trained denoisers generalise, then says Bertrand et al. show that in flow matching this departure is not caused by the stochasticity of the target. Vastola's mechanism is precisely that stochasticity. Bertrand et al. name Vastola as the view they challenge, and they report that the stochastic regime matters in low but not in high dimension. Read as it stands, the passage implies agreement where the two papers dispute the point.
**Severity**: Minor
**Evidence Anchor**: text: App. A.2, p. 17 "Vastola, 2025), and Bertrand et al. (2025) show"
**Confidence**: 4 — I read the introduction and Section 3 of Bertrand et al. v2.

### W14: The main text reports two memorisation criteria without citing or defining them
Section 7 reports two numbers:
- off-support fractions under a ratio test of nearest to second-nearest training image;
- copy shares under SSCD at cosine 0.5.

Pages 1 to 8 do not cite Yoon et al. (2023) for the ratio criterion or Pizzi et al. (2022) for SSCD, and do not spell out SSCD. Both are attributed only in Appendices A.1 and F.1. Both are standard instruments in the field, and the main text should name and cite them where the numbers appear.
**Severity**: Minor
**Evidence Anchor**: text: Section 7, p. 8 "of the samples outside a memorisation test" and "are SSCD copies of"
**Confidence**: 5 — I searched the main text for both citations and for a definition of SSCD.

### W15: Appendix A.2 implies that the exact-field version of anti-memorisation guidance falls under Theorem 5.2
Right after describing Chen et al. (2024), A.2 says that guidance combining two exact fields falls under Theorem 5.2. Their anti-memorisation guidance does not fit that description:
- It is switched on by an indicator that compares a state-dependent similarity with a threshold (their Eq. (10)).
- Its scales depend on that similarity (Eq. (13)).
- It uses the caption of the state's nearest neighbour (Eq. (16)).
- One of its terms is the gradient of the similarity rather than a model field (Eq. (17)).

Theorem 5.2 covers constant coefficients or time-only schedules, and the Table 1 caption lists state-dependent weights as not covered. The same paragraph excludes dynamic negative guidance for exactly this reason but gives this method no caveat.
**Severity**: Minor
**Evidence Anchor**: text: App. A.2, p. 18 "guidance that combines two exact fields falls under Theorem 5.2"
**Confidence**: 4 — I read Eqs. (10) to (17) of Chen et al.

### W16: Example A.1 credits Remark 2.7 of Liu & Zuazua (2026) with more than it states; the full example is in Liu & Zuazua (2025)
Remark 2.7 of Liu & Zuazua version 2 gives the one-dimensional field and shows only that the trajectory started at the midpoint stays there. It does not state the other two cases, nor that the exceptional set is exactly that point. The full planar example, with the two half-planes going to the two atoms and the axis going to the barycentre, is in Liu & Zuazua (2025, version 3, Remark 3.6 and Figure 3). The manuscript cites that paper only for Theorem 3.7. This is a matter of credit, not novelty: Example A.1 is not claimed as new.
**Severity**: Minor
**Evidence Anchor**: text: App. A.3, p. 21 "Remark 2.7 of Liu & Zuazua (2026) gives it in one dimension"
**Confidence**: 4 — I read Remark 2.7 of the 2026 paper and located Remark 3.6 and Figure 3 of the 2025 paper.

### W17: Table 8 credits the lower guidance bound of −1/2 to Theorem 3 of Azangulov et al.; it is in their Remark 4
Theorem 3 of Azangulov et al. (2026) assumes positive bounded guidance. The extension to guidance uniformly above −1/2 is their Remark 4. Appendix A.2 cites both correctly; only the Table 8 row label is wrong.
**Severity**: Minor
**Evidence Anchor**: table: Table 8, App. C.1, p. 36 — the row labelled Azangulov et al. (2026, Thm. 3), whose conclusion cell states the bound of −1/2
**Confidence**: 5 — I read Theorem 3 and Remark 4 of arXiv:2505.19367v2.

### Missing Key References
- Pierret, Hertrich, Hurault & Delon (2026), Tessellations of Semi-Discrete Flow Matching, arXiv:2605.07513. The basin geometry of the exact single field (W9). May postdate the manuscript.
- Jin, Shi & Gu (2026), Stage-wise Dynamics of Classifier-Free Guidance in Diffusion Models, ICLR 2026, arXiv:2509.22007. Guidance does not redirect trajectories across basins (W9).
- Ventura, Achilli, Ambrogioni & Lucibello (2026), Emergence of Distortions in High-Dimensional Guided Diffusion Models, NeurIPS 2026, arXiv:2602.00716. Exact-score CFG, and a schedule that is negative near the data end, which the paper does not cover (W9). May postdate the manuscript.
- Skreta, Akhound-Sadegh, Ohanesian, Bondesan, Aspuru-Guzik, Doucet, Brekelmans, Tong & Neklyudov (2025), Feynman-Kac Correctors in Diffusion: Annealing, Guidance, and Product of Experts, ICML 2025, arXiv:2503.02819. A sampler for the product target (W9).
- Sarkar (2026), Score Shocks: The Burgers Equation Structure of Diffusion Generative Models, arXiv:2604.07404. For two positive heat solutions, the score is a smooth background plus a tanh interface term set by the log-ratio. This is the single-field counterpart of the tie profile F(ζ) built from tanh terms in Theorem 5.3 and Proposition 5.5. May postdate the manuscript.
- Biccari, Huang, Liu & Zuazua (2026), Late-Time Dynamics of Flow Matching: Distance Geometry and Learning, arXiv:2611.27653. For one field, the source mass near Voronoi interfaces controls the late-time Wasserstein error. This bears on the mass that Sections 1 and 8 say remains near a tie at a positive cutoff. May postdate the manuscript.
- Deschenaux, Krawczuk, Chrysos & Cevher (2024), Going beyond Compositions, DDPMs Can Produce Zero-Shot Interpolations, ICML 2024, arXiv:2405.19201. Trained DDPMs guided towards two separated attribute classes at once produce intermediate samples. This is empirical context for the paper's open question of whether trained compositional samplers reach blends; their intermediates are not shown to be averages of training records.

### Later Work the Authors May Want to Note
None.

### Questions for Authors
1. Does Contribution 3 mean to credit prior work with fixed positive two-field mixtures with c in (0, 1)? If not, will you restrict that sentence and the opening of App. C.1 to c outside (0, 1)?
2. Will you credit Liu & Zuazua (2026, Theorem 2.5(i)) for the qualitative conclusion of Theorem B.5, and Dasgupta et al. (2026, Section 3.2) for eq. (5)?
3. For the text-to-image studies discussed in App. A.1 and the Impact Statement, can you state the transfer from the linear-interpolant velocity field to variance-preserving noise-prediction latent models, and say which samplers those studies used?
4. Should the glossary entry for a blend be restricted to positive priors, given eq. (5) and Theorem B.7(c)?

~~~yaml suggested-references
- title: 'Convergence of Singular Dynamics Driven by Mixed Logarithmic Heat Gradients'
  authors: ['Liu, K.', 'Zuazua, E.']
  year: '2026'
  doi: null
  arxiv_id: '2605.12231'
- title: 'A PDE Perspective on Generative Diffusion Models'
  authors: ['Liu, K.', 'Zuazua, E.']
  year: '2025'
  doi: null
  arxiv_id: '2511.05940'
- title: 'Analytic Distribution of Classifier-Free Guidance for Schedule Design'
  authors: ['Jiang, E.', 'Ma, Z.']
  year: '2026'
  doi: null
  arxiv_id: '2607.19725'
- title: 'Conditional flow matching for physics-constrained inverse problems with finite training data'
  authors: ['Dasgupta, A.', 'Fardisi, A.', 'Aminy, M.', 'Binder, B.', 'Shaddy, B.', 'Moazami, S.', 'Oberai, A.']
  year: '2026'
  doi: null
  arxiv_id: '2603.14135'
- title: 'Generative diffusion in very large dimensions'
  authors: ['Biroli, G.', 'Mézard, M.']
  year: '2023'
  doi: null
  arxiv_id: '2306.03518'
- title: 'Dynamical regimes of diffusion models'
  authors: ['Biroli, G.', 'Bonnaire, T.', 'de Bortoli, V.', 'Mézard, M.']
  year: '2024'
  doi: '10.1038/s41467-024-54281-3'
  arxiv_id: '2402.18491'
- title: 'Elucidating Flow Matching ODE Dynamics with Respect to Data Geometries and Denoisers'
  authors: ['Wan, Z.', 'Wang, Q.', 'Mishne, G.', 'Wang, Y.']
  year: '2025'
  doi: null
  arxiv_id: '2412.18730'
- title: 'Theoretical Insights for Diffusion Guidance: A Case Study for Gaussian Mixture Models'
  authors: ['Wu, Y.', 'Chen, M.', 'Li, Z.', 'Wang, M.', 'Wei, Y.']
  year: '2024'
  doi: null
  arxiv_id: '2403.01639'
- title: 'Classifier-Free Guidance is a Predictor-Corrector'
  authors: ['Bradley, A.', 'Nakkiran, P.']
  year: '2025'
  doi: null
  arxiv_id: '2408.09000'
- title: 'What does guidance do? A fine-grained analysis in a simple setting'
  authors: ['Chidambaram, M.', 'Gatmiry, K.', 'Chen, S.', 'Lee, H.', 'Lu, J.']
  year: '2024'
  doi: null
  arxiv_id: '2409.13074'
- title: 'How Diffusion Models Memorize'
  authors: ['Kim, J.', 'Kim, S.', 'Lee, J.-S.']
  year: '2026'
  doi: null
  arxiv_id: '2509.25705'
- title: 'Tessellations of Semi-Discrete Flow Matching'
  authors: ['Pierret, E.', 'Hertrich, J.', 'Hurault, S.', 'Delon, J.']
  year: '2026'
  doi: null
  arxiv_id: '2605.07513'
- title: 'Stage-wise Dynamics of Classifier-Free Guidance in Diffusion Models'
  authors: ['Jin, C.', 'Shi, Q.', 'Gu, Y.']
  year: '2026'
  doi: null
  arxiv_id: '2509.22007'
- title: 'Emergence of Distortions in High-Dimensional Guided Diffusion Models'
  authors: ['Ventura, E.', 'Achilli, B.', 'Ambrogioni, L.', 'Lucibello, C.']
  year: '2026'
  doi: null
  arxiv_id: '2602.00716'
- title: 'Feynman-Kac Correctors in Diffusion: Annealing, Guidance, and Product of Experts'
  authors: ['Skreta, M.', 'Akhound-Sadegh, T.', 'Ohanesian, V.', 'Bondesan, R.', 'Aspuru-Guzik, A.', 'Doucet, A.', 'Brekelmans, R.', 'Tong, A.', 'Neklyudov, K.']
  year: '2025'
  doi: null
  arxiv_id: '2503.02819'
- title: 'Score Shocks: The Burgers Equation Structure of Diffusion Generative Models'
  authors: ['Sarkar, K.']
  year: '2026'
  doi: null
  arxiv_id: '2604.07404'
- title: 'Late-Time Dynamics of Flow Matching: Distance Geometry and Learning'
  authors: ['Biccari, U.', 'Huang, J.', 'Liu, K.', 'Zuazua, E.']
  year: '2026'
  doi: null
  arxiv_id: '2611.27653'
- title: 'Going beyond Compositions, DDPMs Can Produce Zero-Shot Interpolations'
  authors: ['Deschenaux, J.', 'Krawczuk, I.', 'Chrysos, G.', 'Cevher, V.']
  year: '2024'
  doi: null
  arxiv_id: '2405.19201'
- title: 'Closed-form diffusion models'
  authors: ['Scarvelis, C.', 'Sáez de Ocáriz Borde, H.', 'Solomon, J.']
  year: '2025'
  doi: null
  arxiv_id: '2310.12395'
- title: 'Understanding hallucinations in diffusion models through mode interpolation'
  authors: ['Aithal, S. K.', 'Maini, P.', 'Lipton, Z. C.', 'Kolter, J. Z.']
  year: '2024'
  doi: null
  arxiv_id: '2406.09358'
- title: 'Generalization through variance: how noise shapes inductive biases in diffusion models'
  authors: ['Vastola, J. J.']
  year: '2025'
  doi: null
  arxiv_id: '2504.12532'
- title: 'On the closed-form of flow matching: Generalization does not arise from target stochasticity'
  authors: ['Bertrand, Q.', 'Gagneux, A.', 'Massias, M.', 'Emonet, R.']
  year: '2025'
  doi: null
  arxiv_id: '2506.03719'
- title: 'Diffusion probabilistic models generalize when they fail to memorize'
  authors: ['Yoon, T.', 'Choi, J. Y.', 'Kwon, S.', 'Ryu, E. K.']
  year: '2023'
  doi: null
  arxiv_id: null
- title: 'A self-supervised descriptor for image copy detection'
  authors: ['Pizzi, E.', 'Roy, S. D.', 'Ravindra, S. N.', 'Goyal, P.', 'Douze, M.']
  year: '2022'
  doi: null
  arxiv_id: '2202.10261'
- title: 'Towards memorization-free diffusion models'
  authors: ['Chen, C.', 'Liu, D.', 'Xu, C.']
  year: '2024'
  doi: null
  arxiv_id: '2404.00922'
- title: 'Adaptive diffusion guidance via stochastic optimal control'
  authors: ['Azangulov, I.', 'Potaptchik, P.', 'Li, Q.', 'Aamari, E.', 'Deligiannidis, G.', 'Rousseau, J.']
  year: '2026'
  doi: null
  arxiv_id: '2505.19367'
~~~
