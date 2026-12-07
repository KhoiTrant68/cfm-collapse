[LEGACY-NO-CONTRACT]
# Phase 1 — Criteria Commitment (revision-blind), paper A re-review

- **Mode**: re-review, explicit legacy (`ARS_RE_REVIEW_LEGACY=1`), archived schema `shared/contracts/re_review/legacy/v1_0/precommitment.schema.json` (field set followed; this markdown is not machine-validated).
- **round_id**: `paperA-rereview-2026-12-07-icml`
- **input_manifest_hash**: not available. Legacy mode; no §11 input manifest, no Schema 7 machine roadmap (the Round-1 Synthesis Record says the `revision-roadmap/1.0` JSON core was not emitted because no block manifest was bound), no author-adjudication sidecar and no revision-evidence bundle exist for this round. No hash is invented.
- **Inputs read (Phase 1 withholding matrix respected)**: Round-1 `editorial_decision.md` (letter + Revision Roadmap + Synthesis Record), `eic.phase2.md`, `methodology.phase2.md`, `domain.phase2.md`, `perspective.phase2.md`, `da.phase2.md`, the four frozen cards (`card_eic.md`, `card_methodology.md`, `card_domain.md`, `card_perspective.md`), `contract.json`, `metadata.json`. Not read: original manuscript, revised manuscript, any diff or apply report, the response letter (`revision_response.md`), the author re-read file, `paper_theory/`, `submit/`, `results/`, other `docs/` files, git history.
- **Routing**: `card_mapped`
- **Routing normalization disclosure**: unlike the paper-B round, the Round-1 roadmap's `Source Reviewer` cells already use the closed §10 vocabulary (`EIC`, `R1`, `R2`, `R3`, `DA`). The strict §10 grammar was applied as written: (1) strip parentheticals, which removes "(EIC disputing; arbitrated)" (R5, S16), "(DA minor ii)" (S4), "(DA minor i)" (S9) and "(related questions EIC Q2, R2 Q3)" (S17); (2) no em-dash tails occur; (3) split on ","; (4) whole-token exact match. No token was dropped and no item is a parse failure. Seat-to-card map, from the cards' `Role` fields and the letter's Reviewer Summary: `EIC` → card #1 (Journal-Fit Reviewer, ICML SAC profile); `R1` → card #2 (Peer Reviewer 1, methodology: nonlinear ODE dynamics, validated numerics); `R2` → card #3 (Peer Reviewer 2, domain: diffusion/flow-matching theory, memorisation, guidance and composition); `R3` → card #4 (Peer Reviewer 3, perspective: ML privacy, extraction and replication). R6 and R7 carry only `DA`; with no non-DA label they route to `EIC` by rule. The DA seat is never a verification persona.
- **Name-collision note**: the transport refs `R1`–`R7` number must_fix roadmap items; the seat labels `R1`–`R3` name reviewers. In this file `REV-R<n>` and `letter_item_ref` are always item refs; `source_reviewer_labels` and "routed seat" are always seat labels.
- **Routing table**: EIC — REV-R1, REV-R2, REV-R3, REV-R4, REV-R6, REV-R7, REV-S1, REV-S2, REV-S3, REV-S4 (10); R1 (methodology) — REV-S5, REV-S6, REV-S7, REV-S8, REV-S9 (5); R2 (domain) — REV-S10, REV-S11, REV-S13 (3); R3 (perspective) — REV-R5, REV-S15, REV-S16, REV-S17, REV-S18, REV-S21 (6).
- **Criterion source mapping (legacy)**: the Round-1 roadmap has no separate `verification_criteria` column. `inherited_criterion.roadmap_text` is therefore the verbatim `Revision Item` cell of the roadmap table (level 1). For must_fix items `letter_text` is the verbatim **Acceptance criteria** line of the matching Required Item Details block (level 2); `letter_item_ref` = R<n>, derived from must_fix roadmap order. The ordinal check passes: the must_fix rows in immutable source order are R1..R7 (R5 sits after S14 and R6, R7 after S21 in the source-traceability checklist, but the R-numbering is contiguous in that order), and each has exactly one `R<n>` detail block.
- **item_id**: transport ref carried as `REV-<ref>` to satisfy the archived `^REV-` pattern. The Round-1 letter also assigns positional ids (REV-01 = R1 ... REV-04 = R4, REV-05 = S1 ... REV-18 = S14, REV-19 = R5, REV-20 = S15 ... REV-26 = S21, REV-27 = R6, REV-28 = R7, REV-29 = S22); each record heading gives that positional id for cross-reference. `transport_ref`, `obligation_class` and `round1_severity` are extra keys the dispatcher asked for and the archived schema does not have. Severity is copied verbatim from the roadmap `Severity` cell.
- **Venue / page limit**: ICML 2027 main track, unchanged from Round 1. Card #1 fixes the yardstick as an 8-page main text with an appendix reviewers need not read. Where an item adds main-text material, a main body over 8 pages (as counted by the venue style; Round-1 letter: "8-page main text") is recorded as a MADE_WORSE discriminator for must_fix items and as a condition of `fully_addressed` for should_fix items. This is level-4 inheritance (card + venue), not a new standard; for R3 it is also in the letter text.
- **Yardstick**: frozen Round-1 cards; no field-analyst regeneration.
- **Counts**: must_fix 7 · should_fix 17 · consider 5 (no record) · total 29.

---

## must_fix records

### REV-R1 (roadmap REV-01; routed seat: EIC — Journal-Fit Reviewer)

