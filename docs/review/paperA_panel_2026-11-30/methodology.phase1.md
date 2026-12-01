## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by methodology): for a theory paper, rigor means that every theorem's hypotheses are stated and actually used in its proof, that constants are chosen in a non-circular order, that every proof step proves what its title claims, and that any numerical experiment offered as a test of the theory uses an integrator, tolerance, stopping rule and endpoint classification tight enough that the experiment could have falsified the claim. Reproducibility means the code, seeds, grids and tolerances are reported well enough for an independent rerun.

D2 (domain_accuracy, mandatory, owned by domain): from a methodology viewpoint, this asks whether the domain facts the analysis rests on (prior results on the exact empirical field and its memorisation behaviour) are stated correctly, so that the methods are measuring the right object. I do not score it.

D3 (argumentative_coherence, mandatory, owned by the devil's advocate, methodology also eligible): the chain from definitions through lemmas to theorems to the headline claims must hold without gaps; a conclusion must not be stronger than what the proofs and experiments deliver, and no step may assume what it later concludes.

D4 (cross_disciplinary_relevance, high): definitions and implications should be usable by readers from adjacent fields such as dynamical systems or numerical analysis, with interdisciplinary claims substantiated. I do not score it.

D5 (writing_and_structure, normal): organisation, clarity of exposition, figures and tables, and venue conventions. Methodologically this matters only insofar as proof layout lets a reader check each step. I do not score it.

D6 (venue_fit_and_contribution, mandatory): fit to the configured venue and the originality of the contribution. I do not score it, and with no venue criteria bound I make no venue-fit claim.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: hypotheses of each theorem invoked where needed in its proof; explicit, non-circular order of choosing constants (small parameters, radii, horizons) in invariant-manifold and spectral arguments; every hidden constant in a bound either given or shown independent of the quantities it must dominate; numerical integrator, step control, tolerances, stopping rule and endpoint classification justified against the theorem's quantitative scale; reproducibility details (code, seeds, grids, tolerances).
what_triggers_block: a proof step that depends on a constant chosen later or on an unstated constant whose independence from the controlled quantities is required but not shown, so a main theorem is not established as written but could plausibly be repaired; or a numerical test whose tolerance or classification is too coarse to distinguish the predicted outcomes.
what_triggers_warn: proofs are correct in substance but leave constant-ordering, unnamed constants, or step titles looser than the step proves, or numerical settings and reproducibility details are under-reported without undermining the stated conclusions.
what_triggers_fatal: a main theorem's proof contains an error that cannot be repaired without changing the statement (a hypothesis is missing and the result is false without it, or a counterexample exists), or the numerical evidence offered as confirmation is systematically produced by the method itself rather than the dynamics.

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: whether headline claims in abstract and conclusions match the exact scope of the theorems (assumptions, genericity, limits taken), whether step titles and section claims overstate what is proved, and whether experiments are presented as evidence only for what they can test.
what_triggers_block: a headline claim relies on a statement not proved in the paper (for example a generic or measure-theoretic statement asserted beyond what the theorems give) and the central thesis needs that statement.
what_triggers_warn: individual step titles, remarks or summary sentences claim somewhat more than is proved, or scope qualifiers are dropped in places, while the central thesis remains supported.
what_triggers_fatal: the central thesis is contradicted by the paper's own theorems or experiments, or the argument is circular at its core.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
