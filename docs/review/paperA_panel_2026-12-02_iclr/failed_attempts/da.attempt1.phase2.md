contract_role: da

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "scope qualifiers are inconsistent between abstract, main text and appendix, while the central thesis still follows"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Calibration Status

`NOT_CALIBRATED`

No criteria binding was resolved for this panel (`criteria_binding_unavailable` in Phase 1). The judgements below rest on the contract's D3 description and the Devil's Advocate challenge dimensions only. They make no claim about conformance with formal ICLR criteria.

### Criterion-Bound Judgements

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D3 logic chain from assumptions to theorems | contract D3; DA challenge 4 | MEETS | equation: Prop. 5.5(a), F'(ζ*) = 1 - sum c_k tanh^2 | Every derivation I spot-checked holds. The threshold algebra F'(0) = (1+w) sech^2 B - w < 0 iff w > 1/sinh^2 B is correct. A random search over about 94,000 profiles (2 to 5 priors, inner coefficients nonnegative) found no profile with F' < 0. | I did not check the roughly 50 pages of appendix proofs line by line. | no; no defect found |
| D3 match between claim scope and evidence scope | contract D3; DA challenge 5 | PARTLY_MEETS | text: Abstract and §5.5 (M3); §9 vs Table 6 (M4) | The headline threshold is stated more generally than it is proved. One practical takeaway contradicts the paper's own Table 6. | Both can be fixed by rewording. | yes; warn |
| D3 robustness to the strongest counter-argument | contract D3; DA challenges 1 and 8 | PARTLY_MEETS | text: §8 Limitations (M2); Broader Impact (M1) | The dichotomy holds in the limit t → 1. Its practical meaning is weak at finite cutoff and for trained networks. | The finite-cutoff estimate is my own heuristic. | yes; contributes to warn |
| D3 internal consistency of numerical claims | contract D3; DA challenge 2 | PARTLY_MEETS | text: §7 vs Figure 6 caption (m1) | The main text drops a qualifier that the appendix keeps. | Minor. | no |

### Acknowledged strengths

The theorems are stated precisely and the scope is disclosed honestly in many places. The abstract names the positive-prior condition. §8 says that "only reweight" is a statement about the limit t → 1. Section 7 and A.4 report negative learned-network results and do not hide them. Novelty relative to Jiang & Ma and Liu & Zuazua is credited explicitly. I found no algebraic error in the parts I checked: the threshold wc = 1/sinh^2 B, the slope identity in Prop. 5.5(a), and the sign rule.

### Strongest Counter-Argument

The paper asks which practical interventions keep a conditional flow on its training set. It then answers a different question: where the exact empirical minimiser ends in the limit t → 1. Neither object matches how the samplers it studies are actually run.

First, the paper's own Prop. D.1 shows that any network with integrable Lipschitz bounds has an atomless endpoint law. Such a network puts no mass on a training atom and no mass on a blend. So the central quantity of every theorem, Pr(X1 = z) > 0, cannot be the right observable for any trained sampler. The experiments agree: trained networks follow neither the label-noise reference at image scale nor the blend basin unless the tie location is supplied as an input feature.

Second, even for the exact field the dichotomy depends on limit order. With two confident conditions (large B), averaging two label-noised fields keeps a source of offset x0 near the midpoint until ε is of order abs(x0)/B. At any fixed sampler cutoff, a two-field average therefore looks like a blend for a fraction of sources that grows with B. That is the regime the paper calls "positivity is essential", where only three fields are supposed to blend. The paper concedes it gives "no bound on that mass uniform in h".

Third, the blends are midpoints of two training records. The paper itself notes that anyone holding one record recovers the other. So "leaving the training set" changes no privacy conclusion.

A sceptic would conclude that the paper rigorously characterises a limit object with little purchase on the replication question that motivates it. On that reading, the three-field result is the h > 0 continuation of the trivial h = 0 average blend of eq. (11).

### Ignored Alternative Explanations/Paths

