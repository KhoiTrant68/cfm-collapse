contract_role: eic
## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: warn
trigger: "Presentation slows verification without preventing it: notation is overloaded or drifts between main text and appendix"

### D6: venue_fit_and_contribution
score: warn
trigger: "the readership-facing consequence of the results is thin"

## Review Body
criteria_binding_unavailable

The manuscript studies the exact conditional flow-matching field, the empirical minimiser that a network is fitted to, and asks which sampling interventions move the endpoints of its deterministic flow off a finite training set. The interventions are label noise, label averaging, classifier-free guidance with fixed or scheduled strength, negative prompts and the conjunction of compositional generation. With priors strictly positive on a common finite support, it shows four things. Positive mixtures, fixed two-field combinations and bounded nonnegative schedules of bounded variation only reweight the atoms as t → 1 (Theorems 5.1, 5.2). Among constant-coefficient combinations, a blend needs three or more fields with one subtracted, and at a two-atom tie the subtracted field must be intermediate (Proposition 5.5). A conjunction of conditions with half log-odds ±B charges the midpoint exactly when w exceeds wc = 1/sinh²B, in every training set (Theorem 5.3, Corollary C.15). In any dimension, eigenvalue signs of a signed posterior covariance decide the basins at hyperbolic profiles (Theorem 5.4). Results for hard conditioning and learned networks (Proposition D.1, Table 2) and exact-field numerics complete an 8-page main text, which a 74-page appendix supports.

Summary for synthesis. The paper is in scope for the ICML main track as a theory contribution on guided and compositional sampling. As far as I can check, its new results are genuinely new: for signed combinations of exact fields, they answer the endpoint-selection question that the closest prior work leaves open. Neither of my dimensions reaches block. I have two reservations:
- (i) The case for main-track significance is thin. The new blend results live in a regime that, by the authors' own account, no deployed pipeline uses, and for composition the deployed regime gets only local results (W1, W2).
- (ii) The 8-page main text compresses an 87-page paper so tightly that an ICML reader who does not open the appendix must take several advertised claims on trust (W6 to W9).

The revision I would ask for re-centres the significance argument and rebalances the main text, and needs no new theory. Either of two additions would strengthen the case materially: a global result for shared hard labels, or a trained sampler without an oracle input that shows the threshold. I did not check proofs or numerical protocols (D1, D3). My originality judgement relies on how the paper describes prior work (D2), which I spot-checked against the two preprint versions the paper pins.

### D6 reading: venue fit, originality, significance

Fit. Flow matching, classifier-free guidance, compositional generation and memorisation are core ICML topics. The 2027 call lists generative models and their theory under deep learning, and a submission of the Theory type like this one is squarely in scope.

Originality (card focus 1):
- The paper states its debt to prior work plainly. Contribution 3 says that the fixed-strength reweighting results follow from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2). App. C.1 writes the deduction out, and Table 8 sets each prior result beside the paper's.
- I checked the two arXiv versions the paper pins. Liu & Zuazua (arXiv 2605.12231v2) treat combinations of exactly two laws. They prove that every trajectory converges to one of finitely many equilibria, projection ties included, and list endpoint selection and the weights of the terminal law among their open questions. Jiang & Ma (arXiv 2607.19725v2) give path-integral density formulas for deterministic guidance at a positive cutoff.
- Neither paper contains a three-field sign rule, an exact composition threshold or a spectral basin criterion. As far as I can verify, the paper's claim of novelty for these results holds ("we are not aware of an analysis of that question").
- The delta for Theorems 5.1 and 5.2 (arbitrary mixing measures, schedules of bounded variation) is modest, and the paper correctly presents it as secondary. Its boundary seems drawn to the authors' disadvantage, though (W3), and the main text scatters its positioning (W4).

Significance (card focus 2 and the point my card asks me to watch). My test is what the ICML readership can claim after reading the paper, and the paper delivers two kinds of claim:
- For memorisation theory, it derives rather than asserts which interventions change the support of the regression target. App. A.1 applies this to two published mitigation studies: the Gaussian-noise arm of Somepalli et al. (2023a) and guidance withheld early in Jain et al. (2025). It concludes that their reductions in copying do not come from the limiting target. This consequence is usable and correctly hedged.
- For practitioners, the paper explicitly claims nothing ("This risk is not shown for deployed samplers").

The paper motivates its positive-prior regime by tractability and by noise augmentation, and says openly that no deployed pipeline composes such labels. That candour is to the authors' credit, but it leaves the new results without a deployed counterpart (W1), and learned networks reach the blends only with an oracle input (W2). I score warn rather than block because the contribution is genuine and its consequence is argued, though thin for this readership.

