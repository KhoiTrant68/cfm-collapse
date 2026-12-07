[LEGACY-NO-CONTRACT]
# Phase 1 — Criteria Commitment (revision-blind), paper B re-review

- **Mode**: re-review, explicit legacy (`ARS_RE_REVIEW_LEGACY=1`), archived schema `shared/contracts/re_review/legacy/v1_0/precommitment.schema.json` (field set followed; this markdown is not machine-validated).
- **round_id**: `paperB-rereview-2026-12-05-neurips`
- **input_manifest_hash**: not available. Legacy mode; no §11 input manifest, no Schema 7 machine roadmap, no author-adjudication sidecar and no revision-evidence bundle were produced in Round 1. No hash is invented.
- **Inputs read (Phase 1 withholding matrix respected)**: Round-1 `editorial_decision.md` (letter + roadmap), `eic.phase2.md`, `methodology.phase2.md`, `domain.phase2.md`, `perspective.phase2.md`, `da.phase2.md`, the four frozen cards (`card_eic.md`, `card_methodology.md`, `card_domain.md`, `card_perspective.md`), `contract.json`, `metadata.json`. Not read: original manuscript, revised manuscript, diff, response letter, `paper_mechanism/`, `results/`, git history.
- **Routing**: `card_mapped`
- **Routing normalization disclosure**: the Round-1 roadmap's `Source` cells carry seat names plus finding numbers (e.g. "Methodology W1; EIC W8"). The strict §10 whole-token grammar would drop every such token ("eic w1" is not "eic"; "Methodology" is not in the closed vocabulary), i.e. an all-dropped parse failure on every item. As instructed, labels were normalized by (1) stripping parentheticals (this removes every "(DA M<n>)" tail), (2) splitting on ";", (3) stripping the trailing finding id (W<n>), (4) mapping seat names by the letter's own seat key (line 33) and the frozen cards: EIC→EIC, Methodology→R1, Domain→R2, Perspective→R3. Under that normalization every routed item's first non-DA label maps to a frozen card seat, hence `card_mapped`. A strict-grammar replay would instead give `[ROUTING-DEGRADED: unmapped labels — all items unparsed]`.
- **Criterion source mapping (legacy)**: the Round-1 roadmap has no separate `verification_criteria` column. `inherited_criterion.roadmap_text` is therefore the verbatim `Revision Item` cell of the roadmap table (level 1). For must_fix items `letter_text` is the verbatim **Acceptance criteria** line of the matching Required Item Details block (level 2); `letter_item_ref` = R<n>, derived from must_fix roadmap order. The ordinal check passes: the must_fix rows are R1..R13, contiguous, and each has exactly one `R<n>` detail block.
- **item_id**: transport ref carried as `REV-<ref>` to satisfy the archived `^REV-` pattern. `transport_ref`, `obligation_class` and `round1_severity` are extra keys the dispatcher asked for and the archived schema does not have. Severity is copied verbatim from the roadmap `Severity` cell.
- **Venue note (R1)**: the user has since confirmed NeurIPS 2027 as the venue. The Round-1 criterion is operationalized as written. The venue family (NeurIPS main track) is unchanged, so the frozen cards remain the yardstick, and the cycle correction is the subject of R1 itself.
- **Yardstick**: frozen Round-1 cards; no field-analyst regeneration.
- **Counts**: must_fix 13 · should_fix 17 · consider 2 (no record).

---

## must_fix records

### REV-R1 (routed seat: EIC — Journal-Fit Reviewer)

```json
{
  "item_id": "REV-R1",
  "transport_ref": "R1",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major",
  "inherited_criterion": {
    "roadmap_text": "Resolve the venue/cycle timeline and re-audit prior versus concurrent work",
    "letter_text": "The response letter names the venue and cycle, the footer matches it, and each 2026 reference is explicitly classed as prior or concurrent work with the related-work text adjusted accordingly.",
    "letter_item_ref": "R1"
  },
  "operationalization": {
    "fully_addressed": "As the NeurIPS AC: (a) the manuscript's style footer/venue line names a single cycle whose submission window is consistent with the latest-dated citation in the reference list. No reference post-dates the plausible submission deadline of the named cycle unless it is explicitly marked concurrent. (b) Each 2026-dated work the Round-1 review flagged (Dodson et al., Kaiser and Kollmann, Liu et al. 2026, Sesmat et al.) and every other 2026 arXiv/proceedings reference is explicitly classed as prior or concurrent. The classing appears in the related-work text (§2 and/or Appendix A.2) or in an explicit concurrent-work note. (c) Works classed as prior are engaged substantively in §2/A.2: their claims are stated and the paper's delta is positioned against them, not just cited as concurrent. (d) The venue/cycle named in the response letter (checked only at Phase 2B, where the letter is admissible) matches the footer.",
    "partially_addressed": "The footer is changed to a consistent cycle, but the 2026 references are not individually classed. Or the works are classed but those now prior still get only a concurrent-work treatment or a citation in passing, without the related-work text being adjusted. Or the classing appears only in the response letter, with no change in the manuscript.",
    "made_worse_discriminator": "The footer and reference dates become more inconsistent than in the original (for example, still more post-deadline references added under an unchanged or earlier cycle). Or works that the original engaged as prior or near-prior are now relabelled concurrent so that their engagement can be dropped. Or the anonymity/venue line now contradicts the cycle."
  },
  "expected_change_surface": "Style footer / venue line; References (Round-1 anchor: References line 379, '13419v3. Version 3, revised 8 October 2026.'); §2 related work; Appendix A.2 related work; a possible concurrent-work note.",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC W1",
  "source_reviewer_labels": ["EIC"]
}
```

### REV-R2 (routed seat: EIC — Journal-Fit Reviewer)