1. Guidance as re-sharpening (a more parsimonious reading of Thm. 5.3). Subtracting the intermediate unconditional field restores, near the tie, the steep restricted mean that hard conditioning has. The conjunction blend may then be the h > 0 continuation of the h = 0 average blend in eq. (11). The paper's remark that wc → 0 as B grows fits this reading. On it, the "three fields" mechanism is less a new phenomenon than a statement that guidance undoes label smoothing at the tie. The paper should say why its framing adds insight beyond this.
2. A finite-cutoff analysis instead of t → 1. The question the paper poses is practical: does a deployed sampler return a training record? A bound on the mass within δ of a non-atom candidate at cutoff ε, as a function of B, h and w, would answer it more directly than almost-sure limits. The paper explicitly declines to give this bound.
3. Three-field negative prompting as a second practical blend route. This is the paper's own Table 6 row for a milder negative prompt. It receives one numerical configuration and no threshold analysis, although it is a common practical recipe.

### Missing Stakeholder Perspectives

- Practitioners who use hard-label class-conditional guidance, with many training examples per class. Their supports differ between the conditional and unconditional fields, so no theorem covers them.
- Privacy auditors who need finite-resolution criteria, meaning within δ at cutoff ε, rather than almost-sure support statements.

### Unexamined Premise

The positive-prior regime, which hosts every positive result, is produced by a specific smoothing device: Gaussian label noise with every training label distinct (Assumption 1(iii)). The paper treats this Nadaraya–Watson kernel weighting over labels as the model of how a conditional sampler generalises across labels. Trained networks do not follow it at image scale, by the paper's own CIFAR-10 slopes of 0.32 to 0.43 against 1. The dichotomy "two fields reweight, three can blend" may therefore be a property of the kernel-smoothed reference rather than of conditional flow samplers in general.

### Minor Issues

- m1 (overgeneralisation in the main text). §7 states that data predictors follow the exact probabilities "in every seed". The Figure 6 caption reports a B = 3 seed that misses, and the main text drops the B ∈ {1,2} qualifier that A.4 keeps. Evidence Anchor: text: §7 l.420 "data predictors follow the exact probabilities"; Fig. 6 caption l.1208 "At B = 3, outside the figure, one seed of (d) misses". Confidence: 5 (direct text comparison).
- m2 (selection of the stress-test regime). The paired exact-field stress test uses only h ∈ {0.3, 1}, where B is modest. That is the regime in which finite-cutoff near-blends of two-field averages are smallest (see M2). The only small-h checks start sources at offsets up to 1e-2 and are not reported as mass at a cutoff. Evidence Anchor: table: Table 13, row "bandwidths; arms" (h ∈ {0.3, 1}). Confidence: 3 (inference from table settings).
- m3 (incremental novelty of Contribution 3 and Prop. D.1). At fixed strength the two-field result follows from prior work. What is new is mixing measures and bounded-variation schedules. Prop. D.1 is close to the standard fact that a Lipschitz flow maps absolutely continuous laws to absolutely continuous laws, yet it is listed as a contribution. Evidence Anchor: text: §2 l.112 "New here are arbitrary mixtures, schedules of". Confidence: 3 (theory reader; prior-work comparison as stated by the authors).
- m4 (the main text does not carry Contribution 2 alone). The sign-rule contribution and its practical recipes point to Table 6 and Figure 5, which are both in the appendix. Section 7 is about 14 lines that rest on appendix tables. Evidence Anchor: text: §1 l.47 "which a negative prompt against the other atom lacks (Prop. 5.5, Table 6)". Confidence: 4 (layout check).
- m5 (title scope). The title and opening frame "conditional flows" in general. Every positive-prior theorem needs a common strictly positive support, and hard-label guidance with multi-example classes is not covered. The abstract and §8 disclose this; the title does not. Evidence Anchor: text: §8 l.426 "The results need strictly positive priors on a common support". Confidence: 4 (direct text).
- m6 (CIFAR-10 evidence is a constructed configuration). The d = 3072 blend counts come from a two-atom handoff approximation of the 2000-atom field. They also use a per-pair bandwidth tuned so that B = 1, and pairs chosen among mutual nearest neighbours. This is a consistency check of Thm. 5.4, not evidence about a deployed sampler. The main text's "eight selected and twelve random CIFAR-10 pairs" does not say this. Evidence Anchor: text: App. F.2 "we approximate the remaining field by the two-atom field". Confidence: 4 (protocol text).

