# Domain Review Report (Peer Reviewer 2)

contract_role: domain
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "a closely related paper missing or credited imprecisely (scope, assumptions, year or venue) without changing what the contribution is"

Basis: twelve Minor findings (W1–W12): credit and scope imprecisions of this kind (W1–W6, W8, W9, W12), statements about practice phrased more broadly than shown (W7, W11) and one terminology point (W10). The closed forms, limits and parametrisation identities I checked are correct, and no published result I examined establishes or directly implies a headline claim, so no block trigger applies.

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
Researcher in the theory and practice of diffusion and flow-matching models, working on memorisation versus generalisation of the empirical optimum and on classifier-free guidance and compositional generation; trains such models and designs controlled experiments on them.

### Overall Recommendation
Minor Revision

### Confidence Score
4

Confidence is an uncertainty/scope disclosure only; it never changes consensus counts, severity, decision bearing, or arbitration. I checked the domain statements, the cited results that carry the positioning, and the closed forms; I did not check the appendix proofs line by line.

### Calibration Status
`NOT_CALIBRATED`

### Criterion-Bound Judgements
No formal venue criteria were bound for this panel. The rows below use the panel contract's D2 dimension and the items of my Phase 1 plan as their source; they claim no conformance with any venue's criteria.

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| L1: exact minimiser, closed forms, limits, parametrisations | Panel contract D2; Phase 1 plan item L1 | MEETS | equation: Eq. (5), p.5; equation: Eq. (7), p.5 | Nadaraya–Watson form, hard field, identity (5), threshold (7) and the velocity–score and VP translations are correct; (7) reproduced numerically | appendix proofs not checked line by line | yes: the results rest on these forms |
| L2: credit to prior results | Panel contract D2; Phase 1 plan item L2 | PARTLY_MEETS | table: Table 8, p.37; table: Table 1, p.3 | version-pinned and mostly accurate, but see W1, W3, W4, W5, W8, W9, W12 | relevant sections of six cited works read here; others judged from the paper's own account | no: fixable by citation and rewording |
| L3: classifier-free guidance as practised | Panel contract D2; Phase 1 plan item L3 | PARTLY_MEETS | table: Table 1, p.3 (last column) | trained CFG placed in the shared-label regime and the guided-target caveat stated; deployed negative-prompt recipe (W7) and fixed latent codes (W11) left implicit | sampling code of the cited pipelines not inspected | no |
| L4: compositional generation | Panel contract D2; Phase 1 plan item L4 | PARTLY_MEETS | equation: Eq. (11), p.6 | score sum versus product of experts correct in A.2; §2 grouping and qualifier (W6); Bradley et al. understated (W4); LogDiff missing (W8) | none identified | no |
| L5: terminology | Panel contract D2; Phase 1 plan item L5 | PARTLY_MEETS | table: Table 3, p.14 | guidance convention (scale 1 + w) and blend are defined; conditional clashes with flow-matching usage (W10) | judgement about reader expectations | no |
| L6: claims about trained models | Panel contract D2; Phase 1 plan item L6 | MEETS | table: Table 2, p.8 | abstract, introduction, conclusion and Impact Statement stay within the §7 evidence; Tables 20–21 agree with §7 | d ≤ 2, five seeds, two MLP types | no |

### Summary Assessment
The paper asks which sampling-time interventions move the endpoints of the deterministic flow of the exact label-conditional flow-matching minimiser off a finite training set, in three regimes: label noise on identifying labels (positive priors), hard identifying labels and hard shared labels. Its domain content is sound where I checked it. The Nadaraya–Watson form of the minimiser, identity (5), the translation of classifier-free guidance and of variance-preserving latent paths into the same score combinations, and the threshold w_c = 1/sinh²B are correct; I reproduced the threshold numerically. The paper keeps the exact field apart from trained networks with unusual care, places classifier-free guidance as trained in the shared-label regime and claims little there, and pins the versions of the convergence results it builds on. My concerns are positioning and precision. The fixed-strength part of Theorem 5.2(b) already follows from Liu & Zuazua (2026, Corollary 3.7), which the main text does not say; "with jumps" is not a novelty margin; the hard-label columns of Table 1 understate Theorem B.7 and identity (5); the composition passages mis-group Garipov et al., omit a positive-prior qualifier and understate Bradley et al. (2025, Theorem 5.3); prior evidence that guidance concentrates mass (Jiang & Ma, Section 6.1; Chidambaram et al., Theorem 1) is uncredited; LogDiff and Signed Rectified Flow are missing. None of this changes the contribution: the sign rule, the exact conjunction threshold, the spectral test and the negative-prompt interval stand against every prior work I examined. I recommend minor revision.

### Strengths
Each strength below carries its own evidence anchor.

### S1: Score-sum conjunction kept apart from the product of experts
**Evidence Anchor**: text: App. A.2, Composition paragraph, p.19 "our blends belong to the score-sum conjunction, not to the product, and arise because the conjunction does not sample its"

The appendix states correctly that summed conditional scores are not the scores of the noised product (Du et al., 2023), that over strictly positive priors the product target is again a positive prior whose exact field ends on an atom, and that corrective Feynman–Kac and SMC samplers (Skreta et al., 2025a) target the product. I checked the product-of-priors step. It locates the blends in the uncorrected score sum, which is the distinction a composition specialist needs, and the AND operator of Skreta et al. (2025b) is correctly set aside as state-dependent.