```json
{
  "item_id": "REV-R2",
  "transport_ref": "R2",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major",
  "inherited_criterion": {
    "roadmap_text": "Make the control the primary contribution; present the public-model equality as the expected outcome under non-memorisation; move the emphasis to the subset and 2000-image models",
    "letter_text": "The contribution list and §5.2 present the public-model equality as an expected confirmation and identify the subset/2000-image contrasts as the informative results.",
    "letter_item_ref": "R2"
  },
  "operationalization": {
    "fully_addressed": "As the NeurIPS AC: (a) the §1 contribution list names the seen/unseen exact-field control as the primary contribution, first or explicitly marked primary. (b) Both the contribution list and §5.2 describe the public model's seen = unseen outcome as the expected confirmation under non-memorisation, with an explicit statement such as 'expected/predicted for a non-memorising model'. They do not present it as a discovery or as a headline mechanism. (c) The contribution list and §5.2 explicitly identify the subset (500-image) and 2000-image seen-versus-unseen contrasts as the informative results, and the §5.2 narrative leads with or foregrounds them.",
    "partially_addressed": "Only one of the two required surfaces (contribution list, §5.2) carries the 'expected confirmation' framing. Or the control is promoted to primary, but the public-model equality is still presented as a finding in its own right. Or the subset/2000-image contrasts are mentioned but not identified as the informative results.",
    "made_worse_discriminator": "The public-model equality gets more headline weight than in the original, for example promoted into the contribution list as a discovery or into the title. Or the subset/2000-image contrasts lose prominence or are moved out of the main text."
  },
  "expected_change_surface": "§1 contribution list; §2 positioning (Round-1 anchor: §2 line 87 'already describe an early decision and a late one, using training images only'; §2 l. 90 'What we add is the combination'); §5.2 narrative ordering.",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC W2; Domain W2 (DA M5)",
  "source_reviewer_labels": ["EIC", "R2"]
}
```

### REV-R3 (routed seat: EIC — Journal-Fit Reviewer)

```json
{
  "item_id": "REV-R3",
  "transport_ref": "R3",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major",
  "inherited_criterion": {
    "roadmap_text": "Show the control's bite on prior work (re-run one prior protocol with an unseen reference), or remove claims that prior readings are corrected",
    "letter_text": "Either a reported re-run with seen and unseen references on a prior protocol, or text in §2 and §7 that claims no correction of prior results.",
    "letter_item_ref": "R3"
  },
  "operationalization": {
    "fully_addressed": "As the NeurIPS AC, either branch suffices. Branch A: the manuscript reports a re-run of at least one identifiable published protocol (for example Bertrand et al.'s τ sweep or Dodson et al.'s model exchange, or an equivalent named prior swap/hybrid-sampler readout) with both a seen (training) and an unseen reference. The protocol, model/checkpoint and reference sets are stated, both arms' numbers are reported, and the text says what changes relative to the published reading. Branch B: no sentence in §2, §7 (conclusion/transferable lesson) or elsewhere in the main text states or implies that the control corrects, overturns or reinterprets a published result. The transferable lesson is phrased as a methodological recommendation for future readouts.",
    "partially_addressed": "Branch A attempted, but the re-run is on the paper's own setup, so it is not a prior protocol, or it reports only one reference arm, or it gives no comparison to the published reading. Branch B attempted, but §2 or §7 is cleaned while an implied correction of prior readings remains in the other surface (abstract, §1, §5.2 or the broader-impact text).",
    "made_worse_discriminator": "The revision strengthens claims that prior swap-based readings were wrong or conflated, without adding a re-run. Or it presents the Appendix A.2 axis alignment, which the original itself calls 'not a like-for-like comparison', as a demonstrated correction."
  },
  "expected_change_surface": "§2 related work; §7 conclusion/transferable lesson; Appendix A.2 (Round-1 anchor: Appendix A.2 line 590 'so this is not a like-for-like comparison'); possibly a new results subsection or appendix for a prior-protocol re-run.",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC W3 (DA M5)",
  "source_reviewer_labels": ["EIC"]
}
```

### REV-R4 (routed seat: R2 — Domain, Peer Reviewer 2)

```json
{
  "item_id": "REV-R4",
  "transport_ref": "R4",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major (Domain W1) / minor (EIC W4)",
  "inherited_criterion": {
    "roadmap_text": "Retitle and reframe the abstract around the control and its result; state dataset and model scope",
    "letter_text": "The title no longer presents early choice and late landing as the mechanism of copying, and the abstract names the dataset and model scope.",
    "letter_item_ref": "R4"
  },
  "operationalization": {
    "fully_addressed": "As the memorisation-dynamics reviewer: (a) the title neither uses the 'chosen early, landed late' slogan nor any equivalent phrasing as an account of how or when trained models copy. Read by someone in this subfield, it does not assert a memorisation mechanism that the control refutes for the public model. (b) The abstract is organised around the seen/unseen control and its result: training-specific behaviour appears early and grows with memorisation in the subset models, while the public model's pattern is not training-specific. (c) The abstract names the dataset and model scope explicitly: CIFAR-10 and class-conditional EDM, or an equivalent unambiguous statement.",
    "partially_addressed": "The title is changed but still frames early choice and late landing as the mechanism of copying, for example by keeping the slogan with a qualifier. Or the title is fixed, but the abstract still leads with the generic early-choice/late-landing pattern as the main finding. Or the abstract omits either the dataset or the model scope.",
    "made_worse_discriminator": "The title or abstract now asserts the mechanism more strongly than the original (for example 'how diffusion models copy' or a causal 'determines' claim about memorisation), or drops the scope information that the original abstract carried."
  },
  "expected_change_surface": "Title; Abstract lines 1-15 (Round-1 anchors: Abstract line 13 'and late landing are those of a denoiser started near any image.'; Abstract l. 8 'A model that memorises lands on its training images'); possibly the §1 opening and the Figure 1 caption.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Domain W1; EIC W4 (DA M2)",
  "source_reviewer_labels": ["R2", "EIC"]
}
```

### REV-R5 (routed seat: EIC — Journal-Fit Reviewer)

