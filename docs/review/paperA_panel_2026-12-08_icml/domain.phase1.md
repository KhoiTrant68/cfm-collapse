## Contract Paraphrase

D1 (methodology_rigor): This dimension asks whether the study is built and reported so that a peer reviewer in the field could trust and rerun it: how experiments are designed and controlled, how data are handled, whether dispersion and uncertainty are reported honestly, and whether code, settings and seeds are documented. From a domain-accuracy standpoint I read it as the place where the mechanics of evidence are judged; it is owned by the methodology seat, and I do not score it, although any domain claim that leans on an experiment inherits whatever weakness that experiment has.

D2 (domain_accuracy): This is the dimension I own. It asks whether the paper's statements agree with what the field currently knows: whether earlier work is described as it actually is (what each cited result proves, under which assumptions, in which version), whether domain terms are used as the community uses them, and whether results attributed to the field or claimed as new are stated without factual error. For a theory paper on generative-model dynamics this means checking theorem-level precedence against the closest results, checking that idealised objects are connected to the practical procedures they are said to model, and checking that statements about trained models stay inside what the reported evidence can carry.

D3 (argumentative_coherence): This dimension concerns whether the central thesis holds together: whether the evidence offered actually supports each claim, whether the steps between premises and conclusions are valid, and whether there are fallacies that would undermine the main argument. It is scored by the devil's advocate and methodology seats, not by me; domain errors I find may feed into it, but its verdict is theirs.

D4 (cross_disciplinary_relevance): This dimension, of high priority, asks whether readers from adjacent fields can follow the framing, definitions and implications, and whether claims that reach into other disciplines are backed up. It belongs to the perspective seat; I note that in a paper touching memorisation of training data, adjacent readers may include privacy and data-governance researchers, but I leave its assessment to that seat.

D5 (writing_and_structure): This normal-priority dimension covers organisation, clarity of exposition, the quality of figures and tables, and conformity with the venue's conventions. The journal-fit seat scores it; domain precision of wording that affects meaning I treat under D2 rather than here.

D6 (venue_fit_and_contribution): This mandatory dimension asks whether the work suits the configured venue and contributes something original and significant for its readers. The journal-fit seat owns it. My D2 judgement on whether novelty claims survive correct attribution of prior work is an input that seat may use, but the overall weighing of significance and fit is not mine.

## Scoring Plan

### D2: domain_accuracy

dimension_id: D2
what_to_look_for: Whether the account of the closest prior results (closed-form or empirical score and velocity memorisation, convergence of guided probability-flow ODEs, symmetry breaking, associative-memory views, mode interpolation, classifier-free guidance, negative prompting and compositional sampling) matches what the cited versions actually prove; whether each novelty claim survives that attribution; whether the idealised setting is mapped accurately onto the practical interventions it names, with the points where the correspondence breaks stated; whether domain terms are used as the field uses them; and whether conclusions about trained models stay within the design, seeds, dispersion and controls of the reported experiments.
what_triggers_block: a load-bearing novelty or precedence claim is pre-empted or contradicted by an identifiable prior result that is omitted or misstated, or a headline statement about guidance, negative prompting or composition as practised rests on an idealised-to-practice mapping that is not established and would change the stated conclusion, repairable by re-positioning, re-scoping or added evidence
what_triggers_warn: prior work is described imprecisely for the versions cited, a relevant literature line is missing or only thinly connected, terminology departs from field convention, the idealised-to-practice correspondence is asserted without saying where it breaks, or conclusions about trained models are worded more broadly than their seeds, dispersion and controls support, none of which overturns the core contribution
what_triggers_fatal: the central theorem-level contribution is already established in prior literature once that literature is correctly attributed, or a headline result depends on a factual misstatement of a core domain object such as the guided field or the empirical optimal velocity, so that no re-scoping preserves the core claim

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
