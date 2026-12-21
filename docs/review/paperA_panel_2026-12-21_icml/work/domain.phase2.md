# Domain Review Report (Peer Reviewer 2), Phase 2

contract_role: domain
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "imprecise or incomplete attributions, missing citations to relevant but non-overlapping work"
rationale: The standard objects (exact CFM minimiser as a conditional mean, Nadaraya–Watson label weights, guided field, score-sum conjunction, noise-prediction CFG as an affine score combination) are defined correctly. The closest convergence results are represented faithfully: I checked them against the arXiv versions the paper cites. I also reproduced the five exact midpoint probabilities of Table 2 independently. No load-bearing technical claim or attribution is wrong, and no overlapping prior result undercuts a novelty claim. What remains is a few attribution and citation gaps: a comparative claim about the product and the AND operator that only the supplement supports (W2), missing non-overlapping references (W4), and exact-field and learned-field numerical statements that are inconsistent or cannot be checked in the submission (W3, W5). None of these changes a main conclusion.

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

### Reviewer Identity
Researcher in the theory and practice of diffusion and flow-matching models: memorisation versus generalisation of the empirical optimum, classifier-free guidance and compositional generation. Trains such models and designs controlled experiments on them.

### Overall Recommendation
Minor Revision (domain-accuracy standpoint; significance and venue fit are scored by the editor seat).

### Confidence Score
4 — core expertise in exact-score and flow-matching theory and guidance. I did not check the 55 appendix pages of proofs line by line. I did check the main sign rule, the threshold algebra and the Table 2 exact column.

Confidence is an uncertainty/scope disclosure only; it never changes consensus counts, severity, decision bearing, or arbitration.

### Calibration Status
`NOT_CALIBRATED`

### Criterion-Bound Judgements
No formal venue criteria were bound (criteria_binding_unavailable). The rows below use the sprint contract's D2 and the general standards named in the seat brief. They make no claim of conformance with formal ICML criteria.

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D2 domain_accuracy | sprint contract D2; my Phase 1 scoring plan | PARTLY_MEETS | see S1–S4, W2–W5 | Definitions, attributions and the closest-work comparisons are correct; several smaller attribution, citation and numerical-consistency gaps remain | Supplement not reviewed; proofs not checked line by line | yes: sets D2 to warn, not block |
| Literature integration | general standard (seat brief) | PARTLY_MEETS | see S1, W4 | Closest work is synthesised critically, with an explicit deduction in App. C.1; some foundational and adjacent works are missing | Search limited to arXiv keyword queries | no: repairable by adding citations |
| Originality / positioning | general standard (seat brief) | MEETS | see S1, S3 | The three-field blend, the sign rule and the threshold are not covered by the two-law convergence theorems; the paper credits the fixed-w atomicity to prior work | I found no overlapping prior result, but the search was not exhaustive | no |
| Significance & impact | general standard (seat brief) | PARTLY_MEETS | see W1 | The blend results live in a regime with no known deployment; the deployed shared-label regime has only local results | Scored by the editor seat under D6 | no for D2; informs D6 |
| Methodological rigor | general standard | NOT_ASSESSED | — | Methodology seat's remit | — | no |

### Summary Assessment
The paper studies the deterministic flow of the exact conditional flow-matching field for a finite training set. It asks which combinations of exact fields (label averaging, guidance, schedules, composition) move the endpoint off the training atoms. Under strictly positive priors on a common support, it proves three things. Positive mixtures, fixed two-field combinations and bounded nonnegative schedules of bounded variation keep the atoms almost surely. Leaving the atoms needs three or more fields with a subtracted one, which must be intermediate at a two-atom tie. The compositional conjunction blends two examples exactly above wc = 1/sinh²B.

From the domain standpoint the paper is accurate. The objects are the standard ones and are correctly defined. CFG on noise predictions is correctly identified with the same affine score combination. The positioning against Liu & Zuazua (2026), Jiang & Ma (2026), Azangulov et al. (2026) and Cao et al. (2026) matches those papers as I read them. The paper credits the fixed-w atomicity to them rather than claiming it. I reproduced the exact midpoint probabilities of Table 2 to three decimals.