```json
{
  "item_id": "REV-R1",
  "transport_ref": "R1",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major (EIC W1); major (R2 W1)",
  "inherited_criterion": {
    "roadmap_text": "Make the significance case for the positive-prior regime explicit, and summarise in the main text what is known for shared-label/hard conditioning (Thm B.7)",
    "letter_text": "The main text (pages 1–8) contains (a) an explicit statement of why the positive-prior exact field is studied, without a worst-case ordering claim, (b) a sentence on what follows for shared-label CFG, and (c) a main-text summary of Thm B.7's conclusion, each checkable without opening the appendix.",
    "letter_item_ref": "R1"
  },
  "operationalization": {
    "fully_addressed": "As the ICML SAC (card #1), all three parts are found in pages 1–8 and each can be understood without opening the appendix. (a) An identifiable passage, expected in §1, gives an explicit reason why the exact-field, positive-prior (label-noise on identifying labels) regime is the object of study. The reason does not rest on the exact field bounding or ordering trained-sampler leakage: no 'worst-case', 'upper bound', 'conservative' or equivalent ordering language is used as the justification. (b) At least one sentence says what the results imply and do not imply for standard classifier-free guidance trained with condition dropout on shared class or text labels; at minimum, that the global positive-prior theorems do not cover that regime. (c) The main text states the conclusion of Thm B.7 in words, not only as a pointer 'see Theorem B.7': under hard conditioning with shared labels, the known results are local, and two-class conjunctions at ties receive positive probability for every w ≥ 0 (the conclusion recorded in Round-1 R2 W1 and R2 Q1).",
    "partially_addressed": "Only one or two of (a), (b), (c) are present in pages 1–8. Or (c) is only a pointer or theorem number without its conclusion. Or (a) is present but its justification is a worst-case or ordering claim (which R5 rules out). Or the material exists only in the appendix or only in the response letter.",
    "made_worse_discriminator": "The main text now states or implies that the positive-prior results cover shared-label CFG or deployed class/text composition. Or an existing main-text caveat on the regime (Round-1 anchors: §1 p. 2 'They do not arise for classifier-free guidance'; Table 1 caption l. 110 'For shared class or text labels only local results hold (Theorem B.7).') is removed without an equivalent replacement. Or the significance paragraph introduces a new unproven ordering claim. Or the main body exceeds the 8-page limit."
  },
  "expected_change_surface": "§1 introduction (Round-1 anchor: §1 p. 2 'They do not arise for classifier-free guidance'); Table 1 caption (l. 110); §2 and/or §5.5 for the Thm B.7 summary; possibly Contribution 1.",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC, R2",
  "source_reviewer_labels": ["EIC", "R2"]
}
```

### REV-R2 (roadmap REV-02; routed seat: EIC — Journal-Fit Reviewer)

```json
{
  "item_id": "REV-R2",
  "transport_ref": "R2",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major (EIC W1); major (DA M4)",
  "inherited_criterion": {
    "roadmap_text": "State explicitly what a reader should and should not conclude for trained samplers, given Prop. D.1 and Table 2",
    "letter_text": "A single main-text passage states the inferences that transfer to trained samplers and those that do not, cites Prop. D.1 and Table 2, and the \"What this means in practice\" paragraph and Section 9 are consistent with it.",
    "letter_item_ref": "R2"
  },
  "operationalization": {
    "fully_addressed": "As the ICML SAC (card #1): (a) one identifiable, contiguous main-text passage (expected in §1 or §6) states BOTH which inferences from the atom-versus-blend results transfer to trained or deployed samplers AND which do not; both lists are explicit, not left to scattered caveats. (b) The passage cites Prop. D.1 and Table 2 by name or number. (c) The 'What this means in practice' paragraph (or its successor) and §9 make no statement about trained samplers that goes beyond or contradicts the passage; for example, neither asserts that a trained sampler blends, or stays on its training set, as a consequence of the exact-field theorems when the passage says this does not transfer.",
    "partially_addressed": "Caveats are improved but still spread across §1, §6, §8 and the Impact Statement with no single passage. Or the passage lists only what does not transfer, or only what does. Or it cites only one of Prop. D.1 and Table 2. Or the passage exists but the practice paragraph or §9 is inconsistent with it.",
    "made_worse_discriminator": "The main text makes stronger transfer claims about trained samplers than the original (for example, presents exact-field blends or atoms as properties of trained samplers) without new evidence. Or existing caveats are removed (Round-1 anchor: §6 l. 363 'atom-versus-blend dichotomy of Section 5 thus does not') with nothing equivalent in their place. Or the main body exceeds the 8-page limit."
  },
  "expected_change_surface": "§1 'What this means in practice'; §6 (Round-1 anchor: §6 l. 363); §9 conclusion; possibly the Impact Statement.",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC, DA",
  "source_reviewer_labels": ["EIC", "DA"]
}
```

### REV-R3 (roadmap REV-03; routed seat: EIC — Journal-Fit Reviewer)

