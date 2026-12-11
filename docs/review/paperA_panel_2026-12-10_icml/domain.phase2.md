contract_role: domain

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: warn
trigger: "Prior work is represented correctly in substance but with imprecise theorem-level comparisons, missing relevant references, or under-qualified statements about how the idealisation maps to practice"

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
Peer Reviewer 2 (Domain). Senior researcher in the theory of diffusion and flow-matching models: memorisation versus generalisation of the empirical (closed-form) score and velocity field, classifier-free guidance and compositional sampling. Follows the 2024–2026 convergence literature on guided probability-flow ODEs and has trained conditional diffusion and flow models. Review focus: theorem-level precedence, how faithfully the idealised setting matches the interventions it names, and the learned-model evidence.

### Overall Recommendation
Minor Revision

### Confidence Score
4

Confidence is an uncertainty/scope disclosure only; it never changes consensus counts, severity, decision bearing, or arbitration.

### Calibration Status
`NOT_CALIBRATED`

### Provenance note
In one shell command, before I had read the seat brief's exclusion list, I opened SEAT_BRIEF.md together with card_domain.md (identical to my dispatch card), field_analysis.md and cards_checkpoint.md. field_analysis.md states package-level facts: page and figure counts, that the package has exact-field, interval-certified, learned-model and CIFAR-10 components, and that a panel ran on 2026-12-08. It holds no findings, scores or decisions. I wrote Phase 1 from the contract and metadata only, and it passed lint; none of its triggers uses these facts. I opened no other seat's card or output. As the brief allows, I fetched arXiv pages of cited works by identifier only: 2605.12231v2 (abstract and full text), 2607.19725v2, 2609.06947v1, 2605.07220v2, 2411.16738v2, 2505.21777, 2505.19367, 2509.25705 and 2106.15282 (abstract only, because the PDF was too large). My checks of precedence below rest on those pages.

### Summary Assessment
The paper studies the exact conditional flow-matching field on a finite training set and asks which sampling interventions move its endpoints off the training atoms. With strictly positive priors on a common support, positive mixtures, any two-field combination and bounded nonnegative guidance schedules of bounded variation keep the endpoint on an atom almost surely. A signed combination of three fields with a subtracted intermediate field can give a midpoint positive mass. The conjunction of compositional generation has the exact threshold wc = 1/sinh²B, and a spectral criterion extends the result to any dimension. From the domain side the paper is unusually careful. I checked its account of the closest convergence results against the cited versions: Liu & Zuazua v2 Theorem 2.5, Remark 2.7 and Section 7; Jiang & Ma v2; Cai et al. v1; Cao et al. v2. It is accurate, and the paper credits the fixed-strength core of its atomicity theorems to that prior work. The main new result, whether a tie equilibrium attracts positive mass, answers a question that Liu & Zuazua v2 explicitly leave open. The paper also states plainly that its positive-prior regime is not how classifier-free guidance is trained. The main domain weakness is the hard shared-label column of Table 1, the regime of guidance as practised. There it marks guidance and two-field combinations as not covered, although Liu & Zuazua v2 Theorem 2.5 and Corollary 3.7, which the paper cites, already restrict where those endpoints can lie. Smaller issues concern a composition novelty sentence, the main-text summary of learned composites, audience framing, one attribution and one term. All are repairable by rewriting, so I recommend minor revision.

