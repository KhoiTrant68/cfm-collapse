## Contract Paraphrase

D1 (methodology_rigor, mandatory, owned by the methodology seat): from an adversarial standpoint, this dimension asks whether the evidence-generating machinery of the submission could survive a hostile replication attempt. For a theory-first machine-learning paper that also reports experiments, that means asking whether the experimental protocol, the numerical procedures, the statistical summaries and the released artefacts are specified tightly enough that a sceptic could rerun them and obtain the same numbers, and whether any reported quantity depends on undisclosed choices. I do not score this dimension, but I may report challenges that touch it.

D2 (domain_accuracy, mandatory, owned by the domain seat): this dimension asks whether the submission's statements about the field are true, whether prior results are represented faithfully rather than as convenient foils, and whether technical vocabulary is used in its accepted sense. The adversarial version of the question is whether any claimed novelty or any contrast with earlier work rests on a misreading of that earlier work. I do not score this dimension, but I may report challenges that touch it.

D3 (argumentative_coherence, mandatory, owned by me as Devil's Advocate, also eligible for the methodology seat): this is my scored dimension. It asks whether the central thesis is internally consistent, whether each headline claim is actually entailed by the stated theorems and evidence under the stated assumptions, and whether the chain from assumptions to conclusions has hidden premises, scope shifts, circularity, or quantifier slippage. For a theoretical paper this includes checking that informal summaries in the abstract and introduction do not claim more than the formal statements prove, that limitations stated in one place are not silently dropped in another, that empirical illustrations are not selected to favour the thesis, and that a simpler alternative explanation does not account for the same results.

D4 (cross_disciplinary_relevance, high priority, owned by the perspective seat): this dimension asks whether readers from adjacent communities could follow the framing and definitions and whether any claim about implications outside the core subfield is substantiated rather than asserted. Adversarially, it asks whether broad relevance claims are decoration rather than demonstrated consequence. I do not score it.

D5 (writing_and_structure, normal priority, owned by the editor-in-chief seat): this dimension asks whether the organisation, exposition, figures and tables are clear and whether the submission obeys the venue's format conventions, including any page limit for the main text. Adversarially, it asks whether essential material has been pushed out of the reviewed text so that the main body cannot carry its own claims. I do not score it.

D6 (venue_fit_and_contribution, mandatory, owned by the editor-in-chief seat): this dimension asks whether the work fits the target venue and makes an original and significant contribution for its readership. The adversarial form is the "so what?" test: if every stated result is correct, would practitioners or theorists act differently, and is the increment over what was already known large enough. I do not score it, but I may raise "so what?" challenges as findings.

## Scoring Plan

### D3: argumentative_coherence
dimension_id: D3
what_to_look_for: Whether each headline claim in the abstract, introduction and conclusion is entailed by a formal statement whose hypotheses are stated and satisfied in the setting claimed; whether quantifiers, regimes and limiting procedures are kept consistent between informal summaries and formal statements; whether empirical illustrations test the thesis or merely decorate it, including selection of favourable settings; whether stated limitations are carried through to the conclusions; whether a more parsimonious alternative explanation accounts for the same findings; and whether the argument contains circular steps or hidden premises.
what_triggers_block: At least one headline claim is not supported by the formal results or evidence as stated, for example a summary that asserts a general conclusion while the supporting theorem only covers a restricted case, or an internal contradiction between sections on a load-bearing point, and the gap can be closed by narrowing claims, adding a missing argument, or correcting the inconsistency in revision.
what_triggers_warn: The core logical chain holds, but there are overgeneralised phrasings, unflagged scope shifts between informal and formal statements, under-discussed alternative explanations, or empirical choices that look selective, none of which by itself invalidates a headline claim.
what_triggers_fatal: The central thesis itself rests on a demonstrably invalid inference, a false or unsupported core assumption, or evidence that actively contradicts the main conclusion, so that no narrowing of claims within a revision would leave a coherent contribution.

criteria_binding_unavailable

[CONTRACT-ACKNOWLEDGED]