```json
{
  "item_id": "REV-R3",
  "transport_ref": "R3",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major (EIC W2); minor (R1 W8)",
  "inherited_criterion": {
    "roadmap_text": "Make the 8-page main text self-contained for the load-bearing claims",
    "letter_text": "Thm 5.2(a)/(c), the (S1)/(S2) template and Cor. C.13 are stated in pages 1–8, every symbol used in the Section 5 sketches is defined in the main text, and Section 7 contains at least one in-text numerical table, all within the 8-page limit.",
    "letter_item_ref": "R3"
  },
  "operationalization": {
    "fully_addressed": "As the ICML SAC (card #1), reading pages 1–8 only: (a) Thm 5.2(a) and 5.2(c) appear as formal statements (hypotheses and conclusion, not a prose gloss), including the hypotheses Round-1 R1 W8 found appendix-only (measurability, bounded variation near t = 1, the C versus C′ condition). (b) Template steps (S1) and (S2) are each stated, at minimum in a short formal line. (c) Cor. C.13 is stated: the extension of the 'exactly above w_c' two-atom threshold to any training set with the stated nearest-neighbour hypothesis. (d) Every symbol used in the §5 proof sketches, at least β, Θ and C′, is defined in the main text at or before first use (for example in a notation box). (e) §7 contains at least one table with numerical entries in the main text itself (not only a pointer to an appendix table). (f) The main body is within the 8-page limit.",
    "partially_addressed": "Some but not all of (a)–(e) are met. Or the statements are added only informally (prose summary without hypotheses). Or symbols are defined only after use or only in the appendix. Or the §7 numbers appear only in running text or in a figure without a table. Or (a)–(e) are met but the main body is over 8 pages.",
    "made_worse_discriminator": "The main body exceeds the 8-page limit. Or, to make room, main-text statements that Round-1 EIC W2 found complete (Thms 5.3, 5.4, Prop. 5.5) are cut to sketches or moved to the appendix. Or additional load-bearing content moves out of pages 1–8, or new undefined symbols are introduced in §5."
  },
  "expected_change_surface": "§5 opening (Round-1 anchor: §5 p. 4 'stated in Appendix A.3 and proved once in Appendix C.3.'); §5.1 and §5.2 sketches (anchor: §5.1 'are stated in full in Ap-'); a notation box; §7 'Exact fields' and evidence paragraphs.",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC, R1",
  "source_reviewer_labels": ["EIC", "R1"]
}
```

### REV-R4 (roadmap REV-04; routed seat: EIC — Journal-Fit Reviewer)

```json
{
  "item_id": "REV-R4",
  "transport_ref": "R4",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "minor (EIC W3); minor (R1 W3); major (DA M1)",
  "inherited_criterion": {
    "roadmap_text": "Scope the \"only intervention in this map\" headline so it does not contradict Table 1's endpoint-noise row",
    "letter_text": "Every main-text occurrence of the headline names a class that Table 1 does not contradict, and endpoint noise is either marked as outside that class or listed separately.",
    "letter_item_ref": "R4"
  },
  "operationalization": {
    "fully_addressed": "As the ICML SAC (card #1): enumerate every main-text occurrence of the headline claim about which interventions leave the training set (at least Contribution 1, the Figure 3 caption, §9, and any occurrence in the abstract, §1 or the Impact Statement). (a) Each occurrence names its class explicitly (for example 'combinations of exact fields of the unmodified data, with no added noise'), or refers to a class that is defined once, explicitly, in the main text; an undefined 'this map' does not count. (b) Reading Table 1 row by row, no row that belongs to the named class leaves the atoms under positive priors unless the headline itself names that row. (c) The endpoint-noise row (ρ > 0) is marked in Table 1 as outside the class, or listed in a separate block (for example 'changes to the data'). R4 is checked jointly with R6 for consistency, but its verdict is on this criterion alone.",
    "partially_addressed": "Some occurrences are scoped while others still use an unqualified 'only intervention in this map'. Or a class is named but the endpoint-noise row is neither marked nor separated. Or the scoping appears only in Table 1 and not in the headline sentences. Or endpoint noise is removed from the main text with no separate listing anywhere in pages 1–8.",
    "made_worse_discriminator": "The headline quantifier is stronger than in the original (for example the positive-prior or 'in this map' qualifier is dropped), or the unscoped headline appears in more main-text places than before. Or Table 1 gains rows that contradict the stated class."
  },
  "expected_change_surface": "Contribution 1 (§1); Figure 3 caption; §9 (Round-1 anchor: §9 p. 8 'composition is the only intervention in this map that'); Table 1 (anchor: row 'Endpoint noise ρ > 0'); possibly abstract and Impact Statement.",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC, R1, DA",
  "source_reviewer_labels": ["EIC", "R1", "DA"]
}
```

### REV-R5 (roadmap REV-19; routed seat: R3 — Perspective, Peer Reviewer 3)

```json
{
  "item_id": "REV-R5",
  "transport_ref": "R5",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major (R3 W1); major (DA M3)",
  "inherited_criterion": {
    "roadmap_text": "Remove or justify the \"worst-case reference\" framing of the exact field",
    "letter_text": "The manuscript no longer calls the exact field a worst-case reference without a stated ordering result, and any remaining risk-bounding language is consistent with the App. F.1 and F.2 learned-network results.",
    "letter_item_ref": "R5"
  },
  "operationalization": {
    "fully_addressed": "As the privacy and replication reviewer (card #4), either branch suffices, checked over the whole manuscript (main text, appendices and Impact Statement). Branch A: no sentence calls the exact field a 'worst-case' reference, and no sentence uses equivalent ordering language for it ('upper bound on risk', 'conservative audit', 'bounds what a trained sampler leaks'). The replacement wording ('idealised', 'memorising-limit' or plain 'reference') implies no ordering. Branch B: the manuscript states an explicit ordering result or argument, with its hypotheses and the leakage notion it orders, and explicitly reconciles it with App. F.1 (trained label-noise U-Nets: 0.170 of off-support samples nearer a pair average than either endpoint in SSCD space) and App. F.2 (a learned single-label-guidance network placing 0.92 of its sources at the midpoint in one seed). In both branches, any remaining risk-bounding language (for example a data holder ranking records with the exact field) does not present the exact-field ranking as conservative for blend-type leakage.",
    "partially_addressed": "'Worst-case' is removed in one location (§1 or App. A.1) but remains in the other, or in the Impact Statement. Or the term is replaced but the surrounding sentence still tells the data holder to use the exact field as an upper bound or conservative audit. Or an ordering argument is offered but not reconciled with the F.1 and F.2 results.",
    "made_worse_discriminator": "Stronger ordering or guarantee language about the exact field is added without a result. Or the counter-evidence (the F.1 0.170 SSCD blend-like share; the F.2 0.92 single-seed midpoint result) is removed or softened in the appendix so that the framing no longer meets a contradiction."
  },
  "expected_change_surface": "§1 introduction (Round-1 anchor: Intro l. 030 'to a data holder who evaluates the exact field as a worst-case'); App. A.1 (anchor: 'field returns for any label as a worst-case reference'); Impact Statement; App. F.1 and F.2 as consistency reference (anchor: App. F.2 l. 4208 'one seed places 0.92 of its sources at the midpoint').",
  "equivalence_policy": "allowed",
  "source_reviewer": "R3, DA (EIC disputing; arbitrated)",
  "source_reviewer_labels": ["R3", "DA"]
}
```