### S2: The guided-target caveat and the guidance translation are handled correctly
**Evidence Anchor**: text: §2, Guidance and composition, p.3 "the guided target law (Chidambaram et al., 2024; Bradley"

The paper never claims that guidance samples the tilted law. App. C.1 maps classifier-free guidance on noise predictions to the same combination of scores (coefficients 1 + w and −w sum to one) and the variance-preserving probability-flow ODE to the heat-flow ODE. I checked both maps (v = x/t + (ε/t)s; y = x/α_t gives dy/dς = −ς∇log p_ς): combinations whose coefficients sum to one carry over unchanged, and those are the only ones the paper uses.

### S3: Classifier-free guidance as trained is placed in the right regime
**Evidence Anchor**: text: §1, p.2 "on shared class or text labels, and our results do not say"

Table 1 separates the three regimes, and §1 says plainly that guidance trained with condition dropout on shared class or text labels is the third one, where the paper has only local results and does not claim that guidance merely reweights. This is the correct placement of guidance as practised, and A.1 keeps each arm of Somepalli et al. (2023a) and Jain et al. (2025) in its regime.

### S4: The two-atom threshold is exact and checks out
**Evidence Anchor**: equation: Eq. (7), §5.3, p.5

w_c = 1/sinh²B follows from F′_w(0) = (1 + w)sech²B − w, with B = u₀ℓ/h² from the Gaussian label kernel. I integrated the one-dimensional composite flow at B = 1 on CPU down to ε ≈ 10⁻³: sources near the midpoint end at ±1 for w = 0.5w_c and 0.9w_c and at the midpoint for w = 1.1w_c and 2w_c, as Theorem 5.3 states. Corollary 5.6, which carries the threshold to any training set, is a clean statement that others can test.

### S5: Exact-field results are kept apart from trained networks
**Evidence Anchor**: text: Abstract, p.1 "Our standard velocity networks (d ≤ 2) miss"

The abstract, §1, §7 and the Impact Statement all say that standard velocity networks miss the blends. §7 adds that data predictors given the oracle input asinh(tx/ε²), centred at the known tie, match the exact midpoint fraction in every seed at B ≤ 2 and on the triangle except one seed, but not at B = 3. Table 2 and the per-seed Tables 20–21 agree with these statements; I checked the B = 3 rows and the triangle rows. The Lipschitz scaling of §6 (order ε⁻² for a data predictor, ε⁻³ for a velocity) is the right explanation of why regular networks miss the blends.

### S6: Prior convergence results are pinned and conceded where they apply
**Evidence Anchor**: table: Table 8, p.37

The versions of Liu & Zuazua and Jiang & Ma are pinned, Table 8 sets each prior result beside the paper's, and App. C.1 deduces fixed-strength atomicity from Jiang & Ma with Liu & Zuazua and states the range 0 < w₊ < 1 where that deduction fails. This is more candid positioning than is usual, and it makes the remaining credit points below easy to fix.

### Weaknesses
All twelve are Minor: each can be fixed with a citation, a qualifier or a rewritten sentence, and none changes a theorem.

### W1: The fixed-strength part of Theorem 5.2(b) is prior work, but the main text does not say so
**Problem**: Under hard conditioning at an identifying label, guidance at fixed w > 0 combines the field of the one-atom law at a_i with that of the empirical law, whose support contains a_i. After the change of variables of App. C.1, Liu & Zuazua (2026, Theorem 2.5 and Corollary 3.7) already send every trajectory to a_i. The paper concedes this in App. C.1 (p.37) and, for the rate, on p.22. The main-text Theorem 5.2(b), the Table 1 cell "the identified atom (Thm. 5.2(b, b′))" and the A.2 sentence on Theorem 5.2(b) carry no credit, although the conjunction cell of the same column credits Liu & Zuazua. §2 credits Liu & Zuazua with Jiang & Ma only for almost-everywhere atomicity at fixed w, and §2 and "What the answer changes" say that Liu & Zuazua leave open which limits are reached; in this nested-support case their Corollary 3.7 does decide it.
**Evidence Anchor**: text: §5.2, Theorem 5.2(b), p.5 "guidance with a fixed w ≥ 0 sends every initial point to ai"
**Why it matters**: A reader of the main text will credit this paper with a collapse result that the closest prior work proves, and will not see what is new: the explicit bound and part (b′) with growing schedules.
**Suggestion**: After Theorem 5.2 add "for fixed w > 0, (b) also follows from Liu & Zuazua (2026, Theorem 2.5 and Corollary 3.7; App. C.1); new are the explicit bound and (b′)". Add the same credit to the Table 1 cell and to A.2, and qualify "leave open which limits are reached" in §1 and §2.
**Severity**: Minor
**Confidence**: 5 — the concession is in the paper's own App. C.1, p.37.