The main domain limitation is reach. The blend phenomenon needs positive priors combined across records, which the paper itself says no known pipeline uses. Classifier-free guidance as trained (hard, shared labels) gets only local results, and trained networks miss the blends without an oracle input (W1). The smaller issues are attribution and citation gaps and two numerical statements that cannot be checked or reconciled in the submission. I recommend Minor Revision for the domain dimension.

### S1: Faithful, explicit positioning against the closest convergence theorems
Table 7 and App. C.1 set each closest result beside the paper's claims. I checked the cited arXiv versions:
- Liu & Zuazua (2026, v2): Theorem 2.5 gives convergence of every trajectory for two finite atomic laws at any λ ≥ 0. Corollary 3.7 restricts nested-support CFG endpoints to target atoms or target ties. Section 7(iv) leaves endpoint selection open. This is exactly as the paper states on pp. 3 and 30.
- Cao et al. (2026): Theorem 3.1 assumes disjoint convex compact supports with interior points. "Which excludes finite data" is correct.
- Azangulov et al. (2026): Theorem 3 is Girsanov-based, for the stochastic sampler, and Remark 4 allows w > −1/2 + ε. Table 7 states this correctly.

The paper also derives the fixed-w atomicity from Jiang & Ma with Liu & Zuazua (App. C.1) instead of claiming it as new. This is unusually careful credit assignment.
**Evidence Anchor**: table: Table 7, p. 31 — rows Liu & Zuazua (2026, Thm. 2.5) and Azangulov et al. (2026, Thm. 3, Rem. 4)

### S2: Standard objects defined correctly, including a distinction often blurred
- The exact field is the L² conditional mean (Fact A.1). Its label-noise form is a Nadaraya–Watson weighting over atoms (Thm. A.2).
- The change of variables y = x/t, ς = ε/t to the heat-flow probability-flow ODE is correct; I rederived dy/dς = −ς∇log p_ς.
- The identification of noise-prediction CFG with the same affine combination of scores is correct (App. C.1, p. 29).
- The paper insists that a mixture of prior-indexed fields is not the field of the mixed prior. This is the right distinction, and many informal discussions of label averaging and guidance miss it.

**Evidence Anchor**: text: §4.2.1, p. 4 "mixed prior, because the posterior weights are not linear in"

### S3: The sign rule and the threshold are correct and checkable
I verified the following:
- wc = 1/sinh²B follows from F′_w(0) = (1+w)sech²B − w, and wc ≈ 4e^{−2B} for large B.
- The matrix threshold of Thm. 4.4(d) is λ_max(D^{−1/2} C_av D^{−1/2}), and it reduces to 1/sinh²B for two atoms.
- The key inequality behind Prop. 4.5(a) holds: Σ c_k (m_k − m₋)(m_k − m₊) ≤ 0 when intermediate fields carry nonnegative coefficients, which gives F′ > 0.

Integrating the one-dimensional flow independently (LSODA plus a separatrix test, my own script), I obtained P₀ = 0.4059, 0.8783, 0.1824, 0.0694 and 0.2208 for (B, w/wc) = (1,2), (1,5), (2,2), (3,2), (3,5). These match the "exact" column of Table 2.

The classification of common recipes is accurate relative to their sources:
- negative prompt by substitution is a two-field rule (Theorem 4.2);
- Liu et al.'s negation has an unconditional base;
- Perp-Neg is projected and dynamic negative guidance is state- and time-dependent, so both are correctly excluded.

**Evidence Anchor**: equation: Proposition 4.5(a), p. 7 — F′(ζ⋆) = 1 − Σ_k c_k tanh²(ζ⋆ + B(p_k))

### S4: CFG as trained in practice is placed in the right regime and not over-claimed
Table 1 puts condition-dropout CFG on shared labels in the "Hard, shared labels" column, citing Liu & Zuazua for the class-atom-or-class-tie restriction. Section 1 explicitly says the positive-prior results do not say that such guidance only reweights. The Impact Statement repeats this for the Imagenette runs of Jain et al. (2025).
**Evidence Anchor**: text: §1, p. 1 "It is not the regime of classifier-free guidance trained"