### REV-R6 (roadmap REV-27; routed seat: EIC — Journal-Fit Reviewer; DA-only source)

```json
{
  "item_id": "REV-R6",
  "transport_ref": "R6",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major (DA M1)",
  "inherited_criterion": {
    "roadmap_text": "Restate the headline mechanism as the sign rule on three or more fields (a subtracted intermediate field), naming the conjunction and negative-prompt recipes as instances",
    "letter_text": "Abstract, Contribution 1, Figure 3 caption, Section 9 and Impact Statement state the blend condition as a property of signed combinations of three or more fields with a subtracted intermediate field, and none of them is contradicted by the App. F.2 negative-prompt result.",
    "letter_item_ref": "R6"
  },
  "operationalization": {
    "fully_addressed": "As the ICML SAC (card #1), comparing statements against the theorem and proposition statements (not proofs): (a) each of the five surfaces — Abstract, Contribution 1, Figure 3 caption, §9, Impact Statement — states the blend condition as a property of signed combinations of three or more exact fields with a subtracted field of intermediate (prior) log-odds. Composition or the conjunction may be named, but as an instance, not as the mechanism. (b) Somewhere in the main text, both the conjunction and the negative-prompt recipe (positive prompt plus a milder negative prompt favouring the same atom, over an unconditional base) are named as instances (roadmap text). (c) None of the five surfaces says or implies that only composition or conjunction can blend, or that negative prompting cannot; so none is contradicted by the App. F.2 0.316 result. (d) The restatement matches Thm 5.2 (two fields never blend) and Prop. 5.5 (the sign condition is necessary, not sufficient): it uses 'requires' / 'can blend only if' rather than 'blends whenever'.",
    "partially_addressed": "Some of the five surfaces carry the sign-rule statement while others still locate the mechanism in 'composition'. Or the sign rule is stated but a residual 'composition is the only ...' sentence remains on one of the five surfaces. Or the negative-prompt instance is not named anywhere in the main text. Or the Impact Statement is unchanged.",
    "made_worse_discriminator": "The restatement turns the necessary sign condition into a sufficient one (for example, 'three fields with a subtracted intermediate field leave the training set'), contradicting Prop. 5.5 as stated. Or the 0.316 negative-prompt result is removed or recast in App. F.2, Figure 7(a) or Table 6 so that it no longer contradicts a composition-specific headline. Or the main body exceeds the 8-page limit."
  },
  "expected_change_surface": "Abstract; Contribution 1; Figure 3 caption; §9 (Round-1 anchor: §9 l. 438 'composition is the only intervention in this map that'); Impact Statement; §5.5 and Prop. 5.5 as reference; App. F.2 (anchor: l. 3933 'gives 0.316'), Figure 7(a), Table 6 as consistency reference.",
  "equivalence_policy": "allowed",
  "source_reviewer": "DA",
  "source_reviewer_labels": ["DA"]
}
```

### REV-R7 (roadmap REV-28; routed seat: EIC — Journal-Fit Reviewer; DA-only source)

```json
{
  "item_id": "REV-R7",
  "transport_ref": "R7",
  "priority": "must_fix",
  "obligation_class": "must_fix",
  "round1_severity": "major (DA M2)",
  "inherited_criterion": {
    "roadmap_text": "Correct App. A.1's general claim that blends arise only for conditions favouring different examples",
    "letter_text": "App. A.1 no longer claims in general that blends require conditions favouring different examples, and its wording matches Section 5.5 and Prop. 5.5.",
    "letter_item_ref": "R7"
  },
  "operationalization": {
    "fully_addressed": "As the ICML SAC (card #1): the App. A.1 sentence that blends arise 'for conditions that conflict at a tie: the composed conditions favour different examples' (Round-1 l. 802–803), or its successor, either (a) is explicitly restricted to the conjunction, with the same scope as the §5.5 sentence (Round-1 l. 348–349), or (b) is replaced by the necessary sign condition of Prop. 5.5 (a subtracted field with intermediate log-odds). No other sentence in App. A.1 states the general 'favour different examples' requirement. The resulting wording does not contradict §5.5 or Prop. 5.5 as stated.",
    "partially_addressed": "The A.1 sentence is restricted, but the same general claim remains elsewhere in A.1. Or it is replaced by wording that does not match §5.5 or Prop. 5.5 (for example, states the sign condition as sufficient, or mixes the conjunction-only and general readings).",
    "made_worse_discriminator": "The general 'conditions favouring different examples' claim spreads to the main text (§1, §5.5, §9 or the Impact Statement). Or §5.5's correctly scoped version is generalised. Or the gloss now states the Prop. 5.5 sign condition as sufficient."
  },
  "expected_change_surface": "App. A.1 (Round-1 anchor: l. 802 'The blend arises for conditions that conflict at a tie'); §5.5 (l. 348–351) and Prop. 5.5 as consistency reference.",
  "equivalence_policy": "allowed",
  "source_reviewer": "DA",
  "source_reviewer_labels": ["DA"]
}
```

---

## should_fix records (lighter form)