### W2: Two shared-label cells of Table 1 understate what Theorem B.7 already shows
**Problem**: In the column for hard shared labels, the mixture row credits class-label averaging only with charging a two-class tie (Theorem B.7(c)), and the row for fixed affine combinations of two fields reads "finitely many endpoints (Liu & Zuazua, 2026); which carry mass open". A two-class average c v_A + (1 − c) v_B with c in (0, 1) is Theorem B.7 at K = 2 and w = 0, where the virtual atoms of part (b) become weighted centres λa + (1 − λ)b; each centre that lies in its set Ω_J has positive probability. These are non-atom endpoints with mass, besides the ties. On the line with classes {0, 10} and {4} and λ = (0.3, 0.7), I integrated the exact flow from 21 sources in [−6, 14]: every source ends at 2.8 or 5.8, the two weighted centres, and none at a training example. In the column for hard identifying labels, the row for three or more fields is marked "–", although any fixed combination of identifying fields with coefficients summing to one sends every source to the same combination of atoms, by the identity behind (5). That identity holds for real weights, but (5) is stated for weights λi ≥ 0, while the two-field cell above it already uses signed weights.
**Evidence Anchor**: table: Table 1, p.3, column Hard, shared labels (rows Positive field mixtures and Any fixed affine combination of two fields) and column Hard, identifying labels (row Three or more fields)
**Why it matters**: Table 1 is where readers who train with condition dropout will look first, and it currently understates the hard-label blending that the paper itself proves.
**Suggestion**: In the two-field shared-label cell write "for c in (0, 1), weighted centres in their cells and two-class ties carry mass (Thm. B.7(b, c) at w = 0); otherwise which carry mass open", and add weighted centres to the mixture cell. Split the three-field identifying cell into "identifying fields only: that combination of their atoms, every source" and "with a non-identifying field: –". State (5) for real weights summing to one.
**Severity**: Minor
**Confidence**: 5 — internal to the paper, with a numerical check of the example.

### W3: "With jumps" is not a novelty margin of Theorem 5.2(c)
**Problem**: Contribution 3 lists as new "nonnegative schedules of bounded variation with jumps or slow approach (Thm. 5.2(c))". A schedule that is constant on a final interval [t₁, 1), whatever its jumps before t₁, reduces to fixed strength. The flow map to t₁ is bi-Lipschitz, so the law at t₁ is absolutely continuous; this is the paper's own argument in App. C.5 for guidance that starts at a time t₀. From t₁ on, the fixed-strength atomicity that App. C.1 deduces from Jiang & Ma with Liu & Zuazua applies, and C.1 itself notes that the cited perturbation estimate covers schedules that are constant near the endpoint. Such schedules include guidance withheld up to a fixed time (Jain et al., 2025), on which the Impact Statement relies, and guidance limited to an interval of noise levels (Kynkäänniemi et al., 2024), cited in §1 and on p.22. By C.1's own account, what the cited results do not give is pathwise convergence when the deviation from the limiting strength is not square-integrable in logarithmic time; jumps that accumulate at the endpoint may also fall outside them.
**Evidence Anchor**: text: Contribution 3, p.2 "not fields of a mixed prior, and nonnegative schedules of bounded variation with jumps or slow approach"
**Why it matters**: The margin claimed for Theorem 5.2(c) is wider than the margin it has, and the deployed schedules the paper cites do not need it.
**Suggestion**: Name the margin precisely: slow approach (deviation from the limiting strength not square-integrable in logarithmic time) and jumps arbitrarily close to the endpoint. Say in A.1 or the Impact Statement that schedules constant near the endpoint, such as guidance withheld up to a fixed time, already follow from the fixed-strength case and the flow map.
**Severity**: Minor
**Confidence**: 4 — follows from the paper's own App. C.1 and C.5 arguments.

### W4: The composition novelty is stated more broadly than the literature allows
**Problem**: A.2 ends by saying the authors are not aware of an analysis of where composition ends on the exact empirical field, and §5.5 contrasts "Projective composition (Bradley et al., 2025) aims at off-support combinations on purpose; ours arise from fixed guidance on finite data." Bradley et al. (2025, Definition 5.2 and Theorem 5.3, read in arXiv v3) show that the fixed linear compositional score ∇log p_b + Σ_i (∇log p_i − ∇log p_b) of the noised laws samples p_b(x|M_b) Π_i p_i(x|M_i) whenever the laws factorise over disjoint coordinate blocks. Their proof shows that the composed score is the exact score of the noised composition, so the deterministic flow samples it as well. Atomic laws can satisfy their Definition 5.2: with p_b = δ(0,0), p_1 = δ(1,0) and p_2 = δ(0,1), every source ends at (1,1), off every component's support. So they do identify where a fixed linear composition of exact fields of finite laws ends, in a structured case, and their mechanism is also a fixed-coefficient combination; "fixed guidance" does not separate the two.
**Evidence Anchor**: text: App. A.2, Composition paragraph, p.19 "exact empirical field, and we are not aware of an analysis of that question."
**Why it matters**: The paper's composition results are new for generic finite data with ties, but the blanket sentence invites readers to discount the positioning.
**Suggestion**: In A.2: "Bradley et al. (2025, Theorem 5.3) identify the law sampled by a fixed linear composition when the laws factorise over disjoint coordinate blocks, which atomic laws can do; for generic finite data that structure fails, and we are not aware of an analysis of where the composition ends." On p.7: "Projective composition obtains off-support samples on purpose, from a fixed linear score combination of factorised laws; ours arise at ties of generic finite data."
**Severity**: Minor
**Confidence**: 4 — Definition 5.2 and Theorem 5.3 read in the cited work; the atomic example checked by hand.

