## Contract Paraphrase

D1 (methodology_rigor) asks whether the design of the analysis, the handling of any data or simulations, the reporting of numbers, and what a reader needs to reproduce them meet the bar a top ML venue sets. From a domain seat I will only note where the domain framing changes what counts as a valid check (for example, whether an idealised object is tested against settings the field actually uses); the score belongs to the methodology seat.

D2 (domain_accuracy) is my dimension: every claim about the field must agree with current evidence, prior work must be described correctly and completely enough that novelty claims are fair, and field terms and known results must be used without error. For a theory paper on generative models this covers whether the cited and uncited 2024-2026 literature already states or contradicts the main results, and whether the idealised object studied is the one the field is debating.

D3 (argumentative_coherence) asks whether the central thesis holds together, whether each claim is backed by the evidence or proof offered, and whether any reasoning step fails in a way that sinks the main argument. I will flag domain-driven gaps in the argument but leave the score to the devil's-advocate and methodology seats.

D4 (cross_disciplinary_relevance) asks whether readers from neighbouring areas can follow the framing and definitions, and whether claims that reach into other fields are supported. I leave this to the perspective seat.

D5 (writing_and_structure) asks whether the paper is well organised and clearly written, whether figures and tables work, and whether it follows the conventions of the venue, including length. I leave this to the editor seat.

D6 (venue_fit_and_contribution) asks whether the paper suits the target venue and makes an original, significant contribution its readers will value. My D2 findings on prior work feed this, but the editor seat scores it.

## Scoring Plan

### D2: domain_accuracy
dimension_id: D2
what_to_look_for: Coverage and correct description of 2024-2026 work on memorisation versus generalisation of the exact empirical field, guidance theory, composition of conditional scores, locality and creativity accounts, and closed-form or hybrid samplers; novelty claims stated relative to that work; a clear statement of what results about the idealised field imply for trained models; correct use of field terms and known results.
what_triggers_block: A headline result is already stated or directly implied by an uncited or misdescribed prior work so that a central novelty claim must be withdrawn or substantially reframed, or a prior result is misreported in a way the argument depends on.
what_triggers_warn: Relevant recent work is missing or only partly positioned, novelty wording is broader than the evidence against prior work supports, or the link from the idealised object to trained models is stated loosely, without any of these undermining a central claim.
what_triggers_fatal: The main results are shown to be a known result restated without acknowledgement, or rest on a factually wrong account of the field's core prior results, so no revision of positioning can rescue the contribution.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