Scope statements (card focus 4). The abstract, contributions and conclusion state the exact field and the limit t → 1 consistently. They do not state the restriction to the deterministic flow (W5).

### D5 reading: can an ICML reader find and check the results

Venue conventions. I checked the paper against the ICML 2027 call and author instructions:
- The main body ends on page 8.
- An Impact Statement and an AI disclosure come before the references. The disclosure is titled AI Use Statement rather than AI Disclosure Statement.
- The submission is anonymised and carries line numbers.

I found no breach of a mandatory requirement. The abstract goes beyond the guidance of ideally four to six sentences (W7).

Followability (card focus 3). My configuration card was concerned that Theorems 5.1 and 5.2 are stated in full only in the appendix. In fact, the main text states both with their hypotheses and conclusions. The appendix versions add well-posedness and the corollaries for label averaging and negative guidance. The main text also states Theorems 5.3 and 5.4 and Proposition 5.5 in full, with proof ideas for 5.3 and 5.4. Each main-text result points to its proof, directly or through App. A.3, supported by a notation table (Table 3) and a proof roadmap (Table 4).

The friction lies elsewhere, and it slows verification without preventing it, hence warn:
- Numbered main-text results are stated only in the appendix but cited by sub-part.
- Some advertised claims are formally stated only in the appendix.
- The abstract is too dense for a first reading.
- Symbols are overloaded in a main-text table.
- The paper depends on an extended version in the supplementary material.

These are W6 to W9.

### S1: The delta against the closest prior results is stated in the main text and tabulated
**Evidence Anchor**: table: Table 8 (App. C.1) — rows Liu & Zuazua (2026, Thm. 2.5), Jiang & Ma (2026, Thms. 4.2–4.3), the deduction from them, and This paper (Thms. 5.1, 5.2(c), 5.3, 5.4)

Contribution 3 separates what follows from prior work from what is new. App. C.1 writes out the deduction instead of asserting it, and Table 8 gives the dynamics, assumptions and conclusion of each prior result. Pinning arXiv versions and theorem numbers is good practice in a field that moves through preprints.

### S2: A crisp, new boundary between reweighting and blending
**Evidence Anchor**: equation: Eq. (7) with Proposition 5.5(c), §5.3 and §5.5 — the tie of the conjunction attracts exactly when w exceeds wc = 1/sinh²B

The sign rule is a statement a reader can remember and reuse: a blend at a two-atom tie needs a subtracted field with intermediate log-odds. The closed-form threshold, wc ≈ 4e^{−2B}, has the same quality. Corollary C.15 extends the threshold to every training set, and Theorem 5.4 replaces it with a spectral test in higher dimension. Together they answer, for signed combinations, the endpoint-selection question that Liu & Zuazua leave open.

### S3: Scope is stated honestly and repeatedly
**Evidence Anchor**: text: §1, p. 1 "We ask a question about the regression target, not about a trained model"; §9, p. 8 "These statements concern the regression target, not what a trained sampler returns."

The paper never presents statements about the exact field as statements about trained samplers. It flags that some mass stays near a tie at a positive cutoff. Its Limitations section lists the schedules it does not cover, nonhyperbolic profiles, numerical proxies and the small scale of the experiments.

### S4: Navigation devices make a large body of results tractable
**Evidence Anchor**: table: Table 1 — one row per intervention and one column per regime (positive priors, hard identifying labels, hard shared labels), each cell citing its result or marked as not covered

Table 1 shows at a glance what is proved where and what is open. The boxed two-step template (S1)/(S2) explains how all the positive results are proved. Tables 3 and 4 give the notation and a proof roadmap.

### S5: The figures carry the main phenomena
**Evidence Anchor**: figure: Figure 2(b) — exact-flow midpoint probabilities for B = 1, 2, 3 collapse onto the near-threshold law just above wc

Figure 1 shows on one configuration how guidance and conjunction differ. Figure 2 shows the pitchfork at wc and the linear onset of the blend probability. Both are legible and cited where they are used.

### W1: The new results live in a regime that no deployed pipeline uses, so their consequence for ICML readers is thin
**Severity**: Major
**Evidence Anchor**: text: §1, p. 2 "guides or composes such labels across records" and "that set our thresholds have no measured deployed value"
**Confidence**: 4 — area-chair competence in the theory of flow and diffusion samplers; significance is this seat's remit, and I checked the facts about the regime in §1, Table 1 and App. A.1

