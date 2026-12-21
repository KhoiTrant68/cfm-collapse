## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by the methodology seat). From an editorial vantage, this dimension asks whether the design of the work, the handling of any data, the reporting of statistics, and the materials offered for reproduction would satisfy a careful referee at a top machine-learning venue. For a theory-led submission this covers whether experiments that illustrate the theory state their settings, seeds and uncertainty, and whether proofs are complete enough to be checked. I do not score it; I rely on the methodology seat's judgement when weighing the panel.

D2 (domain_accuracy, mandatory, owned by the domain seat). This dimension asks whether the claims match the current state of evidence in the field, whether earlier work is described fairly and correctly, and whether technical terms and cited results are used without factual error. As editor I care that misattribution or a misstated prior result would mislead the readership, but the scoring belongs to the domain seat.

D3 (argumentative_coherence, mandatory, owned by the devil's advocate, also scored by methodology). This dimension asks whether the central thesis holds together, whether the evidence offered actually supports each claim, whether any fallacy undermines the main line of argument, and whether any premise a core claim rests on, including premises about who gains, who pays and who is excluded, is left without support. I do not score it, but an incoherent core argument would weigh heavily on any editorial judgement of contribution.

D4 (cross_disciplinary_relevance, high, owned by the perspective seat). This dimension asks whether readers from neighbouring subfields can follow the framing, definitions and implications, and whether any claim that reaches across disciplines is backed. Editorially it bears on the size of the audience the work can reach, but the perspective seat scores it.

D5 (writing_and_structure, normal, owned by me). This dimension asks whether the manuscript is organised so that a reader can find and follow the contribution, whether the exposition is clear, whether figures and tables are legible and informative, and whether the submission respects the venue's conventions, including the main-text page limit, anonymity, and the expected placement of material between the main text and the appendix. I score this dimension.

D6 (venue_fit_and_contribution, mandatory, owned by me). This dimension asks whether the submission belongs at the configured venue, the ICML 2027 main track, and whether it adds something new and significant for that venue's readership rather than restating known results or offering an incremental variation of limited interest. I score this dimension and treat it as the editorial gate.

## Scoring Plan

### D5: writing_and_structure
dimension_id: D5
what_to_look_for: Whether the main text alone states the problem, the main results and their scope in an order a reader can follow; whether notation is introduced before use and used consistently; whether each figure and table is legible, captioned so it can be read on its own, and referenced from the text; whether the main text fits the venue page limit with appendices used for proofs rather than for claims the main text depends on; and whether anonymity and formatting conventions are respected.
what_triggers_block: The main text exceeds the venue page limit, breaks anonymity, or is organised so that a central claim or its key evidence can be found only in the appendix or the unreviewed supplement, so that a referee reading the main text cannot assess what is claimed.
what_triggers_warn: The structure is sound and within limits, but there are recurring clarity problems such as notation used before definition, figures or tables that are hard to read or not self-explanatory, dense passages that obscure the logical order, or frequent forward pointers to appendix or supplement material that a reader must chase to follow the argument.

### D6: venue_fit_and_contribution
dimension_id: D6
what_to_look_for: Whether the topic and the kind of result suit the ICML main track and its readership; whether the contribution is stated precisely and is new relative to the closest prior work the manuscript itself cites; whether the significance argument explains who would use the result and what changes for them; and whether the strength of the headline claims matches what the theory and experiments establish.
what_triggers_block: The contribution as stated is substantially anticipated by prior work, or the headline claims overreach what is shown to an extent that the stated novelty or significance cannot be credited without a substantial reframing or new results, although a narrower publishable core remains.
what_triggers_warn: The work fits the venue and has a credible new core, but the novelty claim is stated more broadly than the evidence supports in places, the positioning against the closest prior work is thin, or the significance for the venue's readership is asserted rather than argued.
what_triggers_fatal: The submission falls outside the venue's scope, or its central result is already established in prior work or is shown to be incorrect, so that no publishable original contribution remains for this venue.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