```json
{
  "item_id": "REV-R5",
  "transport_ref": "R5",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major",
  "inherited_criterion": {
    "roadmap_text": "Connect Theorem 4.1 to the data (finite-horizon bound on endpoint distance tied to the d1/d2 criterion, or a falsifiable prediction), or move it to the appendix; rephrase §4 l.169-170 as a statement about the theorem",
    "letter_text": "The main text either contains a tested prediction derived from the theory or no longer lists the theorem as a main-text contribution, and l.169-170 no longer asserts an empirical conclusion.",
    "letter_item_ref": "R5"
  },
  "operationalization": {
    "fully_addressed": "As the NeurIPS AC, both conditions hold. Condition 1 (either branch). Branch A: the main text states a finite-horizon bound on endpoint distance tied to the d1/d2 criterion, or another falsifiable prediction derived from the theorem, and reports a test of it on trained models, with the outcome stated whether it holds or fails. Branch B: Theorem 4.1 is no longer a main-text contribution. It is removed from the §1 contribution list, and any main-text remnant is a pointer to the appendix. Condition 2: the sentence at the Round-1 §4 l.169-170 location, 'landing is decided by the contraction that the relative error leaves late in sampling, not by the size of the error', or its successor, is phrased as a statement about the theorem's idealised setting, not about trained models. No other main-text sentence draws an empirical conclusion about trained networks from the theorem.",
    "partially_addressed": "Condition 1 is met, but the l.169-170 sentence still asserts an empirical conclusion about trained models. Or the sentence is rephrased while the theorem stays a listed main-text contribution without a tested prediction. Or a 'prediction' is stated but not tested.",
    "made_worse_discriminator": "The theorem gets more main-text weight or stronger empirical claims than in the original (for example measurements newly described as evidence for it, when the original said they 'are compatible with the theorem but are not evidence for it'), with no test added."
  },
  "expected_change_surface": "§4 (Theorem 4.1 and l.169-170); §1 contribution list; §6 (Round-1 anchor: §6 line 286 'are compatible with the theorem but are not evidence for it.'; §6 l. 287); appendix if the theorem moves; Figure 2.",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC W5; Domain W3 (DA M4)",
  "source_reviewer_labels": ["EIC", "R2"]
}
```

### REV-R6 (routed seat: EIC — Journal-Fit Reviewer)

```json
{
  "item_id": "REV-R6",
  "transport_ref": "R6",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major (EIC W7) / minor (Methodology W6)",
  "inherited_criterion": {
    "roadmap_text": "Name the training-recipe difference in the abstract and scope every memorising-versus-public contrast to the models trained; do not use the undertrained 1000-image model as evidence for non-memorising models (recipe-matched run recommended)",
    "letter_text": "The abstract names the recipe difference, and no sentence attributes the memorising-versus-public contrast to N or memorisation alone without a recipe-matched comparison.",
    "letter_item_ref": "R6"
  },
  "operationalization": {
    "fully_addressed": "As the NeurIPS AC, judging the consequence for significance (design adequacy is deferred to the Methodology card): (a) the abstract explicitly names the training-recipe difference between the memorising subset models and the public model: training length (about 10 vs 200 Mimg) and/or augmentation, or 'different training recipes'. (b) Every main-text sentence that contrasts memorising and public models, including the Round-1 §5.2 line 245 'grows with memorisation, within one training recipe too' claim, is scoped to the models trained (for example 'differs between the models we trained'). Otherwise it is backed by a reported recipe-matched comparison. (c) The 1000-image model is not used as evidence of what non-memorising (fully trained) models do. Where it appears, its undertraining is stated next to it.",
    "partially_addressed": "The abstract names the recipe difference, but one or more main-text contrast sentences (§5.2, §6 or the conclusion) still attribute the difference to N or memorisation without a recipe-matched comparison. Or the 1000-image model is still presented as a second non-memorising model. Or a recipe-matched run is added, but some claims go beyond what it supports.",
    "made_worse_discriminator": "The abstract or main text now attributes the public-model null more strongly to training-set size or memorisation than in the original (for example a 'because N is large' causal statement), or removes the original §5.2/§6 statements of the confound."
  },
  "expected_change_surface": "Abstract lines 8-9; §5.2 line 245; §6 line 283 ('between them is therefore not a contrast in training-set size alone'); Table 1 / Figure 1(b) use of the 1000-image model; conclusion; possibly a new recipe-matched run in §5 or the appendix.",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC W7; Methodology W6",
  "source_reviewer_labels": ["EIC", "R1"]
}
```

### REV-R7 (routed seat: R1 — Methodology, Peer Reviewer 1)

```json
{
  "item_id": "REV-R7",
  "transport_ref": "R7",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major (Methodology W1) / minor (EIC W8, Domain W8)",
  "inherited_criterion": {
    "roadmap_text": "Report paired seen-minus-unseen differences for =L at every s and for the half-landing level, with paired bootstrap intervals over latents and a pre-justified equivalence margin; put them in Table 3",
    "letter_text": "Table 3 shows paired differences with intervals, and the sameness wording in the abstract and §5.2 is either supported by an interval inside a stated margin or replaced by \"no difference detected at resolution X\".",
    "letter_item_ref": "R7"
  },
  "operationalization": {
    "fully_addressed": "As the equivalence-testing methodologist: (a) Table 3 (or the main-text table that succeeds it as the control table) reports, for the public model, paired seen-minus-unseen differences of =L at every swap level s shown and of the half-landing level, each with a paired interval. The interval is a bootstrap over shared latents, or an equivalent paired resampling interval with the resampling unit stated as the latent. (b) An equivalence margin is stated, and its justification does not depend on the observed differences: it is fixed in advance or derived from an external quantity such as a fraction of the memorising models' seen-minus-unseen gap. (c) Every 'same/behaves the same' sentence about the public model in the abstract and §5.2 is either supported by the reported paired intervals lying inside that margin, or replaced by 'no difference detected at resolution X' with X stated numerically. (d) The numbers are internally consistent: the differences match the arm values in the table, and the interval widths are plausible for n = 500 paired latents.",
    "partially_addressed": "Paired differences with intervals appear, but only for some s levels, or not for the half-landing level, or only in an appendix and not Table 3. Or intervals are unpaired or marginal only. Or no margin is stated, or the margin is chosen after seeing the result, while the sameness wording is softened. Or the margin and intervals are present, but the abstract still asserts sameness that the intervals do not support.",
    "made_worse_discriminator": "The sameness claim is strengthened (for example 'identical', 'equivalent') without paired intervals inside a pre-justified margin. Or the intervals in Table 3 are inconsistent with the stated point values. Or a margin is reverse-engineered from the observed interval, making the equivalence claim circular."
  },
  "expected_change_surface": "Table 3 and its caption; Abstract lines 9-10 ('The public model behaves the same on both sets'); §5.2 sameness sentences (including line 212); Checklist Q7 (line 1556 'Tables 1 and 3 report point shares'); Appendix F / Table 18.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Methodology W1; EIC W8; Domain W8",
  "source_reviewer_labels": ["R1", "EIC", "R2"]
}
```