### W5: Prior evidence that guidance concentrates the endpoint law is not credited
**Problem**: The Impact Statement says that in the computed examples stronger guidance concentrates the endpoint law on fewer records, "which we have not proved in general", and cites only trained-model and Bayes-optimal reports (Jain et al., 2025; Kim et al., 2026). Two cited works give closer evidence. Jiang & Ma (2026, version 2, Section 6.1 and Table 1) work in exactly the positive-prior, finite-atom setting: ten point masses, a conditional that reweights the same support with weights 2 and 1, constant guidance at four strengths, deterministic DDIM and nearest-atom assignment at cutoff 0.001. They compare sampled per-atom masses with those their Theorem 4.2 predicts, and the min–max ratio of the four favoured atoms falls from 0.665 to 0.099 as guidance grows, which they describe as constant guidance nearly extinguishing the peripheral preferred modes. Chidambaram et al. (2024, Theorem 1) prove, with exact scores and the probability-flow ODE, for two-component mixtures on disjoint intervals, that guidance places the sample at the far edge of the conditional support with probability 1 − e^{−Ω(w)}. The paper cites their Theorems 1–2 only for the negative statement that guidance does not sample the guided target (§2, A.2).
**Evidence Anchor**: text: Impact Statement, p.9 "In our computed examples stronger guidance concentrates"
**Why it matters**: Readers may take the concentration remark as a new observation. The cutoff computation of Jiang & Ma is also the natural numerical route to the guided endpoint weights that A.1 says "have no closed form".
**Suggestion**: At the Impact remark and in A.1, cite Jiang & Ma (2026, Section 6.1, Table 1) as numerical evidence at a positive cutoff in the same setting, and Chidambaram et al. (2024, Theorems 1–2) with Wu et al. (2024) as proved concentration in continuous settings. In A.2, state the positive content of Chidambaram et al.'s theorems.
**Severity**: Minor
**Confidence**: 5 — both passages read in the cited arXiv versions.

### W6: The §2 composition sentence mis-groups Garipov et al. and lacks the positive-prior qualifier
**Problem**: First, §2 cites Garipov et al. (2023) beside Liu et al. (2022) and continues that the blends belong to "this" score-sum conjunction. Garipov et al. compose through classifier guidance, as A.2 itself says, with posterior weights that depend on the state; theirs is not a constant-coefficient score sum, and it belongs with the state-dependent operators of the Table 1 caption. Second, the clause about the product of experts "whose exact field ends on an atom" holds only for strictly positive priors, as A.2 correctly says. Under hard conditioning, the regime that the abstract and Table 1 foreground, the conditionals of distinct identifying labels or of distinct classes have disjoint supports, so the product target is identically zero and has no field. The blends of Theorems B.5 and B.7 are then a property of the score sum alone.
**Evidence Anchor**: text: §2, Guidance and composition, p.3 "2022; Garipov et al., 2023); our blends belong to this" and "sample (Du et al., 2023), whose exact field ends on an atom"
**Why it matters**: The main-text explanation of the blends is incomplete in the regime of guidance as trained, and one cited method is misclassified.
**Suggestion**: Cite Liu et al. (2022) alone for the score-sum conjunction and move Garipov et al. to the state-dependent operators. Add "with strictly positive priors" to the product-of-experts clause, and one clause saying that under hard conditioning the product vanishes and the blends belong to the score sum alone.
**Severity**: Minor
**Confidence**: 4 — the support argument is a direct calculation; the classification of Garipov et al. follows the paper's own A.2 description.

### W7: The Impact Statement's negative-prompt example omits which recipe blends and which one is deployed
**Problem**: The body treats both recipes correctly. Negative prompting by substitution, v_neg + s(v_pos − v_neg), is a two-field combination that only reweights with positive priors (Theorem 5.2, Table 1, Table 6). Only the recipe on an unconditional base, v_unc + s(v_pos − v_unc) − s_neg(v_neg − v_unc), can blend, on one bounded interval of the negative-prompt scale (Proposition 5.7), and Contribution 1 says so. The Impact Statement, however, lists "a negative prompt within an interval of scales" among the combinations that reach blends without the qualifier "on an unconditional base". Nowhere does the paper say which recipe deployed samplers use. Ban et al. (2024, Eq. (5)), cited only as an empirical study, write the substitution form, (1 + w)ε(p₊) − wε(p₋), obtained by replacing the empty prompt with the negative prompt, and use it with Stable Diffusion through the diffusers library. By the paper's own Theorem 5.2(a), that recipe only reweights with positive priors; under hard shared labels its endpoints are open (Table 1).
**Evidence Anchor**: text: Impact Statement, p.9 "such as the conjunction of conditions or a negative prompt within an interval of scales"
**Why it matters**: A practitioner reading the Impact Statement may conclude that deployed negative prompting can blend training records, which the paper shows only for the other recipe.
**Suggestion**: In the Impact Statement write "a negative prompt on an unconditional base within an interval of scales". In §5.5 or the Table 6 caption, add that common samplers implement negative prompts by substitution (Ban et al., 2024, Eq. (5)), which Theorem 5.2 covers.
**Severity**: Minor
**Confidence**: 4 — the recipe is read in Ban et al.; that it is the common default rests on their description of the library they use.