The headline results (Theorems 5.3–5.4, Proposition 5.5, Corollary C.15) need strictly positive priors, which arise from label noise on identifying labels. They apply only to recipes that average, guide or compose such labels across records. The authors state that no deployed pipeline does this. App. A.1 adds that B has no direct analogue for class or text conditioning.

In the regime where compositional generation is actually deployed, hard conditioning on shared class or text labels, Table 1 gives only a local result. Theorem B.7 shows that the conjunction charges a two-class tie for every w ≥ 0, with no global result, and the row for three or more fields is empty. The practice-like recipe that the paper does place in this regime is single-condition guidance on a noise-augmented label, fixed or switched on at a set time (the Gaussian-noise arm of Somepalli et al., 2023a, in App. A.1). Theorem 5.2 covers it, but its fixed-strength core is prior work, and its extension to bounded-variation schedules is the paper's main novelty that bears on practice. The blend results, the paper's main theoretical novelty, have no deployed counterpart. A reader can therefore claim the threshold and the sign rule only for a stylised recipe.

Minimum remedy: say this in the introduction and the conclusion. Lead the significance case with what is new and usable: the answer to the open endpoint-selection question, and the consequence in A.1 that reductions in copying under label noise or early-withheld guidance do not come from the limiting target. Stronger option, at substantial cost: a global result for the conjunction under shared hard labels, or a measured B in a pipeline that composes per-record conditioning signals.

### W2: Nothing transfers quantitatively from the exact field to a trained sampler
**Severity**: Minor
**Evidence Anchor**: text: §6, p. 7 "so the atom-versus-blend dichotomy of Section 5 does not survive regular approximation"
**Confidence**: 4 — checked §6, §7, Table 2 and the statement of Proposition D.1

Contribution 4 rests on two things. One is a property the paper itself calls standard: a regular network has no endpoint atom. The other is negative evidence. Standard velocity MLPs miss the blend at every guidance strength, and networks reach the basin in more than one seed only with an input centred at a tie known in advance (Table 2). The paper gives no bound linking the exact-field thresholds to the finite-cutoff mass of a learned sampler. It also notes that the mass near a tie at a positive cutoff is not bounded uniformly in h. Because the paper does not claim transfer, this limits significance rather than overclaiming.

Minimum remedy: present item 4 as a scope result and a limitation rather than a contribution. Stronger option: a stability statement for fields close to the exact one near a tie, or a trained sampler without an oracle input whose mass near the midpoint tracks wc.

### W3: The line between prior and new results for Theorems 5.1–5.2 seems drawn to the authors' disadvantage
**Severity**: Minor
**Evidence Anchor**: text: §5.1, p. 4 "whose fixed-strength core follows from prior work (Section 2)"
**Confidence**: 3 — checked App. C.1 and the statements of the two cited theorems in the pinned arXiv versions; did not look for another route

The main text attributes the fixed-strength core of both theorems to Jiang & Ma with Liu & Zuazua. The deduction in App. C.1, however, is written only for w+ = 1 + w ≥ 1, and Table 8 accordingly records it for fixed w ≥ 0. In Jiang & Ma (version 2, Theorem 4.2), the path-integral factor is exp(−½ω(ω − 1)·I) with I ≥ 0. For convex weights ω ∈ (0, 1), this factor is at least one, so the uniform bound that C.1 relies on is unavailable. Liu & Zuazua (version 2, Theorem 2.5) prove that every trajectory converges, but they do not prove that mixtures end on an atom from almost every initial point. So convex two-field mixtures, that is c ∈ (0, 1) in Theorem 5.2(a) or a two-point Π in Theorem 5.1, seem not to follow from the cited results.

Remedy: state exactly which cases the deduction covers. If convex mixtures are new, say so in Contribution 3.

### W4: The main text's positioning of the closest work is circular and rests on preprints that keep changing
**Severity**: Minor
**Evidence Anchor**: text: §2, p. 3 "Besides the fixed-strength results of Section 1 (Appendix C.1)"
**Confidence**: 4 — read §1, §2, §5.1, App. A.2 and C.1, and the arXiv records of the two preprints

§5.1 sends the reader to Section 2 for the prior work, and Section 2 sends them back to Section 1 and App. C.1. Only the appendix (A.2, and Table 8 in C.1) says what the closest results leave open: they cover two laws only, and which equilibria are reached is open. That is exactly the gap the three-field results fill. The positioning also rests on unrefereed preprints whose versions change. Liu & Zuazua changed their title between versions 1 and 2. Jiang & Ma posted a version 3 under a new title on 9 December 2026, after the version the paper pins.

Remedy: add two sentences to Section 2 stating what each closest result proves and what it leaves open, and re-check the pinned theorem numbers against the current versions before the deadline.