### REV-R8 (routed seat: R1 — Methodology, Peer Reviewer 1)

```json
{
  "item_id": "REV-R8",
  "transport_ref": "R8",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major (Methodology W4) / minor (EIC W11)",
  "inherited_criterion": {
    "roadmap_text": "State in the main text, next to Table 3, that the pre-stated readings at s = 1 and 0.5 did not hold; mark the s = 5 and landing contrasts as exploratory",
    "letter_text": "The main text explicitly says the pre-stated readings did not hold, and Table 3 marks which contrasts are exploratory.",
    "letter_item_ref": "R8"
  },
  "operationalization": {
    "fully_addressed": "As the confirmatory-versus-exploratory reporting methodologist: (a) the main text (§5.2 at or next to Table 3, or §6) explicitly says that the readings stated before the control, which concerned =L at s = 1 and 0.5, did not hold as written. A statement that they 'concerned =L only' is not enough. (b) Table 3, in its body or caption, marks the s = 5 =L contrast and the landing contrast as exploratory, or not pre-stated, and distinguishes them from the pre-stated s = 1 and 0.5 contrasts. (c) Main-text sentences that draw conclusions from the s = 5 or landing contrasts do not use confirmatory language for them.",
    "partially_addressed": "The failure of the pre-stated readings is stated only in an appendix, or only obliquely. Or it is stated in the main text, but Table 3 does not mark which contrasts are exploratory. Or the marking exists, but the abstract or §5.2 still presents the s = 5 or landing contrast as the confirmed result.",
    "made_worse_discriminator": "The Appendix F disclosure ('Neither stated reading holds as written.') is removed or weakened. Or the s = 5 or landing contrasts are now described as pre-stated or confirmatory. Or the pre-stated s = 1 and 0.5 results are dropped from the reporting."
  },
  "expected_change_surface": "Table 3 caption/body; §5.2 text next to Table 3; §6 lines 296-297 ('The readings we stated before the control concerned =L only'); Appendix F line 1311.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Methodology W4; EIC W11 (DA M3)",
  "source_reviewer_labels": ["R1", "EIC"]
}
```

### REV-R9 (routed seat: R1 — Methodology, Peer Reviewer 1)

```json
{
  "item_id": "REV-R9",
  "transport_ref": "R9",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major",
  "inherited_criterion": {
    "roadmap_text": "Quantify reference-subsample variance for the public model's seen arm (five disjoint 1000-per-class folds) and label every public-model number with its reference density",
    "letter_text": "A fold-spread for the seen arm is reported, and every public-model figure in the main text identifies its reference density (for example 0.51 vs 0.56 half-landing explained where both appear).",
    "letter_item_ref": "R9"
  },
  "operationalization": {
    "fully_addressed": "As the matched-control methodologist: (a) the manuscript reports public-model seen-arm readouts (=L and half-landing) computed on several disjoint 1000-per-class training folds. Five disjoint folds is the inherited target; an equivalent design that covers the 5000-per-class training set with disjoint folds counts. The between-fold spread (range, SD or per-fold values) is shown and compared with the seen-minus-unseen difference. (b) Every public-model number in the main text (abstract, §1, Figure 1 caption, §5.2, Table 1/3 and the conclusion) is labelled with, or unambiguously tied to, its reference density: all 5000 per class, the 1000-per-class seen subsample, or the 10000 test images. Where values at two densities both appear (for example 0.51 vs 0.56 half-landing, or 89.6% vs 90.0% =L), the difference is explained. (c) The seen/unseen comparison in the main text is made at matched density, or the density mismatch is stated where the comparison is made.",
    "partially_addressed": "Only one additional fold, or overlapping subsamples, are reported; or the folds are reported without a spread. Or the fold spread is reported, but some main-text public-model numbers still mix densities without labels (for example the abstract quotes one density and §5.2 another, unexplained).",
    "made_worse_discriminator": "More public-model numbers at unlabelled or mixed densities appear in the main text than in the original. Or the seen-arm subsample description is removed. Or the fold spread exceeds the seen-minus-unseen difference while the text still claims sameness at the original strength without comment."
  },
  "expected_change_surface": "§5.2 lines 211-212 ('and for the public model the 10000 test images, against 1000 of its training images'); Abstract; line 38; line 231; Figure 1 caption; Tables 1, 2, 3; Appendix F; a possible new fold-spread table.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Methodology W2",
  "source_reviewer_labels": ["R1"]
}
```

### REV-R10 (routed seat: R1 — Methodology, Peer Reviewer 1)