PARTIALLY_ADDRESSED derives on-criterion from the committed `fully_addressed` pattern. MADE_WORSE uses the generic protocol discriminator: the revision degrades the item's subject relative to the original manuscript.

### REV-S1 (roadmap REV-05; routed seat: EIC)

```json
{
  "item_id": "REV-S1",
  "transport_ref": "S1",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor (EIC W4)",
  "inherited_criterion": {
    "roadmap_text": "Rewrite the abstract for the general reader: lead with the question and the two-atom threshold, describe the spectral criterion and sign rule in plain words, and drop appendix theorem numbers"
  },
  "operationalization": {
    "fully_addressed": "As the ICML SAC: (a) the abstract opens with the question (which interventions keep the exact conditional flow on its training set) and gives the two-atom threshold (w_c = 1/sinh² B, or an equivalent statement of the threshold) as the lead result. (b) The spectral criterion and the sign rule are described in plain words; specialist terms flagged in Round 1 ('hyperbolic profiles', fields that 'share an equilibrium', 'intermediate prior log-odds') are either paraphrased or briefly glossed, not left undefined. (c) The abstract contains no appendix theorem numbers (Round-1 anchor: 'Theorems B.5 and B.7')."
  },
  "expected_change_surface": "Abstract (Round-1 anchor: Abstract p. 1 '(Theorems B.5 and B.7)').",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC",
  "source_reviewer_labels": ["EIC"]
}
```

### REV-S2 (roadmap REV-06; routed seat: EIC)

```json
{
  "item_id": "REV-S2",
  "transport_ref": "S2",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor (EIC W5)",
  "inherited_criterion": {
    "roadmap_text": "Name in Contribution 3 the schedule classes prior work already covers (absolutely continuous, deviation square-integrable in log time); the new part is jumps and slow approach"
  },
  "operationalization": {
    "fully_addressed": "As the ICML SAC: Contribution 3 itself (not only App. C.1) names the schedule classes prior work already covers — absolutely continuous schedules whose deviation from the limit is square-integrable in logarithmic time (for example eventually constant schedules) — and identifies the new part as schedules with jumps and arbitrarily slow approach to the limit."
  },
  "expected_change_surface": "Contribution 3 (§1); App. C.1 as reference (Round-1 anchor: App. C.1 p. 34 'when the deviation of the weight from its limit is square integrable in logarithmic time.').",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC",
  "source_reviewer_labels": ["EIC"]
}
```

### REV-S3 (roadmap REV-07; routed seat: EIC)

```json
{
  "item_id": "REV-S3",
  "transport_ref": "S3",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor (EIC W6); minor (R1 W2)",
  "inherited_criterion": {
    "roadmap_text": "State in the contributions and abstract that the exact threshold is known for the two-atom case and symmetric configurations, and elsewhere is sufficient or a test at a given profile; optionally prove the fold case (R1 W2)"
  },
  "operationalization": {
    "fully_addressed": "As the ICML SAC: both the abstract and the contribution list state that the exact threshold is known for the two-atom case and for symmetric configurations (common equilibrium), and that elsewhere the threshold is only sufficient, or the criterion is a test applied at a given profile. 'In any dimension' does not appear without that qualification. A fold-case proof is optional; its absence is not a gap. If a fold-case proof is added, the qualification may be widened only to what it proves."
  },
  "expected_change_surface": "Abstract; Contribution 1 and the contribution list; §5.4 (Round-1 anchor: §5.4 p. 6 'The common equilibrium of (d) holds in symmetric'); App. C.9 (anchor: 'other nonhyperbolic profiles, such as folds').",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC, R1",
  "source_reviewer_labels": ["EIC", "R1"]
}
```

### REV-S4 (roadmap REV-08; routed seat: EIC)

```json
{
  "item_id": "REV-S4",
  "transport_ref": "S4",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor [SEVERITY-SOURCE: letter-fallback] (EIC minor issue 3); minor (R1 W5)",
  "inherited_criterion": {
    "roadmap_text": "Label the fixed-step RK4 stress test (Table 13) a sanity check that cannot fail, or drop it from the main-text evidence"
  },
  "operationalization": {
    "fully_addressed": "As the ICML SAC: in §7, the fixed-step RK4 stress test (Table 13) is either explicitly labelled a sanity or consistency check that cannot fail, and is not counted among the checks that 'agree with the theorems', or it is no longer cited as main-text evidence. No main-text sentence presents it as corroboration."
  },
  "expected_change_surface": "§7 'Exact fields' (Round-1 anchor: §7 'proofs; where they can fail they agree with the theorems'); Table 13 reference.",
  "equivalence_policy": "allowed",
  "source_reviewer": "EIC, R1 (DA minor ii)",
  "source_reviewer_labels": ["EIC", "R1"]
}
```

### REV-S5 (roadmap REV-09; routed seat: R1 — Methodology)

```json
{
  "item_id": "REV-S5",
  "transport_ref": "S5",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor (R1 W1)",
  "inherited_criterion": {
    "roadmap_text": "Make the Lyapunov–Perron step of Thm 5.4 explicit: name the constants, fix δ once, show the D_η f bound from Step 2, or cite a theorem whose hypotheses are verified"
  },
  "operationalization": {
    "fully_addressed": "As the ODE-dynamics reviewer (card #2), either branch suffices. Branch A: App. C.7 Step 4 (or its successor) names each constant that was a generic 'C' (at least the cutoff constant and the norm constant), states the order in which the constants and δ are chosen, with δ fixed once and not shrunk after κ has been fixed using it, and derives in at least one explicit line that sup over |(y, η)| ≤ ϱ of |D_η f| ≤ δ for τ ≥ T_δ follows from the Step 2 off-tie bound (the e^{-cβ} factor beating the β² growth of the η-derivative). The contraction and fixed-point estimates close with these named constants. Branch B: Step 4 cites a specific nonautonomous invariant-manifold (exponential-dichotomy) theorem by reference and number, and each of its hypotheses is verified in the text for the present system."
  },
  "expected_change_surface": "App. C.7 Step 4 (Round-1 anchor: 'Two inputs at sup-distance'); possibly App. C.7 Step 2.",
  "equivalence_policy": "allowed",
  "source_reviewer": "R1",
  "source_reviewer_labels": ["R1"]
}
```