### W1: The novel blend phenomenon is proven in a regime with no known deployment, and the deployed regime gets only local results
**Problem**: The paper's new results are the signed three-field blends, the sign rule, the threshold and the spectral test. All of them need strictly positive priors combined across records, i.e. Gaussian label noise on identifying labels plus averaging, guiding or composing those labels. The authors state that no known pipeline does this. Composition as deployed uses shared class or text labels with hard conditioning, and there only a local result (Thm. B.7) is available. Trained velocity networks miss the blends unless given an oracle input centred at the known tie (Table 2, §5.2). In practice the positive-prior part of the paper therefore mainly confirms that a field which already memorises keeps memorising. The surprising part, the blends, has no demonstrated counterpart in a deployed sampler.
**Evidence Anchor**: text: §6, p. 8 "These blends need strictly positive priors on labels combined across records"
**Why it matters**: The significance argument ("What the answer changes", p. 2; Impact Statement, p. 9) speaks to memorisation and privacy in guided and compositional sampling. The domain reader will ask what the results predict for Composable-Diffusion-style conjunctions of shared text or class labels. The paper answers only locally and with no global statement. The core mathematics survives, but the contribution to the field is narrower than the title ("Guidance and Composition") suggests.
**Suggestion**: The minimum remedy is rewriting. State the deployment gap in the abstract and in the "What the answer changes" paragraph as plainly as §6 does, and say there which results are local in the shared-label regime. A stronger, costlier remedy would extend Thm. B.7 toward a global statement for two-class conjunctions, or test a trained class-conditional compositional sampler on a small dataset with known ties. Either would connect the threshold to practice.
**Severity**: Major
**Confidence**: 4 — core expertise: guidance and composition in practice and exact-score theory

### W2: The comparison with the product of experts and the AND operator is supported only by the supplement
**Problem**: §2 contrasts the paper's blends with the product of the composed laws, "whose exact field ends on an atom", and places the blends "at the ties the AND operator seeks". The only support given is Appendix SA.2, which is not part of the submission, and nothing in the 67 pages states or proves either part. The first part plausibly follows in one line from the paper's own results: the product of two positive priors on a common finite support is again a positive prior, so Theorem A.2 or 4.1 applies. Under hard identifying labels, however, the product of two distinct one-atom laws is empty, so the statement needs its regime. The second part is a comparative claim about the dynamics of Skreta et al.'s state-dependent operator. The paper elsewhere says those dynamics are not covered (Impact Statement, p. 9).
**Evidence Anchor**: text: §2, p. 3 "not its product, whose exact field ends on an atom"
**Why it matters**: It is an attribution and positioning statement about the composition literature, and as written it cannot be verified from the submission.
**Suggestion**: Give the one-line argument for the product in the positive-prior regime and state that it does not apply under hard conditioning. Rephrase the AND-operator clause as an observation (both target equal-density points) rather than a result, or drop it.
**Severity**: Minor
**Confidence**: 4 — core expertise: compositional generation operators

### W3: The CIFAR-10 pair count disagrees between Figure 2(c) and §5.1, and the "uncertified" status is not shown where the figures are cited
**Problem**: The caption of Figure 2(c) shows "Four of the eight CIFAR-10 pairs of Appendix SF.2". §5.1 reports a positive midpoint fraction at 2wc "on twenty CIFAR-10 pairs (d = 3072, B = 1; Appendix SF.2)". Both point to the same appendix and the same B. The reader cannot tell whether there are eight pairs, twenty pairs, or two different pair sets. Only §5.1 calls the CIFAR-10 computation "an uncertified illustration". Neither the Figure 1(d) caption nor the Figure 2(c) caption says so, and both are prominent in the first six pages. The selection rule (lowest, middle two and highest fraction at 10wc) and "none below wc" agree with the displayed values (18%, 54%, 85%, 97%).
**Evidence Anchor**: figure: Figure 2(c) and caption, p. 6 — pair count eight, against twenty in §5.1, p. 8
**Why it matters**: These are the only high-dimensional exact-field illustrations in the main text. Readers will take them as evidence that the threshold carries to image data.
**Suggestion**: Reconcile the counts, or name both pair sets and how they were selected. Add "floating-point, uncertified" to both captions.
**Severity**: Minor
**Confidence**: 4 — read both passages and the rendered figure