```json
{
  "item_id": "REV-R10",
  "transport_ref": "R10",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major",
  "inherited_criterion": {
    "roadmap_text": "Report per-run values and between-run spread, separate subset seeds from training seeds, and phrase the scaling claim as an observation on these runs",
    "letter_text": "Per-run values and a between-run spread are reported, and the §5.2 scaling sentence is scoped to the runs performed.",
    "letter_item_ref": "R10"
  },
  "operationalization": {
    "fully_addressed": "As the replication-level methodologist: (a) wherever two or more runs of a configuration exist (at least the two 500-image runs), per-run seen and unseen values of =L and landing are shown side by side, with the between-run spread stated (for example the 3.8-point unseen =L gap at s = 1). (b) The text or Appendix E states, for each run, its subset seed and its training seed separately, and says whether the two were tied or varied independently. (c) The §5.2 scaling sentence ('grows with memorisation, within one training recipe too' or its successor) is phrased as an observation on the specific runs performed, naming the number of runs and sizes, and is not phrased as a general scaling law. (d) Sample-level intervals are not presented as covering between-run variance.",
    "partially_addressed": "Per-run values are reported without a spread, or the spread is given without per-run values. Or subset and training seeds are still conflated. Or the per-run reporting is done, but the scaling sentence still generalises beyond the runs.",
    "made_worse_discriminator": "Per-run values that the original reported are averaged away without a spread. Or the scaling claim becomes broader (more general or causal) without added runs. Or seed bookkeeping becomes less clear than in Appendix E's original 'subset and training seed 0 ... seed 1' description."
  },
  "expected_change_surface": "§5.2 scaling sentence (line 245 area); Table 3 or a per-run table; Appendix E lines 1132-1133 ('50 images per class with subset and training seed 0 ... and seed 1'); Table 17/18; possibly an added 2000-image run.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Methodology W5",
  "source_reviewer_labels": ["R1"]
}
```

### REV-R11 (routed seat: R2 — Domain, Peer Reviewer 2)

```json
{
  "item_id": "REV-R11",
  "transport_ref": "R11",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major",
  "inherited_criterion": {
    "roadmap_text": "Discuss disjoint-training-set and reproducibility evidence (Kadkhodaie et al. 2024 disjoint subsets; Zhang et al. 2024) in connection with the control",
    "letter_text": "§2 or §5.2 cites and discusses the disjoint-subset and reproducibility results in relation to the public-model equality.",
    "letter_item_ref": "R11"
  },
  "operationalization": {
    "fully_addressed": "As the memorisation–generalisation theorist: §2 or §5.2 cites Kadkhodaie et al. (2024) for their disjoint-subset result, not only as an inductive-bias account, and cites Zhang et al. (2024, reproducibility/consistency across models in the generalisation regime). In at least one sentence it connects these results to the public model's seen = unseen outcome: they predict or corroborate it, and the text says what the control adds beyond them. Bibliographic details for both are correct.",
    "partially_addressed": "Only one of the two works is discussed in connection with the control. Or both are added to the reference list or to Appendix A.2 only, without being linked to the public-model equality in §2 or §5.2. Or Kadkhodaie et al. is still cited only as an inductive-bias account.",
    "made_worse_discriminator": "The revision claims novelty for the public-model insensitivity to the training set in a way that conflicts with these prior results, without engaging them. Or it misrepresents their findings."
  },
  "expected_change_surface": "§2 (Round-1 anchor: §2 l. 90 'What we add is the combination'); §5.2 interpretation of the public-model control; Appendix A.2; References.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Domain W2",
  "source_reviewer_labels": ["R2"]
}
```

### REV-R12 (routed seat: R3 — Perspective, Peer Reviewer 3)

```json
{
  "item_id": "REV-R12",
  "transport_ref": "R12",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major",
  "inherited_criterion": {
    "roadmap_text": "Say that held-out comparison is standard in membership inference; state what the exact-field swap adds (the noise level where training-set specificity appears); present the nearest-image recommendation as a hypothesis or compare it with one standard detector",
    "letter_text": "The broader-impact text names membership-inference practice as the existing baseline, states the swap's added information, and no longer prescribes an untested detector.",
    "letter_item_ref": "R12"
  },
  "operationalization": {
    "fully_addressed": "As the privacy/MI auditor: (a) the broader-impact statement, with §1 consistent with it, says that member versus held-out comparison is the standard baseline in membership inference and extraction evaluation, so it is not presented as a new requirement. (b) It states what the exact-field swap adds beyond a black-box held-out comparison, namely locating the noise level at which training-set specificity appears, or an equivalent stated added information. (c) The nearest-image-distance recommendation is either worded as a hypothesis for audits, with no 'should use', or is compared on the same samples with at least one named standard extraction/replication or MI detector, with the comparison reported.",
    "partially_addressed": "The text acknowledges MI practice but does not state the swap's added information. Or it states the added information but still prescribes the nearest-image distance without a comparison. Or the broader-impact text is fixed while §1 still makes the prescriptive claim.",
    "made_worse_discriminator": "The audit recommendation becomes more prescriptive or broader (for example extended to deployed or latent models) without new evidence. Or the novelty of the held-out comparison is now claimed explicitly."
  },
  "expected_change_surface": "Broader impact statement (Round-1 anchor: l.474 'audits should compare'); §1 audit paragraph (l.65 area); possibly a detector-comparison appendix.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Perspective W1 (DA M5)",
  "source_reviewer_labels": ["R3"]
}
```

### REV-R13 (routed seat: R3 — Perspective, Peer Reviewer 3)

```json
{
  "item_id": "REV-R13",
  "transport_ref": "R13",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major",
  "inherited_criterion": {
    "roadmap_text": "Restrict privacy-facing sentences to near-exact pixel copies; optionally rerun =L and landing under one feature-space similarity for the public and 2000-image models",
    "letter_text": "Every privacy-facing sentence about the public model is scoped to near-exact pixel copies, or a feature-space rerun is reported.",
    "letter_item_ref": "R13"
  },
  "operationalization": {
    "fully_addressed": "As the privacy/MI auditor: either (A) every privacy-facing sentence about the public model is explicitly scoped to near-exact pixel-space copies under the d1/d2 criterion, and the scoping does not rely on a general limitations paragraph elsewhere. This covers the abstract's 'behaves the same' if read in a privacy register, the §5.2 reading, the broader-impact statement and the conclusion. Or (B) a rerun of =L and landing under one named feature-space similarity, such as a copy-detection descriptor, is reported for the public and 2000-image models, with seen and unseen arms, and the privacy-facing sentences match what it shows.",
    "partially_addressed": "Some privacy-facing sentences are scoped to pixel copies while others, typically in the broader-impact statement or the abstract, still read as 'no training-set-specific replication'. Or a feature-space rerun is reported for only one model, or for only one arm, and the sentences are not scoped.",
    "made_worse_discriminator": "Privacy-facing sentences are broadened beyond the original (for example 'does not replicate training data' or 'safe') without feature-space evidence. Or the Appendix E disclosure that non-pixel versions cannot be computed is removed while the claims remain unscoped."
  },
  "expected_change_surface": "Broader impact statement; §5.2 public-model reading; Abstract sameness sentence; Appendix E l.1287 ('Top-2 and non-pixel versions of =L cannot be computed from the stored'); possibly a new feature-space appendix.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Perspective W2",
  "source_reviewer_labels": ["R3"]
}
```