### W8: Two closely related works, on exact composition and on signed negative guidance, are missing
**Problem**: LogDiff (Alesiani et al., 2026) gives, by its abstract, a sufficient condition for exact logical guidance: conjunctions must combine conditionally independent subformulas, and the exact guidance signal is then computed from atomic scores and posterior probabilities. That is a recent statement of when a score-sum conjunction such as (11) samples its target, and it bears on the blends: read as two noisy labels of one record, two queries that favour different records are independent given the record but not given the noisy state, since both depend on the unknown record. Signed Rectified Flow (Liao et al., 2026) targets the signed measure (1 + α)π⁺ − απ⁻, which by its abstract provably excludes regions dominated by the negative component, and it reduces nearest-neighbour similarity in anti-memorisation experiments. It belongs beside Chen et al. (2024) and dynamic negative guidance in A.2. Its target, a signed combination of laws rather than of fields, is a direct foil for the paper's point that a mixture of fields is not the field of a mixed prior. Judging from their abstracts, neither work analyses where the exact flow of a finite training set ends under fixed-coefficient combinations, so neither threatens the novelty.
**Evidence Anchor**: absence: §2 (p.3) and App. A.2, Guidance and Composition paragraphs (pp.18–19) — expected citations of LogDiff (Alesiani et al., 2026) and of Signed Rectified Flow (Liao et al., 2026); checked §2, App. A.2, the Table 1 caption, Table 8, the reference list (pp.10–13) and a full-text search for Alesiani, Liao, LogDiff and Signed
**Why it matters**: Both works sit close to the paper's setting (exactness of score-sum composition; negative guidance against memorisation), and readers from those lines of work will look for them.
**Suggestion**: Cite both in A.2, with one clause each: LogDiff in Composition, with a sentence on whether (11) meets its condition at a tie; Signed Rectified Flow in Guidance, as an intervention on laws rather than on fields, which Theorems 5.1–5.4 do not cover.
**Severity**: Minor
**Confidence**: 3 — identifiers, titles and abstracts confirmed on arXiv; I did not read the full texts.

### W9: The main memorisation theorem of Baptista et al. is not credited
**Problem**: Baptista et al. (2025, Theorem 4.3, read in arXiv v2) prove for the probability-flow ODE with the exact empirical score, variance-exploding and variance-preserving, that every limit point is either a training point, reached at rate σ(t), or lies on the boundary of the Voronoi tessellation of the data. They also conjecture that the boundary case has probability zero. This is the single-field precursor of the candidate sets C ⊆ C′ and of the statement that every trajectory converges to a point of C. The paper cites the work several times, for Definition 6.2, Theorem 6.4, Example 4.4 and the remark on observed labels, but never for Theorem 4.3, and Table 8, which collects the closest convergence theorems for the deterministic flow, omits it.
**Evidence Anchor**: absence: App. A.2, Memorisation by the empirical optimum (p.18), and Table 8 (p.37) — expected credit to Baptista et al. (2025, Theorem 4.3) for the limit points of the exact empirical probability-flow ODE; checked A.2, Table 8, Fact A.1, Example A.3 and every occurrence of Baptista in the text
**Why it matters**: The candidate-set step, which every intervention proof uses, sharpens a known single-field result; saying so positions it correctly.
**Suggestion**: Add Theorem 4.3 to the A.2 memorisation list and a row to Table 8, with one sentence on how C sharpens the Voronoi alternative (finitely many candidates, convergence of every trajectory) and a note that Wan et al. (2025, Theorem 5.3), through the change of variables of App. C.1, settle the single-field conjecture.
**Severity**: Minor
**Confidence**: 5 — Theorem 4.3 read in the cited version.

### W10: "Conditional" is used in a sense that clashes with conditional flow matching
**Problem**: The title and abstract speak of the exact conditional flow-matching field. In the flow-matching literature the paper cites first (Lipman et al., 2023), "conditional" names the per-sample path and velocity given the data endpoint, whose flow ends at its own training example by construction; the minimiser of the conditional flow-matching loss is the marginal field. The paper means the minimiser for a model conditioned on a label (Table 3: exact conditional and unconditional minimisers of (2)), and §5 also calls v_p "the conditional velocity of the coupling". Table 3's list of terms and their usual names does not address the clash.
**Evidence Anchor**: text: Abstract, p.1 "the exact conditional flow-matching field, the regression target that a network is fitted to"
**Why it matters**: A flow-matching reader can misread the title question as trivial, since the per-sample conditional flow always ends on its training example, or misidentify the object studied; the intended meaning is recoverable only from §3.
**Suggestion**: Say "label-conditional" once in the abstract and §3, contrast it with the per-sample conditional field of conditional flow matching, and add the entry to Table 3.
**Severity**: Minor
**Confidence**: 3 — a terminology judgement; the meaning is recoverable from context.

### W11: The latent-diffusion bridge assumes one fixed latent code per training image
**Problem**: A.1, C.1 and the Impact Statement carry the results to latent diffusion for the latent codes of the training images, with atoms at those codes. Latent diffusion encodes with a KL-regularised autoencoder whose encoder outputs a Gaussian posterior (Rombach et al., 2022). If training draws latents from that posterior, or applies random flips or crops, the training law in latent space is not a fixed finite set. The exact minimiser is then that of a smoothed law, the endpoint-noise regime of Proposition E.1 with an absolutely continuous endpoint law, not that of finitely many atoms. The text mentions neither the encoder nor augmentation.
**Evidence Anchor**: text: App. A.1, p.16 "the atoms are then latent codes of training images, not the images"
**Why it matters**: The bridge supports the claim that the reduced copying reported by Somepalli et al. (2023a) and Jain et al. (2025) does not come from the limiting regression target, and that claim needs fixed codes, or else holds only up to the posterior spread.
**Suggestion**: State that the bridge assumes a deterministic encoding (for example the posterior mean) and no augmentation, and that otherwise the exact target is smoothed as in Proposition E.1, so the conclusion holds up to the encoder's posterior spread.
**Severity**: Minor
**Confidence**: 3 — the encoder posterior is a property of the cited model class; whether the specific pipelines sample it is [UNVERIFIED] from the sources available to me.