### W4: Some relevant but non-overlapping prior work is not cited
**Problem**: The related-work section omits several strands of work:
- Early results that the empirical-optimum score reproduces training data: Pidstrigach (2022); Yi et al. (2023); Li et al. (2023).
- The "target stochasticity" account of generalisation (Vastola, 2025), which Bertrand et al. (2025), cited by the paper, directly argue against. It belongs in the paragraph listing routes off the training set.
- Gaussian-mixture theory of guidance (Wu et al., 2024), the standard companion of Chidambaram et al. (2024).
- Feynman–Kac correctors that sample the product of experts and guided targets (Skreta et al., 2025, "Feynman-Kac Correctors in Diffusion"). They are relevant to the sentence on which compositions do not sample the product.

None of these overlaps the paper's results.
**Evidence Anchor**: absence: §2 Related work, p. 3 — expected citations of early empirical-optimum memorisation results, the target-stochasticity generalisation account, GMM guidance theory and product-of-experts correctors; checked §1, §2, Table 3, Table 7, Appendix C.1 and References pp. 9–12
**Why it matters**: Without them the memorisation lineage looks younger than it is, and the composition paragraph is incomplete.
**Suggestion**: Add one clause each in §2.
**Severity**: Minor
**Confidence**: 4 — core expertise; existence and metadata of each work checked on arXiv

### W5: Some of the §5.2 statements about learned fields cannot be checked against Table 2
Card focus: whether the spreads in Table 2 support §5.2.

**Problem**: Three statements in §5.2 cannot be checked or reconciled with Table 2 as printed:
- Standard networks: §5.2 says the standard velocity MLPs "miss the blend at every guidance strength". Table 2 prints a nonzero standard-velocity fraction at B = 3: 0.049 ± 0.088 at 2wc and 0.051 ± 0.094 at 5wc. That is consistent with one seed of five landing near the midpoint. The text explains it as a w = 0 artefact (0.048 at w = 0), but only through Table S20, which is not in the submission.
- "Every guidance strength": Table 2 lists only 2wc and 5wc, plus 10wc on the triangle, so this part of the statement also rests on the supplement.
- Oracle-input data predictors: §5.2 says they "end within 0.029 of the exact fraction of the same sources in every seed at B ≤ 2". Table 2's exact column is the probability under π₀, not the fraction of the same 2048 sources, so the reader cannot check this per seed.

The means and spreads that are printed agree with the qualitative statements: for example, data with oracle 0.401 ± 0.006 against exact 0.406 at B = 1, and failure at B = 3.
**Evidence Anchor**: table: Table 2, p. 7 — row two atoms, B = 3, column velocity: 0.049 ± 0.088 (2wc), 0.051 ± 0.094 (5wc)
**Why it matters**: §5.2 carries the paper's scope result that trained networks do not reproduce the blends, and the Impact Statement relies on it.
**Suggestion**: Add the w = 0 control row and the exact fraction over the same 2048 sources to Table 2, or move those two claims to the appendix where the per-seed data are. The methodology seat may weigh the seed count.
**Severity**: Minor
**Confidence**: 3 — domain expertise in training such networks; the per-seed tables are not available to me

### Detailed Comments

#### Literature Review
- **Reference date**: unknown. The manuscript states no date for this version: p. 1 says only "Under review by the International Conference on Machine Learning (ICML)". Coverage date: 2026-12-21 (review date).
- **Coverage**: Strong on the closest exact-score convergence and guidance theory (Liu & Zuazua 2025, 2026; Jiang & Ma 2026; Azangulov et al. 2026; Cao et al. 2026; Wan et al. 2025; Baptista et al. 2025). Adequate on memorisation (Biroli et al. 2024; Gu et al. 2025; Bertrand et al. 2025; Kamb & Ganguli 2025; Niedoba et al. 2025). Thinner on early empirical-optimum results and on product-of-experts samplers (W4).
- **Integration quality**: Critical synthesis, not enumeration. App. C.1 derives what the prior results already imply before stating what is new.
- **Research gap argument**: Persuasive. The two-law theorems leave endpoint selection open (Liu & Zuazua 2026, §7(iv)), and the paper answers it for a defined class of interventions.

