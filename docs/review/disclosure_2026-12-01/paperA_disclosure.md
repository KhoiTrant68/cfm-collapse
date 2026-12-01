# Paper A: AI-use disclosure check (academic-paper `disclosure` mode)

- Manuscript: `paper_theory/main.tex` ("Which Interventions Keep a Conditional Flow on Its Training Set?")
- Venues: TMLR (primary, default build), ICLR 2027 (alternative layout, `\iclrversion`)
- Run date: 2026-12-01
- Protocol: `academic-paper/references/disclosure_mode_protocol.md` (venue track, `--venue=<v>`)
- Policy database: `academic-paper/references/venue_disclosure_policies.md` (v2)
- **Nothing in the paper was edited.** This report does not change the authors' "Use of large language models" subsection. The protocol halted for both venues, so it rendered no disclosure text, and none is suggested below.

## Summary

| Venue | disclosure_outcome | execution_status | halt_reason | Gaps against the venue requirements |
|---|---|---|---|---|
| TMLR | UNKNOWN | HALTED | UNCURATED_POLICY | Not evaluated by the protocol, because TMLR is not in the database. The notes in section 3 are for manual review only. |
| ICLR 2027 | REQUIRED | HALTED | UNRESOLVED_INPUT | 1 gap: the paragraph does not name the tool. |

## 1. Source paragraph (verbatim, `paper_theory/main.tex` lines 1642-1647)

> Large language models helped us write and run experiment and analysis code, restructure the
> manuscript and rewrite its prose for readers outside the field, redraw figures, and cross-check
> printed numbers against the result files. They also served as additional checkers of the written
> proofs. All statements and proofs are the authors' own. The authors take full responsibility for
> every statement, proof and number in the paper.

Placement: the subsection is printed unconditionally after the main text and before `\bibliography{refs}` (line 1684), in both the TMLR and ICLR builds.

## 2. Phase 2 intake: use records

These records come only from the paragraph. The task brief says this paragraph holds the AI-use facts, and this run treats it as the author-supplied inventory (`external_use_inventory_confirmed = KNOWN(list supplied)`). **The author should confirm that the list is complete.**

| # | Category | Use (paragraph wording) | Operation | Target | Tool identity |
|---|---|---|---|---|---|
| A1 | Analysis assistance (research use) | "write and run experiment and analysis code" | GENERATED (code), ANALYSED | CODE, RESULTS | UNKNOWN |
| A2 | Drafting / Revision assistance | "restructure the manuscript and rewrite its prose for readers outside the field" | **UNRESOLVED**: the line between EDITED and SUBSTANTIVELY_DRAFTED is uncertain, so the protocol does not choose the less restrictive label | WHOLE_PAPER | UNKNOWN |
| A3 | Visual assistance | "redraw figures" | UNRESOLVED (GENERATED vs EDITED) | RESEARCH_FIGURE_OR_MEDIA | UNKNOWN |
| A4 | Revision assistance (consistency checking) | "cross-check printed numbers against the result files" | OTHER_CONFIRMED (the closed set has no "checking numbers" operation; the author must map it) | RESULTS | UNKNOWN |
| A5 | Revision assistance (consistency checking) | "additional checkers of the written proofs" | OTHER_CONFIRMED (the author must map it) | CORE_ARGUMENT / RESULTS | UNKNOWN |
| A6 | Peer review simulation | **UNCERTAIN.** It is not stated in the paragraph. Repository logs show model review panels run on this manuscript: `docs/review/paperA_panel_2026-11-30/` and `docs/review/paperA_panel_2026-12-01_mlconf/`. The latter's `provenance_input.json` records `actor_type: model`, `model_family: claude`, `provider: anthropic`. | — | PEER_REVIEW_MATERIAL | Logged for A6 only. It cannot be used as the tool identity for A1-A5 (ledger rule 8). |

The paragraph does not mention research assistance (literature search), citation checking, or surface editing. Their state comes from the inventory assumption above, not from evidence. The author should confirm whether A6 falls under "additional checkers of the written proofs" or is a separate use.

Manuscript-level fact `ai_listed_or_proposed_as_author`: false as observed. The source has `\author{Anonymous authors}` (line 107), and the camera-ready author list is not yet written. The author should confirm.