### Criterion-Bound Judgements
| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| Originality | Contract D2; venue general standard (originality); no criteria binding | MEETS | `equation: eq. (7), wc = 1/sinh²B`; `table: Table 1, positive-prior column, conjunction row` | Theorems 5.3–5.4, Proposition 5.5 and Corollary C.15 decide whether a tie attracts positive mass, which the closest prior work (Liu & Zuazua 2026 v2, Section 7, item iv) leaves open. | Proofs not verified (Peer Reviewer 1's remit). | yes: it carries the contribution |
| Literature integration | Contract D2 | PARTLY_MEETS | `table: Table 1, hard shared-label column`; `text: App. A.2, Composition paragraph` | Accurate and detailed for common supports. The class-label (nested-support) consequences of Liu & Zuazua v2 are not relayed (W1), and one composition novelty sentence overreaches (W2). | Checked against the arXiv versions cited. | yes: fixable by rewriting |
| Argument accuracy (domain facts and terms) | Contract D2 | MEETS | `text: §5.5, Negative prompts paragraph`; `text: App. A.1, schedules bullet` | Interval guidance, delayed and opposite guidance, the Liu et al. conjunction and negation recipes, Du et al.'s product-of-experts point and the Hopfield analogy are all stated correctly. One term clashes (W6) and one citation is imprecise (W5). | none identified | no |
| Evidence sufficiency (learned models, domain reading) | Contract D2 (what the trained-model evidence supports) | PARTLY_MEETS | `table: Table 2, velocity and data columns`; `text: App. F.2, learned guided label averaging` | The claims are mostly scoped (abstract, contribution 4, Section 8). The main text leaves out where the learned composites do end (W4). | Methodology and dispersion reporting are Peer Reviewer 1's remit. | no |
| Significance & impact (domain view) | Contract D2 input to D6 | MEETS | `text: §1, regime paragraph` | Significant for memorisation theory. Its reach into guidance and composition as practised is limited and stated as such. W1's tie question is the most direct route to more practical reach. | Venue weighing is the Journal-Fit Reviewer's. | no |
| Methodological rigor | not this seat | NOT_ASSESSED | — | Peer Reviewer 1's remit. | — | no |
| Writing quality | not this seat | NOT_ASSESSED | — | Journal-Fit Reviewer's remit. | — | no |

I do not total, weight or mechanically map these judgements to the recommendation.

### S1: Accurate, version-specific account of the closest convergence theorems
Section 2 and Appendix C.1 name theorem numbers and arXiv versions, and say what follows from prior work. I checked Liu & Zuazua (2026) v2. Its Theorem 2.5 treats exactly two finite atomic laws with weights λ and 1 − λ, λ ≥ 0, and proves that every trajectory converges to a finite equilibrium set. Its Remark 2.7 gives the midpoint example, and its Section 7 (iv) leaves open which equilibria are reached. That is what the manuscript says. Its summaries of Jiang & Ma v2 (path-integral cutoff densities for constant and time-varying guidance), Cai et al. v1 (stagewise attraction to sets, no identified limit) and Cao et al. v2 (separated convex supports) also match those abstracts and the description in Liu & Zuazua. The paper credits the fixed-strength core of Theorems 5.1–5.2 to these works rather than claiming it.
**Evidence Anchor**: text: §2, Convergence of the flow, p. 3 "For two finite atomic laws" and "with a constant weight, every trajectory converges"

### S2: The new result addresses an open question of the closest prior work
Whether a tie equilibrium carries positive endpoint mass is the reachability and selection question that Liu & Zuazua v2 list as open. Theorem 5.3 (exact threshold wc), Theorem 5.4 (eigenvalue signs at hyperbolic profiles), Proposition 5.5 (a subtracted intermediate field is necessary) and Corollary C.15 (the conjunction at any two-atom tie in any dimension) answer it for common positive supports. A signed combination reversing the symmetry-breaking instability that Raya & Ambrogioni (2023) and Biroli et al. (2024) describe is, as far as I know, new.
**Evidence Anchor**: text: Theorem 5.3(a), p. 5 "the initial points converging to 0 contain"

### S3: The paper states where its idealisation stops matching practice
The introduction, Table 1 and Section 8 separate the positive-prior regime from hard identifying labels and hard shared labels. The paper says the positive-prior regime is not the training regime of classifier-free guidance, that no deployed pipeline composes noised per-record labels, and that under hard conditioning a two-field average already blends. This is the correct qualification for a theory of the regression target.
**Evidence Anchor**: text: §1, p. 2 "classifier-free guidance trained with condition dropout on" and "shared class or text labels, and our results do not say that"

### S4: Precise links to the composition, associative-memory and mode-interpolation literatures
The point that the blends belong to the score-sum conjunction and not to the product-of-experts target is correct and useful: Du et al. (2023) show that summed scores are not the scores of the noised product, and the product of strictly positive priors is again a strictly positive prior. Likewise correct are the modern-Hopfield reading of the posterior mean (Ramsauer et al., 2021), the contrast with spurious attractors of trained networks (Pham et al., 2025; I checked that their spurious states are properties of learned energy landscapes) and with the learned-smoothness account of mode interpolation (Aithal et al., 2024).
**Evidence Anchor**: text: §2, Guidance and composition, p. 3 "our blends belong to the score-sum"

### S5: Schedules map onto interventions practitioners use
Theorem 5.2(c) covers bounded nonnegative schedules of bounded variation. That class contains limited-interval guidance (Kynkäänniemi et al., 2024) and delayed guidance (Jain et al., 2025). The paper correctly leaves out Jain et al.'s opposite guidance, which I checked against their abstract, because it changes sign.
**Evidence Anchor**: text: App. A.1, p. 16 "whereas reversing the guidance early changes its sign"

### S6: Learned-model claims are mostly kept within the experiments
The abstract restricts itself to "our trained velocity networks". Contribution 4 says "in d ≤ 2". Section 8 lists two MLP types, three to five seeds and d ≤ 2, and says text-conditioned samplers are untested. Proposition D.1 explains why regular networks cannot have endpoint atoms.
**Evidence Anchor**: text: §8, p. 8 "Learned runs use two MLP types, three to five seeds and"

### W1: The hard shared-label column omits what Liu & Zuazua v2 already establish for class-label guidance
**Problem**: Table 1 is the paper's map of interventions against regimes. In its hard shared-label column, the regime of classifier-free guidance trained with condition dropout on class labels, the rows for guidance with w ≥ 0, positive field mixtures and any fixed affine combination of two fields are marked "–: not covered". But the cited version of Liu & Zuazua (2026, v2) covers two finite atomic laws with possibly different supports and any λ ≥ 0. Its Theorem 2.5 gives convergence of every trajectory to a finite equilibrium set. Its Corollary 3.7 treats nested supports A1 ⊆ A2 with λ > 1, which is class-conditional field against unconditional field: every deterministic endpoint lies in the class atoms or on their Voronoi skeleton, that is, at ties of class atoms. Through the change of variables of Appendix C.1, this fixes the endpoint support of the hard shared-label guidance cell up to the question of mass at those ties. The manuscript cites Corollary 3.7 only for the identifying-label case (Theorem 5.2(b)). In Section 1 it tells the reader only that its own results "do not say that such guidance only reweights".
**Evidence Anchor**: text: Table 1 caption, p. 3 "at class labels shared by several" and "–: not covered."
**Why it matters**: Guidance with class labels is where the paper could speak to guidance as practised. A reader comes away thinking nothing is known in that cell, when the closest prior theorem already confines its endpoints to class atoms and class ties. The open part is whether those ties attract positive mass. That is exactly the question Theorem 5.4 and the trapping argument of Theorem B.7 are built to answer.
**Suggestion**: Minimum: fill the hard shared-label cells for guidance and two-field combinations with the Liu & Zuazua v2 conclusions (every trajectory converges; for guidance, endpoints in class atoms or class ties, Corollary 3.7, via Appendix C.1), mark mass at ties as open, and add one sentence to Section 2 and Appendix C.1. Stronger option (new analysis): decide whether class ties carry positive mass under class-label guidance. Two cases: a tie whose nearest atoms both carry the class label, and a tie of class atoms that lies in a non-class atom's Voronoi cell. That would let the paper say whether the exact field under guidance as practised only reweights the class.
**Severity**: Minor
**Confidence**: 4 — core expertise; checked against the full text of arXiv 2605.12231v2 (Theorem 2.5, Corollary 3.7, Section 7)

### W2: The composition novelty sentence overreaches relative to Liu & Zuazua v2
**Problem**: Appendix A.2 says the paper asks where composition ends on the exact empirical field and is "not aware of an analysis of that question". Liu & Zuazua v2 present their setting as combining scores "to favor a prescribed condition or compose information". They study the terminal dynamics of fixed signed mixtures of two possibly unrelated finite atomic laws and prove that every trajectory converges to a finite equilibrium set that includes ties. A two-condition composition is such a mixture. What is new here is the signed three-field conjunction and the decision of which ties carry mass, not the question of where composed exact fields end.
**Evidence Anchor**: text: App. A.2, Composition, p. 18 "We ask where it ends on the exact empirical field, and we" and "are not aware of an analysis of that question."
**Why it matters**: It slightly overstates novelty in the literature the paper is closest to. The main text does not repeat the claim.
**Suggestion**: Qualify the sentence. For example, say that two-field compositions are covered by Liu & Zuazua's convergence theorem, which leaves the selection of equilibria open, and that the three-field conjunction and the positive-mass criterion are new.
**Severity**: Minor
**Confidence**: 4 — checked against the introduction and related-work section of arXiv 2605.12231v2

### W3: The audience framing claims more reach into practice than the regime supports
**Problem**: The introduction addresses the results to "designers of guidance and composition rules". The paragraph on what the answer changes gives the conjunction threshold wc ≈ 4e−2B as a statement about guidance and composition. The sign rule, though, holds only with strictly positive priors on a common support, which the paper says has no measured deployed instance. Under hard conditioning the conclusion inverts: a two-field average blends, and with shared labels the conjunction charges a tie at every w ≥ 0 with no subtracted field (Theorem B.7). The facts are all in the paper. The framing sentences come before them and do not carry them.
**Evidence Anchor**: text: §1, p. 1–2 "The results are addressed to theorists of" and "but we know of no"
**Why it matters**: A designer who reads the sign rule as a design principle for hard-conditioned guidance or composition would be misled. The paper's own hard-conditioning results say the opposite.
**Suggestion**: Change the audience sentence, or the guidance-and-composition item of that paragraph, to say that for hard-conditioned composition the operative results are Theorems B.5 and B.7 (blends without subtraction), and that the sign rule and the threshold concern the positive-prior regime.
**Severity**: Minor
**Confidence**: 4 — core expertise; based on the manuscript's own Table 1 and Appendix B.3

### W4: The main-text summary of learned composites leaves out where they do end
**Problem**: Section 7 and the introduction say that standard velocity networks "miss" the blend. As I read Appendix F.2 (triangle runs), the same standard network leaves 0.16, 0.70 and 0.79 of its sources farther than 0.1 from every atom and from the centre at 2, 5 and 10 wc. The data-predicting network leaves 0.16 ± 0.16 at 2wc. So the learned composites do leave the training set, but not at the exact blend. This appears only in the appendix. The introduction also writes "standard velocity networks miss it" without the "MLPs, d ≤ 2" scope that contribution 4 and Section 8 give.
**Evidence Anchor**: text: App. F.2, Learned guided label averaging, p. 76 "Nor do their other endpoints all lie at training atoms"
**Why it matters**: "Miss the blend" reads as "stay on the atoms", which is the opposite of what the appendix reports. The contrast between composite and non-composite arms in where samples end off the atoms may be the part of Proposition 5.5 that does transfer to trained networks. The main text gives the reader no way to see this.
**Suggestion**: Add one sentence to Section 7 and an off-atom column to Table 2. Give the off-atom fraction of the non-composite arms (single-label guidance, label average) on the triangle for comparison. Scope the introduction sentence to the MLPs in d ≤ 2 that were tested.
**Severity**: Minor
**Confidence**: 3 — the appendix sentence's referent (triangle versus two-atom runs) is inferred from context

### W5: The almost-sure return of the flow is attributed to works that do not prove it
**Problem**: The first paragraph cites Gu et al. (2025), Biroli & Mézard (2023), Gao & Li (2024) and Bertrand et al. (2025) for the statement that the exact flow returns training examples almost surely. Those works establish or argue memorisation by the empirical optimum, in part empirically or in a high-dimensional limit. The almost-sure statement for the flow from a Gaussian source is proved in Wan et al. (2025, Theorem 5.3), which the paper cites for Theorem 4.2, and for the score flow in Liu & Zuazua (2025, Theorem 3.7). Neither is cited at this point.
**Evidence Anchor**: text: §1, p. 1 "set, the exact field is explicit and its flow returns training"
**Why it matters**: Precision of attribution, at the point where the paper sets its baseline.
**Suggestion**: Cite Wan et al. (2025, Theorem 5.3) for the almost-sure statement, and keep the other four for memorisation of the empirical optimum.
**Severity**: Minor
**Confidence**: 3 — based on my knowledge of the four works and on the paper's own Table 8

### W6: "Negative guidance" means two different things in the paper
**Problem**: Theorem 5.1(e), Figure 5 and Table 3 call guidance with w ∈ [−1, 0) "negative guidance". The negative-prompt literature the paper cites, notably the dynamic negative guidance of Koulischer et al. (2025), uses "negative guidance" for steering away from a negative prompt. That is a different intervention, which the paper treats in Section 5.5 and Table 6.
**Evidence Anchor**: text: App. A.3, Theorem 5.1(e), p. 20 "(Negative guidance.) Let h > 0 and −1 ≤ w < 0, and merge coincident atoms."
**Why it matters**: Readers may conflate a positive mixture, which only reweights the atoms, with negative prompting, which can blend within an interval of scales.
**Suggestion**: Use "weak guidance" or "guidance scale below one" throughout for w ∈ [−1, 0), and keep "negative" for negative prompts.
**Severity**: Minor
**Confidence**: 4 — terminology of the cited negative-prompt literature

### Detailed Comments

#### Literature Review
- **Coverage**: Broad and current across memorisation of the empirical optimum, closed-form routes off the training set (score smoothing, locality), convergence of guided flows, guidance theory, composition operators, associative memory and replication or membership. I found no missing work that would change a conclusion. The gap is that a cited work is not used fully (W1).
- **Integration quality**: A critical synthesis, not a list. Table 8 states the dynamics, assumptions and conclusion of each closest result, and Appendix C.1 shows how the fixed-strength atomicity follows from two of them.
- **Research gap argument**: Convincing for common positive supports: which equilibria are reached is open in Liu & Zuazua v2, and this paper decides it. It is less complete for the shared-label regime (W1).

#### Theoretical Framework
- **Appropriateness**: Studying the regression target, rather than a trained sampler, is a legitimate and standard object in the memorisation literature, and Section 1 states the choice explicitly.
- **Application depth**: The blow-up and profile analysis is used to decide positive mass, not just named. The connection to symmetry breaking at the tie is made exactly at the pitchfork at wc.
- **Alternative frameworks**: The heat-flow coordinates of Liu & Zuazua are equivalent by Appendix C.1, and the paper says so. Stochastic samplers, which Liu & Zuazua v2 also treat for two laws, are the natural next framework. Section 8 lists them as not covered.

#### Academic Argument Quality
- **Factual accuracy**: I checked the descriptions of Jain et al. (delayed and opposite guidance), Kim et al. (guidance amplifies reproduction), Pham et al. (spurious states in learned landscapes), Liu & Zuazua v2, Jiang & Ma v2, Cai et al. v1 and Cao et al. v2. All are accurate. One attribution is imprecise (W5).
- **Argument logic**: The regime separation is logically clean. The framing sentences for practitioners come before the caveats (W3).
- **Terminology precision**: "Blend", "intervention" and "profile" are defined, and Table 3 relates them to standard usage. "Negative guidance" clashes with established usage (W6).

#### Contribution to the Field
- **Incremental contribution**: The paper turns "every trajectory converges to a finite equilibrium set" into a decision of which off-support equilibria carry mass, for any signed constant-coefficient combination at a two-atom tie and through eigenvalue signs in any dimension. Arbitrary mixtures and bounded-variation schedules extend the fixed-strength atomicity results.
- **Positioning**: Accurate for common supports. Incomplete for nested supports (W1), and one appendix novelty sentence overreaches (W2).
- **Overclaiming**: Low overall. The places to tighten are the audience sentence (W3) and the introduction's summary of learned composites (W4).

#### Missing Key References
- No missing reference rises to a weakness. The coverage gap is the unused Corollary 3.7 of Liu & Zuazua (2026, v2), which the paper already cites.
- Optional, for the learned tests: practitioners' preconditioned parametrisation (Karras et al., 2022, EDM) would show whether the negative learned result depends on velocity versus data prediction alone.

~~~yaml suggested-references
- title: "Convergence of Singular Dynamics Driven by Mixed Logarithmic Heat Gradients"
  authors: ["Liu, K.", "Zuazua, E."]
  year: "2026"
  doi: null
  arxiv_id: "2605.12231"
- title: "Elucidating the Design Space of Diffusion-Based Generative Models"
  authors: ["Karras, T.", "Aittala, M.", "Aila, T.", "Laine, S."]
  year: "2022"
  doi: null
  arxiv_id: "2206.00364"
~~~

### Questions for Authors
1. For class-label guidance under hard conditioning, Liu & Zuazua v2 Corollary 3.7 places the endpoints in class atoms or class ties. Can Theorem 5.4 or the trapping argument of Theorem B.7 decide whether such ties carry positive mass? Take first a tie whose nearest atoms both carry the class label. There the class and uniform unconditional priors both have restricted log-odds 0, so the argument of Proposition 5.5(a) would suggest a repelling profile. Then take a class tie inside a non-class atom's Voronoi cell.
2. As I recall the cascaded-model practice the paper invokes [UNVERIFIED], the augmentation level is drawn at random in training and passed to the network, and the conditioning input is also noised at sampling. Does the positive-prior conclusion cover these variants? A random per-sample query offset gives a mixture of atomic laws, and averaging fields over offsets is Theorem 5.1(d). Could the paper say so?
3. On the triangle, what fraction of sources do the standard networks leave farther than 0.1 from every atom under the non-composite arms? If it is near zero while the composites leave 0.70 at 5wc, the qualitative contrast of Theorem 5.2 against Proposition 5.5 would transfer even though the blend's location does not.
4. Is there evidence, numerical or heuristic, on whether the attracting tie of Theorem 5.3 survives the reverse SDE with exact scores? Liu & Zuazua v2 treat the two-law stochastic case.

### Minor Issues
- The abstract states the negative-prompt result only for the unconditional-base recipe. The substitution form vneg + s(vpos − vneg), which Section 5.2 and Table 6 treat as negative prompting, gives atoms by Theorem 5.2. One clause in the abstract would say so.
- Cai et al. (2026) appear only in Appendix C.1. As the one flow-matching analysis of guided trajectories, they merit a clause in Section 2.
- Table 1's caption could say whether "not covered" means not covered by this paper or not covered by any result. W1 depends on that reading.
