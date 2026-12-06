contract_role: da

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: block
trigger: "A headline claim relied on for the contribution is stronger than what the proofs or checks establish"
block_class: repairable

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

Core thesis as I read it. For the exact (closed-form) conditional flow-matching field with strictly positive priors on a common finite support, positive mixtures, guidance (fixed or bounded-variation schedules) and every fixed affine combination of two fields end on the training atoms almost surely (Thms 5.1, 5.2), while a signed combination of three fields, instantiated as the conjunction of compositional generation, can put positive probability on an off-atom blend (Thm 5.3 exactly above wc = 1/sinh^2 B for two atoms; Thm 5.4 spectral criterion; Prop 5.5 sign rule requiring a subtracted intermediate field). The mathematics is carefully hedged, the numerical layer is unusually honest about what is a proxy and what is certified, and the limitations section concedes most of the obvious attacks. My challenge is therefore not to the theorems but to the way the headline compresses them.

Strongest counter-argument 1 (the headline names the wrong class). The contribution list, Figure 3 caption and Conclusion all say that, with positive priors, composition is the only intervention in the map that leaves the training set. The theorems do not say this. What Thm 5.2 and Prop 5.5 establish is a sign rule on the number and signs of combined fields: two fields never blend, three or more can, and only if a field with intermediate restricted log-odds is subtracted. Composition (the conjunction) is one instance. The paper's own computation in the signed-combinations paragraph of Appendix F.2 (and Figure 7a, Table 6 row "can blend") shows a second instance that is not a composition of conditions at all: a positive prompt for a plus a milder negative prompt that also favours a, over an unconditional base, sends probability 0.316 to the midpoint. That is ordinary negative prompting with an unconditional base, which practitioners use far more than conjunctions. So the headline both overstates (composition is not the only route) and mislocates the mechanism (it is subtracting an intermediate field, not composing conditions). The same example also contradicts the explanatory gloss in Appendix A.1 that the blend arises for conditions that conflict at a tie, favouring different examples: in the 0.316 recipe both prompts favour the same atom. Section 5.5's version of that sentence is correctly restricted to conjunctions, but the A.1 version is stated generally. A further, smaller inconsistency: Table 1 itself lists endpoint noise, which moves the endpoints off the atoms for any priors, so "the only intervention in this map" is false of Table 1 read literally. The repair is a scoped restatement (e.g. "among combinations of exact fields with constant coefficients, leaving the atoms requires three or more fields with a subtracted intermediate one; the conjunction and some negative-prompt recipes qualify"), propagated to the abstract, contribution 1, Figure 3, Section 9 and the Impact Statement. No proof changes. This is why I score D3 block, repairable, and not fatal.

Strongest counter-argument 2 (the "worst-case reference" is asserted, not argued). The introduction addresses a data holder who evaluates the exact field as a worst-case reference, and A.1 repeats that the holder can rank the records the exact field returns "as a worst-case reference". Nothing in the paper shows that the exact field bounds anything about a trained sampler: Section 6 gives no bound for fields near the exact one, Prop D.1 shows regular learned fields have no atoms at all, A.1 concedes neither ranking transfers to the trained image networks, and the label-bottleneck runs in Appendix F.2 report that a learned single-label-guidance network places 0.92 of its sources at the midpoint in one seed, where the exact field (a two-field combination, Thm 5.2) ends on the atoms almost surely. The paper's own evidence therefore shows the exact field is neither an upper bound on blending nor demonstrably an upper bound on per-record replication. "Worst case" should be dropped or replaced by "reference", or an argument supplied.

Strongest counter-argument 3 (parsimonious rival account of the blends). A simpler reading of Sections 5 to 7 is that the blends are a property of an infinitely stiff boundary layer: they need a spatial Lipschitz constant of order eps^-2 near the tie, stiff integration, and a known tie location; Prop D.1 removes them (and the atoms) from every regular field; standard velocity networks reach 0.000 in every Table 2 cell; fixed-step explicit samplers leave the attracting tie. On this reading the atom-versus-blend dichotomy is a statement about the t to 1 limit of a regression target that no sampler realises, and the motivating inference ("a network is fitted to the exact field, so the answer says which interventions change that target") is valid but nearly empty for memorisation practice. The authors largely concede this (abstract, Section 6, Limitations, Conclusion), so it is not a coherence failure; but it caps the significance the framing can claim and is the main reason I would expect an ICML referee to question why the dichotomy matters. Stating explicitly which conclusion a reader should draw for trained samplers, given Prop D.1, would help.

Minor points (not tabled). (i) The abstract says a spectral test "decides" in any dimension at hyperbolic profiles; Thm 5.4(c) needs every profile hyperbolic plus the face condition, and nonhyperbolic profiles occur exactly at the thresholds; "decides, under a face condition, when all profiles are hyperbolic" is accurate. (ii) Section 7 presents the RK4 stress test (Table 13) as evidence while stating it cannot fail; it should be labelled a sanity check, not evidence. (iii) The CIFAR-10 blends (Figure 1d, Section 7) use a bandwidth tuned per pair so that B = 1 and pairs selected to satisfy the face condition; with one global bandwidth the configuration is "not computed". These runs illustrate the two-atom theorem embedded in d = 3072; they do not show that a realistic label-noise setting blends, and Figure 1(d) should not be read as such. (iv) Two of four contributions (Thms 5.1, 5.2 at fixed strength) follow from cited prior work, as the paper says; the novelty rests on mixing measures, schedules and the three-field results. (v) Every proof and most numerics sit in an 84-page appendix; whether the 8-page main text carries the claims is for the EIC and methodology seats, but the main text does state each theorem fully enough to evaluate the argument.

#### CRITICAL

| # | Finding | Evidence Anchor | Confidence |
|---|---------|-----------------|------------|

#### MAJOR

| # | Finding | Evidence Anchor | Confidence |
|---|---------|-----------------|------------|
| M1 | Headline thesis that composition is the only intervention leaving the training set is contradicted by the paper's own non-compositional positive-plus-milder-negative-prompt recipe that blends with probability 0.316; the theorems support a sign rule on three or more fields, not a composition-specific claim. Requires scoped restatement in abstract, contributions, Fig. 3, conclusion, impact statement. | text: Sec. 9 line 438 "composition is the only intervention in this map that" vs App. F.2 line 3933 "gives 0.316" | 5 (direct reading of theorem statements and reported numbers) |
| M2 | Explanatory claim in App. A.1 that blends arise for conditions that conflict at a tie, favouring different examples, is false in general: in the 0.316 recipe both prompts favour the same atom; only the sign pattern of Prop 5.5 is necessary. | text: App. A.1 line 802 "The blend arises for conditions that conflict at a tie" | 4 (follows from Prop 5.5 and reported recipe; Sec. 5.5 version is correctly scoped) |
| M3 | The exact field is offered to a data holder as a worst-case reference, but no argument bounds learned samplers by it; the paper's own learned single-label-guidance run blends (0.92 in one seed) where the exact field provably ends on atoms. | text: Intro line 030 "to a data holder who evaluates the exact field as a worst-case" and App. F.2 line 4208 "one seed places 0.92 of its sources at the midpoint" | 4 (reported results; interpretation of worst-case is mine) |
| M4 | Rival account: blends are an artefact of an eps^-2-stiff boundary layer that Prop D.1 removes from every regular field and that standard networks never reach (Table 2), so the dichotomy that structures the paper has little established bearing on memorisation in samplers; significance framing should state this consequence explicitly. | text: Sec. 6 line 363 "atom-versus-blend dichotomy of Section 5 thus does not" | 3 (significance judgement; paper partly concedes it) |