## 3. TMLR: UNKNOWN / HALTED / UNCURATED_POLICY

TMLR is not in the venue database. Protocol step 1b applies: *"I do not have a curated executable policy for TMLR. You may paste the venue's current official AI policy for manual review, but I cannot render a venue-aligned bundle until its selectors, predicates, required facts, and placement channels are curated together."* No requirement checklist, gap ledger or disclosure text is produced for TMLR.

**Manual-review evidence only.** It does not enter Phase 2a/2b and is not added to the database. Source: https://jmlr.org/tmlr/editorial-policies.html, fetched 2026-12-01, section "LLM use policy for authors":
- "LLMs may be used as general-purpose assistive tools."
- "Whichever tools are used, authors are fully responsible for content on which they are listed as (co-) authors." This includes LLM output that "could be construed as plagiarism or scientific misconduct (e.g., fabrication of facts)."
- "LLMs are not eligible for authorship."
- Low-quality submissions that appear largely LLM-generated "will be closely examined".
- The fetched page states no explicit disclosure obligation, required content, or placement.

Informal observation, not a protocol result: nothing in the paragraph conflicts with this text. It states full author responsibility ("The authors take full responsibility for every statement, proof and number in the paper"), and no AI is listed as an author. A curated TMLR entry would be needed for an executable check.

## 4. ICLR 2027: REQUIRED / HALTED / UNRESOLVED_INPUT

Database row: ICLR, source https://iclr.cc/public/AuthorGuide, accessed 2026-04-09.

**Drift warning:** that URL returned HTTP 404 on 2026-12-01. Before submission, check the requirements against the current ICLR 2027 author guide and LLM policy. The database row may be stale for the 2027 cycle.

**Phase 2a, applicability:** REQUIRED. The confirmed uses A1-A5 fall within the ICLR rule ("Authors must disclose AI use"). The protocol records no ICLR exemption, and further uses could not reverse this.

**Phase 2a.1:** `ai_listed_or_proposed_as_author` is false as observed (section 2). There is no prohibited-use finding.

**Phase 2b, required-fact ledger, compared with the paragraph:**

| Requirement (ICLR row) | Met? | Evidence (quote) |
|---|---|---|
| Name the specific tool(s) used | **NO** (UNKNOWN) | The paragraph says only "Large language models". Ledger rule 4: "Generic labels such as 'an AI tool' do not satisfy tool/model/source fields." |
| Name the specific tasks assisted | YES | "write and run experiment and analysis code, restructure the manuscript and rewrite its prose for readers outside the field, redraw figures, and cross-check printed numbers against the result files. They also served as additional checkers of the written proofs." |
| Author acceptance of full responsibility ("the authors take full responsibility for the content") | YES | "The authors take full responsibility for every statement, proof and number in the paper." |
| Placement: a dedicated paragraph in the paper body | YES | Dedicated `\subsection*{Use of large language models}`, printed before the references in the ICLR build (lines 1642, 1684) |
| AI not listed as an author | YES (as observed) | `\author{Anonymous authors}` (line 107) |

**Gaps:**
1. **Tool name missing.** The paragraph never names the model, product or provider used for A1-A5. This is a required field, so the ledger stays UNKNOWN and the render halts before Phase 3.

**Open intake items.** They are not ICLR requirement gaps, but they must be resolved before a protocol render:
- The operation for A2 ("restructure ... rewrite its prose") is unresolved: EDITED or SUBSTANTIVELY_DRAFTED. Per Phase 2, the boundary is uncertain, so it stays unresolved.
- A4 and A5 are OTHER_CONFIRMED operations that need the author's mapping.
- A6 (logged model review panels) is UNCERTAIN: is it covered by the paragraph, or is it a separate use?
- `external_use_inventory_confirmed`: the author should attest that the paragraph lists every AI use.

**Rendered disclosure text:** none. Protocol: "`REQUIRED` produces disclosure blocks only with `execution_status=READY`", and ledger rule 6 forbids placeholder drafts. The ICLR check can be rerun once the author supplies the tool identity for each of A1-A5, plus the intake items above. The authors' paragraph stays unchanged; any added wording is the authors' decision.