### REV-S6 (roadmap REV-10; routed seat: R1 — Methodology)

```json
{
  "item_id": "REV-S6",
  "transport_ref": "S6",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor (R1 W4)",
  "inherited_criterion": {
    "roadmap_text": "Mark the near-threshold law as formal in the Figure 2 caption and Section 7, or prove continuity at w_c"
  },
  "operationalization": {
    "fully_addressed": "As the ODE-dynamics reviewer, either branch suffices. Branch A: both the Figure 2 caption and §7 describe the near-threshold law P0 ≃ √(2/π)(w/w_c − 1)/cosh B as formal (or an equivalent word), and say or imply that neither continuity nor linearity at w_c is proved. Branch B: a proof of continuity of the blend probability at w_c is given (appendix allowed, with a main-text pointer), and the main text claims no more than is proved; a continuity proof does not license calling the linear law established, so the linear form is still marked formal unless it too is proved."
  },
  "expected_change_surface": "Figure 2 caption (Round-1 anchor: 'Exact-flow computations (Table 15) collapse on the law'); §7; App. C.6.",
  "equivalence_policy": "allowed",
  "source_reviewer": "R1",
  "source_reviewer_labels": ["R1"]
}
```

### REV-S7 (roadmap REV-11; routed seat: R1 — Methodology)

```json
{
  "item_id": "REV-S7",
  "transport_ref": "S7",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor (R1 W5)",
  "inherited_criterion": {
    "roadmap_text": "In Section 7, list which checks could fail and what each tests; describe the CIFAR fractions as uncertified magnitudes of a probability positive by Cor. C.13, and the certified bounds as certifying Γ(0) ≺ 0"
  },
  "operationalization": {
    "fully_addressed": "As the validated-numerics reviewer, all three in §7: (a) the text says which numerical checks could have failed and what each one tests (for example the implementation, the formal near-threshold law, or the size of a basin). The blanket claim 'where they can fail they agree with the theorems' is not left as the only description. (b) The CIFAR-10 midpoint fractions are described as uncertified magnitudes of a probability whose positivity follows from Cor. C.13, not as independent corroboration. (c) The certified bounds (interval Cholesky; the Prop. F.4 balls) are described as certifying the hypothesis Γ(0) ≺ 0, not as adding evidence beyond Thm 5.4(a)."
  },
  "expected_change_surface": "§7 (Round-1 anchor: §7 'proofs; where they can fail they agree with the theorems').",
  "equivalence_policy": "allowed",
  "source_reviewer": "R1",
  "source_reviewer_labels": ["R1"]
}
```

### REV-S8 (roadmap REV-12; routed seat: R1 — Methodology)

```json
{
  "item_id": "REV-S8",
  "transport_ref": "S8",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor (R1 W6; R1 W2 for the partial check)",
  "inherited_criterion": {
    "roadmap_text": "Close reproducibility gaps: fix the triangle/simplex orientation by construction and rerun Table 14; ship the rebuilt d = 8/32 summary script as canonical; finish or drop the \"partial\" critical-tie check and say so in the text; map results/ paths to the supplementary archive"
  },
  "operationalization": {
    "fully_addressed": "As the validated-numerics reviewer, all four parts, verified from the manuscript text (the archive itself is not visible to the verifier): (a) the triangle and simplex orientation in Table 14 is fixed by construction (for example vertices at prescribed angles), Table 14 is reported as rerun with it, and the text no longer says the orientation depends on the linear-algebra build or was unrecorded. (b) The text names the rebuilt d = 8 / d = 32 summary script as the canonical one shipped with the supplement. (c) The 'partial' critical-tie check is either completed and its result reported, or dropped, and the text says which. (d) Internal results/ paths are replaced by, or mapped to, supplementary-archive locations, so that no appendix reference points to an unresolvable internal path."
  },
  "expected_change_surface": "App. F.2 (Round-1 anchor: 'it depends on the linear-algebra build, and it was not recorded for Table 14'); Table 14; App. C.9 / F.2 critical-tie check; reproducibility or archive statement.",
  "equivalence_policy": "allowed",
  "source_reviewer": "R1",
  "source_reviewer_labels": ["R1"]
}
```

### REV-S9 (roadmap REV-13; routed seat: R1 — Methodology)

```json
{
  "item_id": "REV-S9",
  "transport_ref": "S9",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor (R1 W7)",
  "inherited_criterion": {
    "roadmap_text": "Qualify the abstract's \"a spectral test decides at hyperbolic profiles\" with the every-profile-hyperbolic and face conditions of Thm 5.4(c)"
  },
  "operationalization": {
    "fully_addressed": "As the ODE-dynamics reviewer: wherever the abstract and Contribution 1 say that a spectral test decides whether the blend has positive probability, they state both conditions of Thm 5.4(c): every profile is hyperbolic, and the face condition holds. Alternatively, the wording no longer claims that the test decides Pr(X1 = z) (for example, it claims only positivity from a single sink profile)."
  },
  "expected_change_surface": "Abstract (Round-1 anchor: 'tral test decides at hyperbolic profiles'); Contribution 1; §5.4 as reference.",
  "equivalence_policy": "allowed",
  "source_reviewer": "R1 (DA minor i)",
  "source_reviewer_labels": ["R1"]
}
```