### W12: Theorem 5.1 needs priors fixed in time, and the Scarvelis contrast hides this
**Problem**: The abstract and Theorem 5.1 say that positive mixtures of fields whose priors are strictly positive on a common support only reweight the atoms. The smoothed closed-form score of Scarvelis et al. (2025, Eqs. (3)–(4), read in arXiv v3), which A.2 contrasts as changing "a single field", is at each time a uniform positive mixture of M exact scores. By their Eq. (4), draw m acts as the prior p_i ∝ exp(σt⟨ε_m, x_i⟩/(1 − t)²), strictly positive at every t but with log-odds that diverge as t → 1. As the step size goes to zero, their samples converge to barycentres of M-tuples of training points (their Theorem 5.1), which in general lie off the training set. Positivity of the priors is therefore not enough: Theorem 5.1 needs the mixing measure Π to be independent of time. The notation ∫ v_p Π(dp) implies this, but neither the abstract nor A.2 says it.
**Evidence Anchor**: text: App. A.2, Label noise and kernel readings, p.18 "They change a single field; our blends come from a signed combination of exact fields."
**Why it matters**: A reader from the score-smoothing literature can read the abstract as contradicted by a well-known positive mixture that leaves the training set.
**Suggestion**: Say "time-independent" priors in the abstract and next to Theorem 5.1. In A.2, write that the smoothed field of Scarvelis et al. is a positive mixture of exact fields whose priors depend on time, which Theorem 5.1 excludes.
**Severity**: Minor
**Confidence**: 4 — the tilted-prior identity follows in two lines from their Eqs. (3)–(4).

### Detailed Comments

#### Literature Review
- **Coverage**: The exact-field literature is cited thoroughly and with pinned versions. The gaps are Baptista et al.'s Theorem 4.3 (W9), the positive content of Jiang & Ma (Section 6.1) and of Chidambaram et al. (W5), LogDiff and Signed Rectified Flow (W8), and the concurrent works listed under Missing Key References.
- **Integration quality**: Table 8 and App. C.1 synthesise rather than enumerate. The main text sometimes describes prior results less precisely than the appendix does (W1, W3).
- **Research gap argument**: Persuasive. None of the prior works I examined gives endpoint laws of signed constant-coefficient combinations of exact fields at ties (Theorems 5.3–5.4, Proposition 5.5, Corollary 5.6, Proposition 5.7), the a.e. atomicity of positive mixtures (Theorem 5.1), or bounded-variation schedules with slow approach (Theorem 5.2(c)).

#### Theoretical Framework
- **Appropriateness**: The exact minimiser and its deterministic flow are the right object for asking what the regression target does, and the velocity–score and VP translations correctly extend the results to classifier-free guidance on latent diffusion paths, subject to W11.
- **Application depth**: Deep. The three regimes, the candidate sets, the sign rule and the spectral test are worked out with care, and the hard-label results (Theorem B.5, and Theorem B.7 for shared labels) reach the regime in which guidance is trained.
- **Alternative frameworks**: Readers from score smoothing and kernel density estimation will want the link to time-dependent priors (W12) and to Proposition E.1. Its endpoint law is a Gaussian kernel density estimate of the training set, the law that early stopping of the exact empirical flow also produces, up to rescaling (compare Li, Chen & Li, 2024). Pfrommer et al. (2025, Theorem 2, read in arXiv v1), cited in A.2, show that the fit that is smoothest in the label is a cubic-spline combination Σ_i p⁽ⁱ⁾(z) v⋆(x, z⁽ⁱ⁾) of the exact conditional fields, with weights that depend only on the label z and are linear in it for two labels. The weights sum to one, since the spline reproduces constants, and they change sign outside the range of the training labels. Under hard identifying labels the interpolant at a new label therefore sends every source to Σ_i p⁽ⁱ⁾(z) a_i, the signed version of (5); with positive priors it falls in the class of Proposition 5.5 and Theorem 5.4. One sentence would connect the sign rule to a mechanism proposed for trained models.