#### Theoretical Framework
- **Appropriateness**: The exact-field, deterministic-flow framework is the right one for a question about the regression target. The positive-prior restriction is what makes the endpoint law fully determined.
- **Application depth**: Deep. A single two-step template (finite kinetic energy, then volume expansion) is applied consistently, and the place where it fails (composition) is exactly where blends appear.
- **Alternative frameworks**: A stochastic-sampler analogue (Girsanov-type, as in Azangulov et al.) or a learned-score perturbation theory (Liu & Zuazua 2026, Prop. 3.1) would speak more directly to practice. The paper names both as out of scope.

#### Academic Argument Quality
- **Factual accuracy**: I found no factual errors in the main-text statements of prior results. The descriptions of Liu et al. (2022) conjunction and negation, Du et al. (2023), Bradley & Nakkiran (2025), Chidambaram et al. (2024), Kynkäänniemi et al. (2024), Ho et al. (2022) noise augmentation and Somepalli et al. (2023a) embedding noise are accurate.
- **Argument logic**: The scoping is careful throughout ("a limit t → 1 at fixed h", the non-uniformity in h, deterministic flow only). The gap between the exact field and trained networks is stated as a limitation, not hidden.
- **Terminology precision**: "Intervention" is used in a non-causal sense, and "blend" has a precise meaning; both are defined, and Table 3 maps them to standard usage. "Label averaging" and "conjunction" are used consistently.

#### Contribution to the Field
- **Incremental contribution**: Theoretical. The paper identifies, for the exact field, which signed combinations can charge off-atom points: three or more fields, with a subtracted intermediate one. It gives an exact, dataset-independent threshold at two-atom ties and a spectral test in any dimension. It also extends atomicity to arbitrary positive mixtures and to BV schedules with jumps.
- **Positioning**: Correct and explicit (S1).
- **Overclaiming**: Low in the body. The remaining risk is in the title and abstract framing relative to deployed composition (W1).

#### Missing Key References
- Pidstrigach, J. (2022). Score-Based Generative Models Detect Manifolds. NeurIPS 2022; arXiv:2206.01018. An early proof that the exact empirical score reproduces training points.
- Yi, M., Sun, J., Li, Z. (2023). On the Generalization of Diffusion Model. arXiv:2305.14712. The empirical optimum generates training data.
- Li, P., Li, Z., Zhang, H., Bian, J. (2023). On the Generalization Properties of Diffusion Models. arXiv:2311.01797. The empirical optimum and the generalisation gap.
- Vastola, J. J. (2025). Generalization through variance: how noise shapes inductive biases in diffusion models. arXiv:2504.12532. The target-stochasticity route that Bertrand et al. (2025) contest.
- Wu, Y., Chen, M., Li, Z., Wang, M., Wei, Y. (2024). Theoretical Insights for Diffusion Guidance: A Case Study for Gaussian Mixture Models. arXiv:2403.01639. Guidance theory.
- Skreta, M., Akhound-Sadegh, T., Ohanesian, V., Bondesan, R., Aspuru-Guzik, A., Doucet, A. (2025). Feynman-Kac Correctors in Diffusion: Annealing, Guidance, and Product of Experts. arXiv:2503.02819. Samplers that do target the product.

#### Later Work the Authors May Want to Note
- None.

### Questions for Authors
1. Is the CIFAR-10 computation of §5.1 (twenty pairs) a different pair set from the eight pairs of Figure 2(c)? How were the pairs chosen, and was nn(z) = {a, b} checked against the full training set for each?
2. For a two-class conjunction under hard, shared labels, do you expect Thm. B.7(c)'s local positive probability to be global, i.e. is every source outside the tie basins sent to a class atom? Is there a counterexample?
3. In the product-of-experts comparison (§2), which regime is meant: positive priors only, or also hard labels? What exactly does Appendix SA.2 prove about the AND operator?
4. Is there any deployed or plausible pipeline (for example, noise-augmented cascaded super-resolution composed across two low-resolution inputs) in which the positive-prior blend regime arises?

