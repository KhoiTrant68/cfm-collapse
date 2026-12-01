## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by me). For a theory-of-generative-models submission, methodological rigour means two things: the formal results must be correctly stated and proved under explicit, checkable hypotheses (including boundary cases such as singular drift at the terminal time, behaviour near point masses, and the genericity or measure-zero exceptions that almost-sure statements rely on), and every numerical or learned-model experiment offered as support must be designed so that it actually tests the stated result, with reported solver settings, seeds, repetition counts, uncertainty estimates, and enough detail (code, configurations) for an independent group to reproduce it.

D2 (domain_accuracy, mandatory, owned by the domain seat). The paper's statements about flow matching, diffusion-model memorisation and related theory must match the current literature, credit prior results correctly, and use the field's terminology without error. I do not score this dimension, but a methodological flaw that rests on a misstated prior result would be reported through D1 or D3.

D3 (argumentative_coherence, mandatory, owned by the devil's advocate, eligible for me). The central thesis must follow from the evidence offered: theorems must support the informal claims built on them, experimental conclusions must be scoped to the settings actually run, and the narrative must not stretch a result proved for an idealised object into a claim about trained networks or larger data without a bridging argument.

D4 (cross_disciplinary_relevance, high, owned by the perspective seat). Definitions and implications should be legible to adjacent readers (e.g. dynamical-systems or optimal-transport researchers and ML practitioners), and any claim reaching outside the core field should be substantiated. Not scored by me.

D5 (writing_and_structure, normal, owned by the EIC). Organisation, clarity, figures and tables, and conformance to the venue's format conventions (including page limits for a conference main text). Not scored by me.

D6 (venue_fit_and_contribution, mandatory, owned by the EIC). The work must fit a top ML conference readership and make an original, significant contribution. Not scored by me.

## Scoring Plan

### D1: methodology_rigor
dimension_id: D1
what_to_look_for: Complete hypotheses for each main theorem with proofs that handle the terminal-time singularity, neighbourhoods of atoms, and the exceptional null sets behind almost-sure claims; numerics with stated ODE solver, tolerances, step counts, seeds, repeat counts, basin-estimation protocol, and uncertainty; learned-model experiments with controls, baselines, and released code or configurations.
what_triggers_block: A main theorem whose proof has a repairable gap or an unstated hypothesis needed at a boundary case, or experiments whose design (solver error, sample size, missing controls, missing variance) cannot distinguish the claimed effect from numerical or training artefacts, fixable within a revision cycle.
what_triggers_warn: Proofs that are correct in substance but omit routine regularity or measurability details, or experiments that are adequately designed but under-report settings, seeds, or uncertainty so that reproduction would require guesswork.
what_triggers_fatal: A central theorem is false as stated (counterexample within its hypotheses) or its proof fails irreparably, or the headline experimental evidence is invalid by construction so that no reported result tests the claimed mechanism.

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: Whether each informal claim in abstract, introduction and conclusion is backed by a specific theorem or experiment with matching scope, and whether extrapolations from idealised fields or low dimension to trained networks or image data are explicitly bridged or explicitly flagged as conjecture.
what_triggers_block: A headline claim that rests on an unbridged extrapolation (from the exact empirical field to trained networks, or from low dimension to image data) presented as established, or internal inconsistency between theorem statements and how they are used later.
what_triggers_warn: Overstated wording in summaries or conclusions relative to what was proved or run, or scope caveats present but buried where a reader of the main text would miss them.
what_triggers_fatal: The central thesis is contradicted by the paper's own theorems or experiments, so the argument cannot stand even after rewording.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
