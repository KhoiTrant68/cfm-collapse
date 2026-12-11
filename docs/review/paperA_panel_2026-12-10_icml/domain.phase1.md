## Contract Paraphrase

D1 (methodology_rigor). The design of whatever computational or empirical work accompanies a theoretical submission, how its data are handled, how variability and uncertainty are reported, and whether a reader could reproduce it, must reach the bar that peer reviewers in this field apply. From a domain-accuracy standpoint this matters because experimental evidence about trained generative models only supports a domain claim when its design and dispersion reporting are adequate; the scoring of this dimension belongs to the methodology seat, and I will only note where a domain conclusion leans on evidence whose design limits what it can say.

D2 (domain_accuracy). Statements about the field must be true to the current state of evidence: earlier results must be described as they are actually stated and proved in the versions cited, terminology must carry its standard technical meaning, and no domain-specific fact or result may be misreported. For a theory paper on generative-model dynamics and memorisation, this means checking theorem-level precedence against the closest prior results, checking that novelty claims survive comparison with the adjacent literatures, and checking that the stated correspondence between an idealised mathematical object and the interventions practitioners actually use is accurate and bounded. This is the dimension I own and score.

D3 (argumentative_coherence). The main thesis must hang together, the evidence offered must support the conclusions drawn from it, and there must be no reasoning error that undercuts the central argument. Domain accuracy feeds this dimension when an argument depends on a mischaracterised prior result or an unqualified mapping to practice; scoring belongs to the devil's-advocate and methodology seats.

D4 (cross_disciplinary_relevance). Framing, definitions and implications should be legible to readers in adjacent areas, and any claim that crosses into another discipline should be supported. From my seat, the relevant question is whether domain terms are defined precisely enough that adjacent readers are not misled about what was proved; scoring belongs to the perspective seat.

D5 (writing_and_structure). The organisation, clarity, figures, tables and compliance with the venue's format conventions should be sound. Domain accuracy touches this only where presentation choices obscure what the prior literature established or what the submission adds; scoring belongs to the journal-fit seat.

D6 (venue_fit_and_contribution). The submission must suit the target venue and offer an original and significant contribution for its readers. My input here is the precedence and novelty evidence that the journal-fit seat weighs; I do not score this dimension.

## Scoring Plan

### D2: domain_accuracy
dimension_id: D2
what_to_look_for: Whether theorem-level descriptions of the closest prior results (empirical-score and empirical-velocity memorisation, guided probability-flow convergence, symmetry breaking, associative memory, mode interpolation, guidance and composition) match the cited versions; whether each novelty claim survives that comparison; whether the mapping from the idealised object to label noise, conditioning, classifier-free guidance as trained, negative prompting and compositional sampling is stated accurately with its breakpoints; whether conclusions about trained models stay within the reported experiments; and whether technical terms keep their standard meaning.
what_triggers_block: A headline novelty claim is substantially pre-empted by, or depends on a misdescription of, a cited or standard prior result, or a headline claim about a practical intervention rests on a correspondence the submission neither establishes nor qualifies, so that the contribution must be re-scoped by repositioning or rewriting before it can be accepted.
what_triggers_warn: Prior work is represented correctly in substance but with imprecise theorem-level comparisons, missing relevant references, or under-qualified statements about how the idealisation maps to practice or what the trained-model evidence shows, needing correction without changing the core contribution.
what_triggers_fatal: The core theoretical result is already established in substantially the same generality in prior literature so that no original contribution remains after correction, or the central domain claim rests on a factual error about the objects studied that cannot be repaired without writing a different paper.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