---

## should_fix records (lighter form)

PARTIALLY_ADDRESSED derives on-criterion from the committed `fully_addressed` pattern. MADE_WORSE uses the generic protocol discriminator: the revision degrades the item's subject relative to the original manuscript.

### REV-S1 (routed seat: EIC)

```json
{
  "item_id": "REV-S1",
  "transport_ref": "S1",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor",
  "inherited_criterion": {
    "roadmap_text": "Limit §6 to what the main text reports or summarise the appendix experiments; move one compact panel of Figure 8 into the main text"
  },
  "operationalization": {
    "fully_addressed": "As the NeurIPS AC: §6 (Limitations) discusses only experiments the main text has introduced, or the main text contains a short summary of the appendix experiments §6 refers to (EXP-1, synthetic d ≤ 10, CIFAR/MNIST inpainting, the five-seed learned experiments, the transfer theorem, Theorem A.1). AND a compact panel of the Figure 8 posterior-concentration comparison, or an equivalent main-text figure or table carrying it, appears in the main text."
  },
  "expected_change_surface": "§6 (Round-1 anchor: §6 line 274 'The learned experiments (Appendix A.4) use five seeds, the synthetic'); Figure 8; main-text figure slots.",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC W6",
  "source_reviewer_labels": ["EIC"]
}
```

### REV-S2 (routed seat: EIC)

```json
{
  "item_id": "REV-S2",
  "transport_ref": "S2",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor (EIC W9, Methodology W9) / major (Domain W2)",
  "inherited_criterion": {
    "roadmap_text": "Report the state-argmax readout alongside =L in Table 3 and say in the introduction that the choice readout is largely the state's nearest image"
  },
  "operationalization": {
    "fully_addressed": "As the NeurIPS AC: Table 3, or its successor control table, reports the state-argmax (the nearest reference image of the network's state, i.e. the exact-posterior argmax) next to net→exact =L, for the arms where =L is reported. AND §1 states that the 'choice' readout largely coincides with the state's nearest image (for example 88.6% vs 89.6% on the public model at s = 1)."
  },
  "expected_change_surface": "Table 3; §1 introduction; §5.2 line 219 ('The swap adds little to the state itself').",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC W9; Methodology W9; Domain W2 (DA M2)",
  "source_reviewer_labels": ["EIC", "R1", "R2"]
}
```

### REV-S3 (routed seat: EIC)

```json
{
  "item_id": "REV-S3",
  "transport_ref": "S3",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor",
  "inherited_criterion": {
    "roadmap_text": "Report seen and unseen half-landing and =L, and their paired differences, under all four on-atom criteria and both conventions"
  },
  "operationalization": {
    "fully_addressed": "As the NeurIPS AC: a table, in the main text or an appendix, gives seen AND unseen half-landing levels and =L, plus their paired seen-minus-unseen differences, under each of the four on-atom criteria and both switch-placement conventions. Tables 13-14 previously covered the seen reference only. The text states whether the seen = unseen conclusion holds across them."
  },
  "expected_change_surface": "Tables 13-14 (unseen columns); §5.2 line 250 ('from s = 0.148 to 1.132 across four on-atom criteria').",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC W10; Methodology W7",
  "source_reviewer_labels": ["EIC", "R1"]
}
```

### REV-S4 (routed seat: EIC)

```json
{
  "item_id": "REV-S4",
  "transport_ref": "S4",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor",
  "inherited_criterion": {
    "roadmap_text": "Upload the anonymised companion submission for the AC and state what is and is not shared"
  },
  "operationalization": {
    "fully_addressed": "As the NeurIPS AC: the manuscript states that the anonymised companion is supplied as supplementary material for the AC, or will be, and states what is shared with it (the §3 background results and Lemma B.3 with its proof) and what is not (the experiments, Theorem 4.1). Whether the upload itself happened is verifiable only from submission materials or the response letter, so the manuscript-side statement is the Phase 2A evidence."
  },
  "expected_change_surface": "§3 lines 133-134 ('we restate them because Section A.4 and Appendix B use them'); supplementary-material statement; checklist.",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC W12",
  "source_reviewer_labels": ["EIC"]
}
```

### REV-S5 (routed seat: EIC)

```json
{
  "item_id": "REV-S5",
  "transport_ref": "S5",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor",
  "inherited_criterion": {
    "roadmap_text": "Add the missing compute and answer Q8 [Yes]; make the Q16 proof cross-check wording explicit"
  },
  "operationalization": {
    "fully_addressed": "As the NeurIPS AC: the compute reporting now includes the items Round 1 found missing (training wall-clock times, and the compute of the synthetic and U-Net experiments), and checklist Q8 is answered [Yes] with a pointer to it. AND the checklist Q16 justification explicitly states that LLMs were used to cross-check the written proofs."
  },
  "expected_change_surface": "NeurIPS checklist Q8 (line 1588) and Q16; Appendix E compute paragraph.",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC W13",
  "source_reviewer_labels": ["EIC"]
}
```

### REV-S6 (routed seat: R1 — Methodology)

