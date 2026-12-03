contract_role: da

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "Secondary claims overreach their supporting results, the main text leaves a logical dependency implicit or deferred, or a plausible rival explanation is left unaddressed, while the core thesis still follows from the evidence."

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Calibration Status

`NOT_CALIBRATED`

Seat reports always emit NOT_CALIBRATED: the final panel topology is not knowable until every seat has completed. No criteria binding was resolved for this panel, so this card makes no claim of conformance with formal ICLR criteria.

### Scope of this stress test

I read the full main text (pages 1 to 10 of the extraction), the broader-impact, AI-use and reproducibility statements, and in the appendices the proof of Lemma C.4 and the guidance case of Theorem 5.2 (Appendix C.5), the stress-test and positive-control description (Appendix F.2), the learned-composition and CIFAR-10 protocols (Appendix F), Table 6 and the opening of Appendix A.4. I also checked two load-bearing scalar claims numerically in a scratch script: (i) the slope at the tie of the symmetric two-atom conjunction, which turns negative exactly at w equal to 1/sinh^2 B (verified at B = 0.5, 1, 2 just below and just above the threshold), and (ii) Proposition 5.5(b) on 2,513 random three-prior configurations satisfying its sign hypothesis, none of which produced a profile with negative slope. I did not check every proof line in Appendices C.6 to C.8 or D.

### Genuine strengths (brief)

The core theorems are carefully scoped and, where I checked them, correct. The two-field argument in Appendix C.5 is clean: the identity that splits the guided covariance trace into a squared guided mean minus a nonnegative cross term for w at least 0 explains exactly why two fields cannot blend and why a third signed field can. The paper is also unusually candid about its limits: the abstract itself says that trained networks miss the blends and that hard conditioning is not covered, and the appendix reports a positive control showing that its own fixed-step stress test cannot detect an attracting tie. My challenges are therefore not about whether the stated theorems hold, but about whether the paper's framing and the question in its title are carried by them.

### Strongest counter-argument

The title asks which interventions keep a conditional flow on its training set, and the paper answers for the exact empirical field: everything except a signed three-field conjunction keeps the endpoints on the atoms, almost surely. A sceptic would reply that this dichotomy is a property of a singular object that nothing in practice realises, and that it does not survive any of the three steps between the theory and a deployed sampler. First, the paper's own Proposition D.1 shows that any learned field with an integrable Lipschitz bound has an atomless endpoint law; so for every network the answer to the title question is "none of them", whatever the intervention, and the atom-versus-blend distinction collapses. No stability or finite-cutoff result tells us that a near-exact network puts near-blend mass where the exact field puts a blend atom, and the Limitations section concedes that no bound on near-tie mass at a positive cutoff is given. Second, even for the exact field the blend basins are reached only with stiff integrators and stopping rules taken from the proofs; fixed-step explicit samplers eject trajectories from the attracting tie. Third, the regime in which the result is non-trivial is Gaussian label noise with identifying continuous labels, whereas classifier-free guidance and compositional generation are trained with hard conditioning and condition dropout. In that regime the paper itself shows that an unguided average of two conditional fields already sends every source to the weighted average of the atoms (equation 11), and a one-line slope computation at the tie suggests that the hard-conditioning conjunction attracts for every w at least 0. On this reading the headline threshold wc is not a discovery about composition but a description of how much label-noise smoothing suppresses a blend that is trivially present in the deployed regime; as B grows, wc tends to 0, which the paper itself notes. Empirically the trained velocity networks reproduce no blend at any guidance strength, and trained image networks do not even follow the label-noise reference of Theorem 4.2. The taxonomy of Table 1 therefore has no demonstrated predictive content for any sampler a practitioner runs, and the paper's practical readings (replication guarantees, the reconstruction of one record from a midpoint and another record) rest on the exact field alone.

### Logic-chain assessment for D3

The theorems prove what the theorem statements say. The coherence gap is in the bridge sentences that give the theorems their motivation. The introduction asserts that because the exact field is what a network is fitted to, the answer says which interventions change what the model is asked to produce. That inference needs a continuity property of the endpoint law in the field, and Proposition D.1 shows the opposite: endpoint atoms are destroyed by every regular approximation. The conclusion and Section 5.5 then identify Theorem 5.3 with the conjunction of compositional generation, which requires the label-noise positive-prior regime that compositional generators do not use. Both inferences are hedged in the abstract and the Limitations, so the core thesis (a statement about exact fields with positive priors on a common support) still follows; that is why I score D3 warn rather than block. A block would be warranted if the abstract claimed transfer to trained samplers, which it does not.

### Ignored alternative explanations or paths