### W5: The abstract, contributions and conclusion omit the restriction to the deterministic flow
**Severity**: Minor
**Evidence Anchor**: absence: Abstract, §1 (Contributions and What the answer changes) and §9 — expected a statement that the results concern the deterministic flow and not stochastic samplers; checked the Abstract, §1, §9, §8 and the Impact Statement, where it appears only in §8 and the Impact Statement
**Confidence**: 5 — text search of the main text

On card focus 4, the qualifiers exact field and t → 1 are stated consistently. Stochastic samplers are common in diffusion models, yet a reader from that field learns only in the Limitations section that the results do not cover them. Remedy: add the qualifier to the first sentence of the abstract and to the conclusion.

### W6: Several advertised claims and cited results are stated only in the appendix
**Severity**: Minor
**Evidence Anchor**: text: §5.1, p. 5 "Strict positivity of the priors is essential. By Fact 4.1(b)(i),"
**Confidence**: 4 — counted the main text's pointers into the appendix and compared App. A.3 with the main-text statements

The 2027 author instructions leave it to reviewers whether to open the appendix, and ask that material critical to evaluation be in the main body. This paper falls short of that in several places:
- Fact 4.1 and Theorem 4.2 carry main-text numbers but are stated only in App. A.3, while the main text cites their sub-parts.
- The formal statements behind three advertised claims are only in the appendix: negative prompts (Proposition C.8), the critical case w = wc that makes the threshold exact (Theorem C.14, Corollary C.15) and hard conditioning (Theorems B.5, B.7).
- Proposition 5.5 has no proof idea beyond the identity in its part (a).
- Pages 1–8 point into the appendix more than fifty times, while roughly two-thirds of a page goes to Theorems 5.1–5.2, whose fixed-strength core is prior work.

Remedy:
- State Corollary C.15 and Proposition C.8 in the main text.
- Add a two-line idea for Proposition 5.5.
- Either state Fact 4.1 and Theorem 4.2 in the main text or renumber them as appendix results.
- Recover the space from §§5.1–5.2 and the numerical detail of §7.

### W7: The abstract is too long and too technical for a first reading
**Severity**: Minor
**Evidence Anchor**: text: Abstract, p. 1 "In any dimension, eigenvalue signs decide, at each nondegenerate profile (a rescaled limit of the approach to a blend)"
**Confidence**: 5 — counted its sentences against the ICML 2027 author instructions

The abstract has eight sentences and about 270 words. That exceeds ICML's guidance of ideally four to six sentences, and the abstract runs into the second column of page 1. It introduces profiles, face conditions and log-odds ±2B before defining any of them.

Remedy: keep the question, the reweighting result, the sign rule with its threshold, the contrast with hard conditioning and the caveat about learned networks. Move the spectral criterion and negative prompts to the introduction.

### W8: B and wc change meaning between configurations, including within Table 2
**Severity**: Minor
**Evidence Anchor**: table: Table 2 — the two-atom rows read B as half log-odds at the tie while the triangle rows read it as the prior log-weight of the favoured vertex, and the caption defers the latter to "Triangle B: appendix Table 3"
**Confidence**: 5 — compared Table 2 with Table 3 and §5.5

B has three meanings:
- the half log-odds B(p) in (12);
- u0ℓ/h² in Theorem 5.3;
- on the triangle and the simplex, the prior log-weight of the favoured vertex, with half log-odds B/2 at an edge.

Likewise, wc is 1/sinh²B for two atoms but (1 − m²)/m² for the triangle. A reader of Table 2 in the main text cannot compare its rows without App. A.

Remedy: use a distinct symbol for the vertex weight, and give the triangle's wc in the caption.

### W9: Some supporting propositions exist only in an extended version in the supplementary material
**Severity**: Minor
**Evidence Anchor**: text: Reproducibility statement (App. A), p. 16 "are stated and proved in the extended version in the supplementary material"
**Confidence**: 4 — read the reproducibility statement, App. F.2 and the 2027 instructions on supplementary material

The floating-point checks of App. F.2 rest on a per-source trapping test, a post-handoff envelope and a retention rule. These are Propositions F.4 and F.10–F.12 of a second document, which has its own numbering and a concordance, and they are not in the 87-page paper. ICML 2027 publishes no supplementary material with the camera-ready version, so these propositions would drop out of the archival record. Internal artefact paths also appear inside proof sections, for example in App. C.9. The paper labels the checks concerned as uncertified or floating point, so no main claim depends on them.

Remedy: fold the needed statements into the appendix, and keep artefact paths in the reproducibility statement.