```json
{
  "item_id": "REV-S6",
  "transport_ref": "S6",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor",
  "inherited_criterion": {
    "roadmap_text": "Remove known test-train near-duplicates (for example ciFAIR-10) from the unseen reference and rerun the public-model control"
  },
  "operationalization": {
    "fully_addressed": "As the contamination-aware methodologist: the public-model control is rerun with an unseen reference from which known CIFAR-10 test-train near-duplicates have been removed, via ciFAIR-10 or a stated pixel/feature near-duplicate threshold. The deduplication method and the number removed are stated, and the rerun's seen/unseen =L and landing values, or their change from the original unseen reference, are reported."
  },
  "expected_change_surface": "§5.2 control description (line 211); Appendix F unseen reference; Table 3 / Table 18; possibly a new sensitivity table.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Methodology W3; Perspective W5",
  "source_reviewer_labels": ["R1", "R3"]
}
```

### REV-S7 (routed seat: R1 — Methodology)

```json
{
  "item_id": "REV-S7",
  "transport_ref": "S7",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor",
  "inherited_criterion": {
    "roadmap_text": "Record hand-over distance and report landing conditional on it, or run the fixed-handed-state control"
  },
  "operationalization": {
    "fully_addressed": "As the component-swap methodologist: either (A) exact→net reruns record the hand-over distance (state-to-image distance at the switch), and landing is reported conditional on it, for example in hand-over-distance bins, for at least the public model; or (B) a control is reported that holds the handed state fixed and varies the late field. In either case the text says how much of the landing level the late field accounts for, as opposed to the hand-over."
  },
  "expected_change_surface": "§5.2 lines 252-253 ('its landing level reflects that hand-over as well as the late field; we did not record the hand-over distance'); Appendix E window swaps; new table or figure.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Methodology W8 (DA M1)",
  "source_reviewer_labels": ["R1"]
}
```

### REV-S8 (routed seat: R1 — Methodology)

```json
{
  "item_id": "REV-S8",
  "transport_ref": "S8",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor",
  "inherited_criterion": {
    "roadmap_text": "Restrict the 2000-image clause of the contribution list to landing"
  },
  "operationalization": {
    "fully_addressed": "As the methodologist: the contribution list's clause on the 2000-image model claims only that it lands on training images from σ = 5. It does not say the model 'settles' or is chosen there, matching Table 3 (=L 0.558 seen vs 0.294 unseen at s = 5)."
  },
  "expected_change_surface": "§1 contributions lines 53-55 ('Models that memorise settle on and land on training images from σ = 5' / 'and so does the 2000-image model').",
  "equivalence_policy": "allowed",
  "source_reviewer": "Methodology W10",
  "source_reviewer_labels": ["R1"]
}
```

### REV-S9 (routed seat: R1 — Methodology)

```json
{
  "item_id": "REV-S9",
  "transport_ref": "S9",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor",
  "inherited_criterion": {
    "roadmap_text": "Release the subset EDM checkpoints"
  },
  "operationalization": {
    "fully_addressed": "As the methodologist: the reproducibility statement says the subset EDM checkpoints are released with the submission, or will be with the camera-ready version, and names where (anonymised link or supplement). It no longer says the weights are not released."
  },
  "expected_change_surface": "Reproducibility statement lines 490-491 ('the weights of the subset EDM models are not released with the submission'); checklist code/data items.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Methodology W11",
  "source_reviewer_labels": ["R1"]
}
```

### REV-S10 (routed seat: R2 — Domain)

```json
{
  "item_id": "REV-S10",
  "transport_ref": "S10",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor",
  "inherited_criterion": {
    "roadmap_text": "Use \"nearest-reference agreement\" for non-memorising models; reserve \"choice\" for on-atom endpoints"
  },
  "operationalization": {
    "fully_addressed": "As the memorisation-dynamics reviewer: for non-memorising models (the public and 1000-image models), the Figure 1(b) caption/labels and §5.2 use 'nearest-reference agreement' or an equivalent non-agentive term instead of 'choice'/'image chosen'. 'Choice' is used only for models or samples whose endpoints are on-atom."
  },
  "expected_change_surface": "Figure 1(b) caption and axis/legend labels; §5.2 (Round-1 anchor: l. 223 'almost equidistant from its two nearest training images').",
  "equivalence_policy": "allowed",
  "source_reviewer": "Domain W4",
  "source_reviewer_labels": ["R2"]
}
```

### REV-S11 (routed seat: R2 — Domain)

```json
{
  "item_id": "REV-S11",
  "transport_ref": "S11",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor",
  "inherited_criterion": {
    "roadmap_text": "Rephrase the parameterisation-null attribution (consistency of any denoiser at bounded distance, not c_skip alone)"
  },
  "operationalization": {
    "fully_addressed": "As the EDM-preconditioning reviewer: Appendix A.6 no longer attributes ϱ → 1 to the parameterisation (c_skip → 1) alone. It attributes it to the consistency of any denoiser at states whose distance to the atom stays bounded away from zero, and says the c_skip x null shows the network adds no contraction toward the atom beyond identity there, or gives an equivalent correct statement. Any main-text echo of the attribution, for example in the 'Not a better detector' paragraph, is consistent with it."
  },
  "expected_change_surface": "Appendix A.6 l. 754 ('therefore set by the parameterisation and says nothing about the sample'); 'Not a better detector' paragraph.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Domain W5",
  "source_reviewer_labels": ["R2"]
}
```

### REV-S13 (routed seat: R2 — Domain)

```json
{
  "item_id": "REV-S13",
  "transport_ref": "S13",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor",
  "inherited_criterion": {
    "roadmap_text": "State the main-text theorem in EDM coordinates or give the coordinate change once in §4"
  },
  "operationalization": {
    "fully_addressed": "As the ODE/diffusion theorist: wherever the theorem is stated in the main text, it is stated in EDM coordinates (n = |x − a|, Prop. C.1 form), or §4 gives the coordinate change between the flow-matching n_t = |tx − a| and the EDM quantity once, explicitly. If the theorem has moved entirely to the appendix under R5, the appendix statement must carry the coordinate link to the measured quantities, which is an equivalent fix."
  },
  "expected_change_surface": "§4 theorem statement; §6 l. 272 ('On EDM models we measure the quantities of Proposition C.1 in EDM'); Appendix C.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Domain W7",
  "source_reviewer_labels": ["R2"]
}
```