### Minor Issues
- Jiang & Ma (2026) was revised to version 3 on 9 December 2026 under a new title ("Distribution-Guided Classifier-Free Guidance"). The bibliography pins version 2, but the main text (p. 2, p. 3) cites "Theorem 4.2" without a version. Please add the version there, or check the theorem and equation numbers against version 3.
- Table 7: Cao et al. (2026) is discussed in App. C.1 but has no row in the table, although §2 cites it next to the table's entries.
- §4.3: "Small regression loss is known to control the endpoint under a Lipschitz bound (Benton et al., 2024, Theorem 1)". Benton et al. bound a Wasserstein distance, so say "in W₂".

~~~yaml suggested-references
- title: "Score-Based Generative Models Detect Manifolds"
  authors: ["Pidstrigach, J."]
  year: "2022"
  doi: null
  arxiv_id: "2206.01018"
- title: "On the Generalization of Diffusion Model"
  authors: ["Yi, M.", "Sun, J.", "Li, Z."]
  year: "2023"
  doi: null
  arxiv_id: "2305.14712"
- title: "On the Generalization Properties of Diffusion Models"
  authors: ["Li, P.", "Li, Z.", "Zhang, H.", "Bian, J."]
  year: "2023"
  doi: null
  arxiv_id: "2311.01797"
- title: "Generalization through variance: how noise shapes inductive biases in diffusion models"
  authors: ["Vastola, J. J."]
  year: "2025"
  doi: null
  arxiv_id: "2504.12532"
- title: "Theoretical Insights for Diffusion Guidance: A Case Study for Gaussian Mixture Models"
  authors: ["Wu, Y.", "Chen, M.", "Li, Z.", "Wang, M.", "Wei, Y."]
  year: "2024"
  doi: null
  arxiv_id: "2403.01639"
- title: "Feynman-Kac Correctors in Diffusion: Annealing, Guidance, and Product of Experts"
  authors: ["Skreta, M.", "Akhound-Sadegh, T.", "Ohanesian, V.", "Bondesan, R.", "Aspuru-Guzik, A.", "Doucet, A."]
  year: "2025"
  doi: null
  arxiv_id: "2503.02819"
- title: "Convergence of Singular Dynamics Driven by Mixed Logarithmic Heat Gradients"
  authors: ["Liu, K.", "Zuazua, E."]
  year: "2026"
  doi: null
  arxiv_id: "2605.12231"
- title: "A PDE Perspective on Generative Diffusion Models"
  authors: ["Liu, K.", "Zuazua, E."]
  year: "2025"
  doi: null
  arxiv_id: "2511.05940"
- title: "Distribution-Guided Classifier-Free Guidance"
  authors: ["Jiang, E.", "Ma, Z."]
  year: "2026"
  doi: null
  arxiv_id: "2607.19725"
- title: "On the Robustness of Distribution Support under Diffusion Guidance"
  authors: ["Cao, R.", "Wu, Y.", "Chandramoorthy, N."]
  year: "2026"
  doi: null
  arxiv_id: "2605.07220"
- title: "Adaptive Diffusion Guidance via Stochastic Optimal Control"
  authors: ["Azangulov, I.", "Potaptchik, P.", "Li, Q.", "Aamari, E.", "Deligiannidis, G.", "Rousseau, J."]
  year: "2026"
  doi: null
  arxiv_id: "2505.19367"
- title: "Elucidating Flow Matching ODE Dynamics with Respect to Data Geometries and Denoisers"
  authors: ["Wan, Z.", "Wang, Q.", "Mishne, G.", "Wang, Y."]
  year: "2025"
  doi: null
  arxiv_id: "2412.18730"
- title: "Memorization and Regularization in Generative Diffusion Models"
  authors: ["Baptista, R.", "Dasgupta, A.", "Kovachki, N. B.", "Oberai, A.", "Stuart, A. M."]
  year: "2025"
  doi: null
  arxiv_id: "2501.15785"
~~~