1. The threshold as a smoothing artefact. Under hard conditioning the conjunction appears to blend at every nonnegative guidance strength (the hard average contributes a constant to the profile equation and the subtracted unconditional field contributes slope minus w at the tie). If so, label noise does not create the blend; it delays it. The paper leaves this case uncovered rather than settling it, although it is the deployed one and seems tractable with the paper's own tools.
2. A quantitative alternative to the atom dichotomy. The practically relevant quantity is the mass within a small distance of a tie at a positive cutoff, for exact and near-exact fields. A result of that form would survive Proposition D.1; the almost-sure endpoint support does not.
3. State-dependent composition. The paper notes that the AND operator of Skreta et al. steers towards equal-density points, which are exactly the ties, and may reach them more easily; its results cover constant weights only. The most practically relevant composition rule is thus outside the analysis.

### Minor issues (not decision-bearing alone)

- Section 7 opens with the statement that exact-field computations agree with every theorem. For the theorems that exclude blends, the agreement comes from a fixed-step RK4 stress test that, per the paper's own positive control, cannot detect an attracting tie; agreement with those theorems is uninformative. The paper says so in the next clause, but the opening sentence overstates the evidential weight.
- The d = 3072 CIFAR-10 evidence hands each source over to the two-atom reduced field and then classifies supercritical and subcritical cases with tests derived from Theorem 5.3. What the experiment independently shows is that full-field trajectories reach a pair handoff; the reported midpoint fractions are partly theory-derived.
- The privacy reading in Section 1 (an adversary holding one record recovers the other from an exact midpoint) requires an exact midpoint, which exists only for the exact field at t equal to 1 under stiff integration; it should be framed as a property of the exact field only.
- The main text leans on appendix-only objects for claims it states (Table 6, Figure 5, Remark C.6, Example A.1, the statement of Proposition D.1). A reviewer who reads only the nine pages must take the sign rule's tightness and the face condition on trust.

### Missing stakeholder perspectives

- Practitioners who run fixed-step samplers with hard-conditioned, dropout-trained guidance: the regime and solvers they use are the ones the analysis excludes.
- Privacy auditors: the paper addresses them directly but gives them no test they can run on a trained model.

### Unexamined premise

The paper assumes that the support of the endpoint law at t equal to 1 is the right notion of "staying on the training set". For every regular field this support has no atoms at all, and every practical sampler stops before t equal to 1, so the premise selects a quantity that distinguishes interventions only for the exact field. Whether the interventions differ in the probability of landing near a training example at a practical cutoff is the question practitioners would ask, and the paper's dichotomy does not answer it.

#### CRITICAL

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|

#### MAJOR

| # | Dimension | Issue Description | Evidence Anchor | Confidence | Field-Norm Boundary | Evidence-Crossing Rationale |
|---|-----------|-------------------|-----------------|------------|---------------------|-----------------------------|
| M1 | Logic chain / overgeneralisation | The bridge from exact-field theorems to what interventions ask of a model is unsupported: Proposition D.1 shows every field with an integrable Lipschitz bound has an atomless endpoint law, so the atom-versus-blend dichotomy is not stable under approximation, and no finite-cutoff or near-exact-field bound is given. Remedy: either prove a quantitative near-tie mass statement for approximate fields at a positive cutoff, or rescope the introduction and title so the question is explicitly about the exact field. | text: Section 1, line 036 "The exact field is the object a trained network is fitted to" | 4 - read the main text and Section 6, checked the stated scope of Proposition D.1 | | |
| M2 | Rival explanation / scope | The non-trivial threshold exists only under strictly positive priors (Gaussian label noise), while compositional generation and CFG are trained with hard conditioning, where an unguided two-field average already blends every source (eq. 11) and the conjunction plausibly blends at every w at least 0. The threshold may describe how label noise delays a blend rather than where composition leaves the training set. Remedy: settle the hard-conditioning conjunction, or state that the headline applies only to label-noise conditioning. | text: Section 1, line 045 "Positivity is essential: under hard conditioning (h = 0), the regime in which classifier-free" | 3 - own slope computation at the tie, not a full proof of the hard case | | |
| M3 | Evidence gap / so-what | The intervention taxonomy has no demonstrated predictive value for trained samplers: standard velocity networks reach no blend at any strength, the only learned blends need an input centred at a tie known in advance, and the appendix reports trained image networks do not follow even the label-noise reference. Remedy: report a learned-model setting without oracle tie information in which the taxonomy predicts behaviour, or reframe the paper as a theory of the exact field. | table: Table 2, velocity column, 0.000 at 2wc and 5wc against exact 0.406 and 0.878 | 4 - direct reading of Table 2 and Appendix A.4 | | |
| M4 | So-what / incremental contribution | Much of the reweighting half is, by the paper's own account, a consequence of prior convergence results at fixed strength; the genuinely new blend result reduces to a scalar tanh profile at a two-atom tie, and the explicit any-dimension threshold needs a common equilibrium that holds in symmetric configurations. The paper should argue why mixtures and bounded-variation schedules are non-trivial extensions and what the general-position case adds. | text: Section 1, line 096 "this follows from Jiang & Ma (2026) with Liu & Zuazua (2026)" | 3 - judgement of significance, theorems themselves verified only in part | | |