### Observations (Non-Defects)

- At fixed moderate guidance the exact conjunction blends heavily for confident conditions: Table 15 reports 0.891 at B = 2 and 0.987 at B = 3 for w = 1. The paper could state this more prominently, because it is its strongest exact-field result.
- The quadratic and random-search checks of Prop. 5.5 numerically confirm a theorem that is already proved. They add little evidential weight beyond implementation sanity.

#### CRITICAL

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|

#### MAJOR

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| M1 | So-what / logic chain (motivation to result) | The motivation is that deployed models replicate data. Every result concerns the exact field in the limit t to 1. The paper's own Prop. D.1 shows that Lipschitz networks have atomless endpoint laws, so neither "on the training set" nor "positive mass at a blend" can hold for them. Trained networks follow neither reference: CIFAR-10 slopes are 0.32 to 0.43 against 1, and blends appear only with the tie-centred input. The paper never connects its theorems to a finite-resolution observable of a trained sampler, so the practical question posed in the introduction is not answered. Exact-field theory is a legitimate object, so the core survives, but the significance argument needs a bridge or substantial reframing. | text: Broader Impact l.464 "for trained image models, which do not follow the reference in our experiments" | 4 (theory and memorisation reader; based on the paper's own statements) | Exact empirical-minimiser theory is accepted at ICLR, NeurIPS and ICML when it explains or predicts trained-model behaviour (e.g. Kamb & Ganguli 2025; Bertrand et al. 2025, both cited by the paper) | This paper's experiments show that trained models do not follow its reference, so the explanatory link those works supply is missing here |
| M2 | Logic chain / ignored alternative (limit order) | The dichotomy (positivity is essential; two fields only reweight; three can blend) holds only as t to 1. Reviewer's heuristic from (19) and (21), not checked against the paper's code: with label averaging at w = 0 and restricted log-odds of plus and minus B, the averaged restricted mean is near 0 for abs(ζ) < B. A source of axis offset x0 therefore stays within O(ε) of the midpoint until ε is about abs(x0)/B, giving near-midpoint mass of order B times the cutoff. B = u0 ℓ / h^2 grows like 1/h^2, so for confident conditions a two-field average looks like a blend at practical cutoffs. That blurs the main distinction the paper draws between two and three fields. The paper acknowledges the gap but does not quantify it, and Figure 8(b) shows sources still at the tie at the cutoff for h = 0.05 and 0.2. | text: §8 l.429 "can lie near a blend, and we give no bound on that mass uniform in h" | 3 (own scaling argument; not numerically verified) | | |
| M3 | Overgeneralisation (headline scope) | The abstract and Contribution 1 state that the conjunction blends "exactly above an explicit threshold". Thm. 5.3 proves this only for d = k = 1, a two-atom dataset and a symmetric averaging measure. Prop. 5.5(c) and Thm. 5.4(d) need symmetric log-odds of plus and minus B, or a common equilibrium of the averaged and unconditional means. For a general conjunction (unequal confidences, N > 2) the paper gives only an open-set persistence result (Thm. 5.3(c)) and a necessary sign rule, with no explicit threshold. §5.5 qualifies this as the symmetric case; the abstract and introduction do not. | text: Abstract l.15 "to the midpoint of two training examples exactly above an explicit threshold"; §5.5 l.364 "For the symmetric two-atom conjunction with log-odds" | 4 (direct comparison of statements and hypotheses) | | |
| M4 | Internal contradiction (practical takeaway) | §1 and §9 state that with positive priors only the score-sum conjunction returns blends. The paper's own Table 6 lists a three-field negative-prompt recipe (positive prompt, milder negative prompt, unconditional base) that can blend. Figure 5 reports midpoint probability 0.316 for it. The practical message about which deployed recipes can blend is therefore contradicted by the paper's own evidence. This second route gets one numerical configuration and no threshold, even though three-field negative prompting is a common recipe. The thesis about signed three-field combinations survives, but the practical conclusions need rewriting and the recipe needs analysis. | text: §9 l.452 "only the score-sum conjunction returns blends"; Table 6 l.1055 "can blend (Section 7)" | 4 (direct text comparison) | | |