### REV-S10 (roadmap REV-14; routed seat: R2 — Domain)

```json
{
  "item_id": "REV-S10",
  "transport_ref": "S10",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor (R2 W2)",
  "inherited_criterion": {
    "roadmap_text": "Label Prop. D.1(a) as standard (cite DiPerna–Lions or an ODE/transport text) and recentre Contribution 4 on D.1(b) and the velocity-versus-data-predictor contrast"
  },
  "operationalization": {
    "fully_addressed": "As the flow-matching theory reviewer (card #3): (a) Prop. D.1(a), that a flow with integrable Lipschitz bounds has an atomless endpoint law, is labelled standard or classical in App. D and cites a reference for it (DiPerna–Lions 1989 or a standard ODE or transport text). (b) Contribution 4 is recentred on D.1(b) (data predictors with a 1/ε factor, attracting fixed points with open basins) and the velocity-versus-data-predictor contrast. (c) Neither Contribution 4 nor the abstract presents D.1(a) as a new result."
  },
  "expected_change_surface": "Contribution 4 (§1); Abstract; App. D (Round-1 anchor: App. D l. 3490 'A velocity MLP with Lipschitz activations and a smooth time embedding on [0, 1] satisfies (a)'); §6; reference list.",
  "equivalence_policy": "allowed",
  "source_reviewer": "R2",
  "source_reviewer_labels": ["R2"]
}
```

### REV-S11 (roadmap REV-15; routed seat: R2 — Domain)

```json
{
  "item_id": "REV-S11",
  "transport_ref": "S11",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor (R2 W3)",
  "inherited_criterion": {
    "roadmap_text": "Write \"analogous to\" a spurious attractor (Pham et al., 2025) and state what differs (exact versus learned field; signed combination needed)"
  },
  "operationalization": {
    "fully_addressed": "As the flow-matching theory reviewer: in Table 3, and anywhere else the manuscript links a blend to a spurious attractor, the blend is called analogous to (not identified with) a spurious attractor in the sense of Pham et al. (2025). The same place states at least the two differences: the blend is a property of the exact field rather than a learned field, and it needs a signed combination of fields."
  },
  "expected_change_surface": "Table 3 (Round-1 anchor: l. 698 'attractor (Pham et al., 2025), related to mode interpolation (Aithal et al., 2024)'); any other glossary or related-work mention.",
  "equivalence_policy": "allowed",
  "source_reviewer": "R2",
  "source_reviewer_labels": ["R2"]
}
```

### REV-S13 (roadmap REV-17; routed seat: R2 — Domain)

```json
{
  "item_id": "REV-S13",
  "transport_ref": "S13",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor (R2 W5)",
  "inherited_criterion": {
    "roadmap_text": "Correct the attribution to Benton et al. (2024, Thm 1): a sufficient condition under a Lipschitz bound, not necessity (or give a counterexample)"
  },
  "operationalization": {
    "fully_addressed": "As the flow-matching theory reviewer: the §6 sentence citing Benton et al. (2024, Thm 1) attributes to it only a sufficient condition (regression loss controls the endpoint under a Lipschitz bound) and no longer says 'only with'. If the manuscript keeps a necessity claim, it is supported by a counterexample given or pointed to in the paper (for example in App. D) and is not attributed to Benton et al."
  },
  "expected_change_surface": "§6 (Round-1 anchor: §6 l. 351–352 'Small regression loss controls the endpoint only with a'); possibly App. D.",
  "equivalence_policy": "allowed",
  "source_reviewer": "R2",
  "source_reviewer_labels": ["R2"]
}
```

### REV-S15 (roadmap REV-20; routed seat: R3 — Perspective)

```json
{
  "item_id": "REV-S15",
  "transport_ref": "S15",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "major (R3 W1, parent)",
  "inherited_criterion": {
    "roadmap_text": "State in Section 7 or 8 the trained-network off-support fraction and the SSCD blend-like share (0.170), noting that trained label-noise samplers produce blend-like outputs the exact field excludes"
  },
  "operationalization": {
    "fully_addressed": "As the privacy and replication reviewer (card #4): §7 or §8 of the main text states (a) the trained-network off-support fraction (Round 1: 0.155–0.281), (b) the SSCD blend-like share of off-support samples (0.170, nearer a pair average than either endpoint), and (c) that trained label-noise samplers produce blend-like outputs that the exact field excludes under label noise. The main-text numbers agree with App. F.1, and the main body stays within the 8-page limit."
  },
  "expected_change_surface": "§7 (CIFAR-10 / learned-network paragraph) or §8 Limitations; App. F.1 as source.",
  "equivalence_policy": "allowed",
  "source_reviewer": "R3",
  "source_reviewer_labels": ["R3"]
}
```

### REV-S16 (roadmap REV-21; routed seat: R3 — Perspective)

```json
{
  "item_id": "REV-S16",
  "transport_ref": "S16",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor (R3 W2)",
  "inherited_criterion": {
    "roadmap_text": "Revise the Impact Statement and Section 1 so that fixed-step sampling is not presented as mitigation; cite both App. F.2 outcomes (logit coding lands at the midpoint; blow-up coding ejects)"
  },
  "operationalization": {
    "fully_addressed": "As the privacy and replication reviewer: (a) neither the Impact Statement nor §1 presents fixed-step sampling, or the need for stiff integration, as a reason for lower blend risk. (b) At least one of them says that whether fixed-step samplers reach the blend depends on the parameterisation and the floating-point representation. (c) Both App. F.2 outcomes are cited: in logit coding fixed-step RK4 lands at the midpoint (at fractions matching the exact basin probabilities), and in blow-up coding it ejects."
  },
  "expected_change_surface": "Impact Statement; §1 'What this means in practice'; App. F.2 as source (Round-1 anchor: 'This agreement is a rounding effect.').",
  "equivalence_policy": "allowed",
  "source_reviewer": "R3 (EIC disputing; arbitrated)",
  "source_reviewer_labels": ["R3"]
}
```