#### Academic Argument Quality
- **Factual accuracy**: The closed forms and limits I checked are correct (S2, S4, W2's example). The imprecisions are those of W1–W12 and the Minor Issues.
- **Argument logic**: The separation between exact field and trained network is consistent throughout. The learned-field experiments (two MLP types, d ≤ 2, five seeds, population standard deviations, standard errors at most 0.011) support exactly what §7 claims. The oracle input asinh(tx/ε²) centred at a known tie supplies the exact sufficient statistic (the posterior log-odds are affine in tx/ε²), so it tests representability, not whether training finds blends; the paper says as much.
- **Terminology precision**: See W10. Blend, intervention and the guidance convention (scale 1 + w) are defined in Table 3.

#### Contribution to the Field
- **Incremental contribution**: The paper advances the understanding of which sampling-time interventions can change the support of the exact empirical flow. The sign rule (Proposition 5.5), the exact conjunction threshold (Theorem 5.3, Corollary 5.6), the spectral test (Theorem 5.4) and the negative-prompt interval (Proposition 5.7) are new to my knowledge. Theorem 5.1 (almost-everywhere atomicity of positive mixtures) and Theorem 5.2(c) (slow-approach schedules) go beyond the known fixed-strength results. Theorem 5.2(a) and (b) at fixed strength are largely prior work, as App. C.1 concedes.
- **Positioning**: Mostly accurate; W1, W3 and W4 need rewording.
- **Overclaiming**: Low for trained models (S5). The places where a practitioner could over-read the results are deployed negative prompting (W7) and the latent bridge (W11). Bradley et al. (2025, Figure 7) report that conjoining two prompts that both control the subject (a dog and a horse) gives unexpected images in a trained model; a hedged remark that any relation between such outputs and the exact-field blends is open would serve readers without overclaiming.

### Questions for Authors
1. For fixed w > 0, what does Theorem 5.2(b) add to Liu & Zuazua (2026, Corollary 3.7) beyond the explicit bound and part (b′)?
2. In practice the conjunction uses a per-condition weight s, which corresponds to w = Ks − 1 in (11), so w = 14 for K = 2 and s = 7.5, while w_c = 1/sinh²B is below 1 for B above about 0.88. For which bandwidths h, if any, would practical scales fall below w_c?
3. Does the latent bridge assume a deterministic encoding and no augmentation? If the cited pipelines draw from the encoder posterior, does the conclusion about Somepalli et al. and Jain et al. hold up to the posterior spread, as Proposition E.1 suggests?
4. Which negative-prompt recipe do you regard as deployed? For the substitution form under hard shared labels, which Table 1 leaves open, can any of your results say whether it blends?
5. Can the shared-label cells of Table 1 be completed with Theorem B.7(b) at w = 0, that is with weighted centres that lie in their cells?
6. Read as two noisy labels of one record, the conditions of (11) are independent given the record but not given the noisy state. Is that failure of conditional independence, the condition under which LogDiff's composition is exact, the mechanism of the blends?

### Minor Issues
- A.2 (p.18), Pierret et al. (2026): Theorems 5 and 7 are cited both for the topology of the cells and for "these cells are not Laguerre cells". In arXiv v2, Theorems 5 and 7 give the topology (open, simply connected, homeomorphic to the open unit ball); the comparison with Laguerre cells is their Theorem 8, for a planar four-point example. As a general statement it fails: in one dimension, and for collinear atoms, the exact flow preserves order and each cell carries Gaussian mass 1/N, so the cells are the slabs of equal Gaussian mass, which are the Laguerre cells of semi-discrete optimal transport. Pierret et al. themselves limit the departure to configurations that are not effectively one-dimensional. Write "need not be Laguerre cells (their Theorem 8)".
- p.1: the almost-sure return to training examples is credited to Gu et al., Gao & Li and Bertrand et al.; add Wan et al. (2025, Theorem 5.3), which proves it and is cited in §4.
- A.2, Guidance: Kim et al. (2026, Theorem 3, read in arXiv v2) show that the guided clean prediction at the first step is, with high probability, close to µ + g(x⋆ − µ), so guidance amplifies the target's deviation from the data mean µ by the scale g. "Guidance amplifies the first-step prediction of a training image" should say this.
- A.2, Convergence of the flow: "their formula bounds the mass away from the atoms uniformly as the cutoff decreases" attributes to Jiang & Ma a uniform bound that App. C.1 derives from their formula with the prior-ratio bounds; their formula holds at a fixed positive cutoff. Write "their formula yields, by the argument of App. C.1, a bound ...".
- References: the arXiv record of Jiang & Ma now lists a v3 (9 Dec 2026) under a different title, Distribution-Guided Classifier-Free Guidance, and the unversioned DOI leads there. The v2 pin is correct; a note like the one given for Liu & Zuazua (2026) would prevent confusion.
- Appendix A preamble (p.14): "Theorems 5.1 and 5.2, whose fixed-strength core follows from prior work" over-credits prior work for Theorem 5.1. By App. C.1, the deduction from prior work needs w₊ ≥ 1 (or w₊ ≤ 0), and 0 < w₊ < 1 is Theorem 5.1's own.
- Impact Statement and A.1: "formal guarantees come from private training" is absolute. Concurrent work (Cheng, Kim & Park, 2026) obtains sampling-time guarantees for a clipped empirical denoiser whose denoising steps act as Gaussian mechanisms. Saying that such guarantees exist for modified samplers, but not for the exact deterministic flow studied here, would be accurate.
- A.1: "guidance 7.5" for Somepalli et al. (2023a) is a guidance scale; in the paper's convention (Table 3, scale 1 + w) it is w = 6.5. Stating this lets readers place it against the theorems.
- Optional: the positive-prior cells of Table 1 for fixed guidance and for two fields could note that fixed-strength atomicity for coefficients c ≥ 1 or c ≤ 0 also follows from the App. C.1 deduction, as §2 says for guidance, leaving 0 < c < 1 and the slow-approach schedules as the paper's own.

### Missing Key References
Recommended additions:
- Alesiani, F., Warrell, J., Bien, T., Christiansen, H., Ferraz, M. and Niepert, M. (2026). Logical Guidance for the Exact Composition of Diffusion Models. arXiv:2602.05549. A sufficient condition, conditional independence of conjoined subformulas, for exact logical guidance; for A.2, Composition (W8).
- Liao, R., Su, B., Chen, L. and Liu, Q. (2026). Signed Rectified Flow: Negativity-Controlled Generation. arXiv:2607.18516. Generation for a signed combination of laws that excludes regions dominated by the negative part, applied to anti-memorisation; for A.2, Guidance (W8).
- Rombach, R., Blattmann, A., Lorenz, D., Esser, P. and Ommer, B. (2022). High-Resolution Image Synthesis with Latent Diffusion Models. arXiv:2112.10752. The latent-diffusion autoencoder, for stating the latent-code assumption (W11).

Optional, on other routes off the training set:
- Lyu, Y., Nguyen, T. M., Qian, Y. and Tong, X. T. (2025). Resolving Memorization in Empirical Diffusion Model for Manifold Data in High-Dimensional Spaces. arXiv:2505.02508. A training-free modification of the empirical sampler; for §2 and next to Proposition E.1.
- Li, S., Chen, S. and Li, Q. (2024). A Good Score Does not Lead to A Good Generative Model. arXiv:2401.04856. A setting in which the score is learned well yet sampling only outputs Gaussian blurrings of training points, a kernel density estimate like the law of Proposition E.1.
- Gabriel, F., Ged, F., Han Veiga, M. and Schertzer, E. (2025). Kernel-Smoothed Scores for Denoising Diffusion: A Bias-Variance Study. arXiv:2505.22841. Kernel smoothing of the empirical score; for the score-smoothing list of §2 and A.2.

Concurrent (posted October–November 2026; citing them is a courtesy, not a requirement):
- Biccari, U., Huang, J., Liu, K. and Zuazua, E. (2026). Late-Time Dynamics of Flow Matching: Distance Geometry and Learning. arXiv:2611.27653. Late-time analysis of the exact flow-matching flow on empirical data; for A.2, Convergence of the flow, and Example A.3.
- Gerhartz, G., Alesiani, F., Warrell, J., Christiansen, H., Ferraz, M. and Niepert, M. (2026). Logical Guidance of Stochastic Interpolants. arXiv:2610.38648. Logical composition of velocities on interpolants, with conjunction exact on Gaussian paths by its abstract; for (11).
- Cheng, W., Kim, D. and Park, M. (2026). Privacy Accounting for Empirical Denoisers. arXiv:2610.27710. Sampling-time privacy accounting for a clipped empirical denoiser; for the privacy sentence of the Impact Statement and A.1.
- Pfrommer, D., Yuan, C., Permenter, F. and Jadbabaie, A. (2026). Understanding Mode Collapse in Diffusion Models under Classifier-Free Guidance. arXiv:2611.33719. An analytic model in which guidance concentrates samples; for the concentration remark of the Impact Statement.

~~~yaml suggested-references
- title: "Logical Guidance for the Exact Composition of Diffusion Models"
  authors: ["Alesiani, F.", "Warrell, J.", "Bien, T.", "Christiansen, H.", "Ferraz, M.", "Niepert, M."]
  year: "2026"
  doi: null
  arxiv_id: "2602.05549"
- title: "Signed Rectified Flow: Negativity-Controlled Generation"
  authors: ["Liao, R.", "Su, B.", "Chen, L.", "Liu, Q."]
  year: "2026"
  doi: null
  arxiv_id: "2607.18516"
- title: "High-Resolution Image Synthesis with Latent Diffusion Models"
  authors: ["Rombach, R.", "Blattmann, A.", "Lorenz, D.", "Esser, P.", "Ommer, B."]
  year: "2022"
  doi: null
  arxiv_id: "2112.10752"
- title: "Resolving Memorization in Empirical Diffusion Model for Manifold Data in High-Dimensional Spaces"
  authors: ["Lyu, Y.", "Nguyen, T. M.", "Qian, Y.", "Tong, X. T."]
  year: "2025"
  doi: null
  arxiv_id: "2505.02508"
- title: "A Good Score Does not Lead to A Good Generative Model"
  authors: ["Li, S.", "Chen, S.", "Li, Q."]
  year: "2024"
  doi: null
  arxiv_id: "2401.04856"
- title: "Kernel-Smoothed Scores for Denoising Diffusion: A Bias-Variance Study"
  authors: ["Gabriel, F.", "Ged, F.", "Han Veiga, M.", "Schertzer, E."]
  year: "2025"
  doi: null
  arxiv_id: "2505.22841"
- title: "Late-Time Dynamics of Flow Matching: Distance Geometry and Learning"
  authors: ["Biccari, U.", "Huang, J.", "Liu, K.", "Zuazua, E."]
  year: "2026"
  doi: null
  arxiv_id: "2611.27653"
- title: "Logical Guidance of Stochastic Interpolants"
  authors: ["Gerhartz, G.", "Alesiani, F.", "Warrell, J.", "Christiansen, H.", "Ferraz, M.", "Niepert, M."]
  year: "2026"
  doi: null
  arxiv_id: "2610.38648"
- title: "Privacy Accounting for Empirical Denoisers"
  authors: ["Cheng, W.", "Kim, D.", "Park, M."]
  year: "2026"
  doi: null
  arxiv_id: "2610.27710"
- title: "Understanding Mode Collapse in Diffusion Models under Classifier-Free Guidance"
  authors: ["Pfrommer, D.", "Yuan, C.", "Permenter, F.", "Jadbabaie, A."]
  year: "2026"
  doi: null
  arxiv_id: "2611.33719"
~~~