### REV-S14 (routed seat: R2 — Domain)

```json
{
  "item_id": "REV-S14",
  "transport_ref": "S14",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor",
  "inherited_criterion": {
    "roadmap_text": "Scope \"does not depend on the training set\" to these readouts, state the comparison's resolution, and reconcile with membership-inference results"
  },
  "operationalization": {
    "fully_addressed": "As the domain reviewer, three parts: (1) the §5.2 sentence 'A readout that is the same for both sets does not depend on the training set', or its successor, is scoped to these readouts (the nearest-image index and the d1/d2 threshold). (2) The resolution of the comparison is stated, as the size of difference detectable or excluded at n = 500. (3) At least one sentence reconciles it with reported membership-inference train/held-out signals on CIFAR-10 diffusion models (for example Carlini et al. 2023, Duan et al. 2023, or the cited Kaiser and Kollmann 2026 denoising gap)."
  },
  "expected_change_surface": "§5.2 line 212; adjacent §5.2 interpretation; §2 if the reconciliation is placed there.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Domain W8",
  "source_reviewer_labels": ["R2"]
}
```

### REV-S15 (routed seat: R2 — Domain)

```json
{
  "item_id": "REV-S15",
  "transport_ref": "S15",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor",
  "inherited_criterion": {
    "roadmap_text": "Add phase-transition and Gaussian-score accounts (Sclocchi et al. 2025; Wang and Vastola 2024) to §2 and Appendix A.2"
  },
  "operationalization": {
    "fully_addressed": "As the domain reviewer: Sclocchi et al. (2025, phase transition / hierarchical features fixed at intermediate noise) and Wang and Vastola (2024, Gaussian-score approximation at moderate-to-high noise) are cited with correct bibliographic details. Both are discussed in Appendix A.2, in the 'Two times' paragraph or equivalent, as accounts of when sample features are fixed. Both are mentioned at least briefly in §2."
  },
  "expected_change_surface": "§2; Appendix A.2 'Two times' paragraph; References.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Domain W9",
  "source_reviewer_labels": ["R2"]
}
```

### REV-S16 (routed seat: R3 — Perspective)

```json
{
  "item_id": "REV-S16",
  "transport_ref": "S16",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor",
  "inherited_criterion": {
    "roadmap_text": "Scope the broader-impact audit implications to this setting; name guidance, duplication and latent models as untested"
  },
  "operationalization": {
    "fully_addressed": "As the extraction-attack auditor: the broader-impact statement contains a sentence scoping its audit implications to the tested setting (32x32 CIFAR-10, class-conditional, unguided, deterministic Heun sampler, curated subsets without duplication). It explicitly names classifier-free guidance, duplicated training data and latent-space (text-to-image) models as untested factors."
  },
  "expected_change_surface": "Broader impact statement; §5.2 l.253 ('All swaps use one dataset, one deterministic sampler and the 18-step schedule') as the source of the limits.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Perspective W3",
  "source_reviewer_labels": ["R3"]
}
```

### REV-S17 (routed seat: R3 — Perspective)

```json
{
  "item_id": "REV-S17",
  "transport_ref": "S17",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor",
  "inherited_criterion": {
    "roadmap_text": "State the threat model and either soften the dual-use claim or add a per-sample TPR-at-low-FPR evaluation on the 2000-image model"
  },
  "operationalization": {
    "fully_addressed": "As the MI-evaluation auditor, the broader-impact text does two things. (1) It states the threat model behind the dual-use assessment: white-box denoiser access plus a candidate set from which the exact field is built, or an equivalent explicit threat model. (2) Either it softens 'adds little to existing membership-inference attacks' to an untested expectation, or the manuscript reports a per-sample evaluation on the 2000-image model: a swap-readout score against at least one reconstruction-based MI score, with TPR at a low FPR such as 1%."
  },
  "expected_change_surface": "Broader impact statement l.478 ('it adds little to existing membership-inference attacks, which need no exact field'); optional new appendix evaluation.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Perspective W4",
  "source_reviewer_labels": ["R3"]
}
```

### REV-S19 (routed seat: R3 — Perspective)

```json
{
  "item_id": "REV-S19",
  "transport_ref": "S19",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor",
  "inherited_criterion": {
    "roadmap_text": "Align checklist item 10's justification with the broader-impact statement"
  },
  "operationalization": {
    "fully_addressed": "As the auditor: the justification for checklist item 10 (broader impacts) describes what the broader-impact statement actually says. In particular, it no longer says the statement covers 'that the relative error suits audits rather than deployment' if the statement recommends something else. Consistency is checked against the revised broader-impact text."
  },
  "expected_change_surface": "NeurIPS checklist item 10 (l.1617); broader impact statement.",
  "equivalence_policy": "allowed",
  "source_reviewer": "Perspective W7",
  "source_reviewer_labels": ["R3"]
}
```

---

## new_standards

```json
[]
```

No Round-1 criterion was found materially incomplete. Three operationalization notes are recorded here so that Phase 2A applies them consistently. They are not new requirements.
- R1: part of the letter criterion ("The response letter names the venue and cycle") can be checked only once the response letter is admitted at Phase 2B. Phase 2A verifies the manuscript-side parts (footer, reference classing, related-work adjustment).
- R7: the letter's fallback wording ("no difference detected at resolution X") is read under the level-1 roadmap text, which requires a pre-justified equivalence margin. Under the committed pattern, the fallback alone without a stated margin is PARTIALLY_ADDRESSED.
- R8: the Required Item Details text "present the s = 1 and 0.5 results first" is a Round-1 requirement, but it is not in the roadmap row or the Acceptance criteria. It is therefore not part of `fully_addressed`, and the Phase 2A notes record its absence only as residual.

## consider items (no pre-commitment record)

- S12
- S18

[CONTRACT-ACKNOWLEDGED]