### REV-S17 (roadmap REV-22; routed seat: R3 — Perspective)

```json
{
  "item_id": "REV-S17",
  "transport_ref": "S17",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor (R3 W3)",
  "inherited_criterion": {
    "roadmap_text": "Name deployed settings that fit the positive-prior regime (per-record noised conditioning) and ones that do not (class/text CFG); if possible give B for the CIFAR-10 bandwidths"
  },
  "operationalization": {
    "fully_addressed": "As the privacy and replication reviewer: §1 or §8 of the main text names at least one deployed or concrete setting that fits the positive-prior regime (conditioning on per-record, identifying signals with noise augmentation; for example image-conditioned restoration, inpainting or super-resolution) and at least one that does not (class or text classifier-free guidance with condition dropout). Giving B for the CIFAR-10 bandwidths is optional ('if possible'); if given, it is labelled as an estimate with its basis. The main body stays within the 8-page limit."
  },
  "expected_change_surface": "§1 or §8; App. A.1 (Round-1 anchor: 'which has no direct analogue for class or text conditioning').",
  "equivalence_policy": "allowed",
  "source_reviewer": "R3 (related questions EIC Q2, R2 Q3)",
  "source_reviewer_labels": ["R3"]
}
```

### REV-S18 (roadmap REV-23; routed seat: R3 — Perspective)

```json
{
  "item_id": "REV-S18",
  "transport_ref": "S18",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor (R3 W4)",
  "inherited_criterion": {
    "roadmap_text": "State in Section 1 or 8 that ratio-based extraction criteria cannot flag exact midpoints by construction, while perceptual descriptors flag them as copies of an endpoint"
  },
  "operationalization": {
    "fully_addressed": "As the privacy and replication reviewer: §1 or §8 of the main text says, in one or two sentences, (a) that ratio-based extraction criteria (the (ℓ2, δ) / nearest-to-second-nearest ratio test) cannot flag an exact midpoint by construction, so that passing them is not evidence that a blend is safe, and (b) that perceptual descriptors (SSCD in App. F.1) flag such midpoints as copies of an endpoint. The main body stays within the 8-page limit."
  },
  "expected_change_surface": "§1 or §8; App. A.1 (Round-1 anchor: 'a blend is not a copy of either record'); App. F.1 as source.",
  "equivalence_policy": "allowed",
  "source_reviewer": "R3",
  "source_reviewer_labels": ["R3"]
}
```

### REV-S21 (roadmap REV-26; routed seat: R3 — Perspective)

```json
{
  "item_id": "REV-S21",
  "transport_ref": "S21",
  "priority": "should_fix",
  "obligation_class": "should_fix",
  "round1_severity": "minor (R3 W7)",
  "inherited_criterion": {
    "roadmap_text": "Regenerate Table 9 with the kept script and state whether the values match the original pass"
  },
  "operationalization": {
    "fully_addressed": "As the privacy and replication reviewer: App. F.1 reports Table 9 as regenerated with the kept (replacement) script and states explicitly whether the regenerated near-target fractions match the original pass. Any mismatch is reported with its size, and Table 9 shows the regenerated values or both sets. A statement that the script reproduces only the nearest-neighbour distances does not suffice."
  },
  "expected_change_surface": "App. F.1 (Round-1 anchor: 'The analysis script of this pass was not kept'); Table 9; any §7 sentence citing Table 9.",
  "equivalence_policy": "allowed",
  "source_reviewer": "R3",
  "source_reviewer_labels": ["R3"]
}
```

---

## new_standards

```json
[]
```

No Round-1 criterion was found materially incomplete. The following operationalization notes are recorded so that Phase 2A applies them consistently. They are not new requirements.
- **Requirement-only text is not part of `fully_addressed`.** Some Required Item Details carry wording that is in neither the roadmap row nor the Acceptance criteria. Following the paper-B precedent, these are not part of the committed pattern, and Phase 2A records their absence only as residual. This covers: R1 "Present the positive-prior threshold as the soft-label counterpart, not as 'the only intervention'" (the headline itself is covered by R4/R6); R2 "Address the stiff-boundary-layer reading the DA raises" (an ε⁻² Lipschitz scale at the tie); R3 "Shorten the Section 5.1/5.2 proof sketches" and "a two-row extract of Table 7" (any in-text numerical table satisfies (e)); R4 "This must be done together with R6" (consistency is checked, but each item gets its own verdict).
- **Page limit.** The 8-page condition comes from card #1 and the Round-1 target (level 4), and for R3 also from the letter. It is applied to the main body as the venue style defines it. Phase 2A should record how the page count was determined (for example from the compiled PDF page on which the main body ends).
- **R5 scope.** The criterion says "The manuscript", so R5 is checked over the main text, the appendices and the Impact Statement, not only §1 and App. A.1.
- **R6 / R7 persona.** Both are DA-only and route to EIC. The EIC card declares it does not verify proofs; the R6/R7 checks above compare statements with the stated Thm 5.2 / Prop. 5.5 / §5.5 text, which is within that persona.
- **S3 and S17 optional parts.** The fold-case proof (S3) and the CIFAR-10 B value (S17) are marked optional in the roadmap; their absence is not a residual gap.

## consider items (no pre-commitment record)

- S12 (REV-16)
- S14 (REV-18)
- S19 (REV-24)
- S20 (REV-25)
- S22 (REV-29)

Seat minor issues not raised to roadmap items (EIC, R2, R3 pass-through list in the letter) get no record either.

[CONTRACT-ACKNOWLEDGED]
