## Contract Paraphrase

D1 (methodology_rigor) asks whether the design of the study, the way data and runs are handled, the statistical reporting and the material offered for reproduction reach the level a reviewer in this field expects. From a domain-accuracy standpoint I read it as the companion question to mine: the setup behind any empirical or numerical claim must be documented well enough that a specialist could rerun it. It belongs to the methodology seat, and I will not score it.

D2 (domain_accuracy) asks whether the claims agree with what the field currently knows, whether earlier work is described faithfully, and whether the technical vocabulary and the cited results are stated without error. For a theory paper on conditional flow matching and diffusion-type generative models, this means checking that standard objects (the conditional and marginal velocity fields, the regression target, guidance schemes, composition operators, memorisation and generalisation notions) are defined in the accepted way, that attributions of prior results go to the right sources with the right hypotheses, and that the novelty claims stand against the closely related literature. This is the dimension I own and score.

D3 (argumentative_coherence) asks whether the central thesis holds together, whether the evidence actually carries the claims made from it, whether any fallacy undermines the main argument, and whether every premise a core claim rests on is supported. From my angle, a domain error in a premise would surface here as a coherence problem too, but the scoring sits with the devil's advocate and methodology seats.

D4 (cross_disciplinary_relevance) asks whether a reader from a neighbouring area can follow the framing, definitions and implications, and whether claims that reach across fields are backed. Precise, standard terminology, which I check under D2, helps here, but this dimension is scored by the perspective seat.

D5 (writing_and_structure) asks about organisation, clarity of exposition, the quality of figures and tables and adherence to the venue's conventions. Errors of terminology I flag under D2 may also bear on clarity, but scoring belongs to the editor seat.

D6 (venue_fit_and_contribution) asks whether the work suits the configured venue and makes an original and significant contribution for its audience. My D2 audit of how prior work is represented informs originality, but the overall fit and significance judgement is the editor seat's to score.

## Scoring Plan

### D2: domain_accuracy

dimension_id: D2
what_to_look_for: Correct definitions of standard flow-matching and diffusion objects (conditional vs marginal velocity, the closed-form regression target under an empirical data distribution, classifier and classifier-free guidance, product or mixture composition); theorem hypotheses that match the cited sources; faithful attribution of known results such as memorisation of the exact empirical-target solution; coverage of closely related recent work on guidance, composition and memorisation; and numerical or experimental statements that agree with the field's known behaviour.
what_triggers_block: A load-bearing technical claim or prior-result attribution is stated incorrectly or with hypotheses that differ from the source in a way that changes a main conclusion, or a directly overlapping prior result is omitted so that a stated novelty claim is not supported, and the defect is repairable by correction, restriction of scope or repositioning.
what_triggers_warn: Isolated terminology slips, imprecise or incomplete attributions, missing citations to relevant but non-overlapping work, or under-qualified statements about known behaviour that do not change any main conclusion.
what_triggers_fatal: The central result is already established in prior literature under the same or weaker assumptions, or rests on a domain-level factual error (for example a misidentified regression target or a misstated property of guidance or composition) that invalidates the core claim and cannot be fixed without a different paper.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
