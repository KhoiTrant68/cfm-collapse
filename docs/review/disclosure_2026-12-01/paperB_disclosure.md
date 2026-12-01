# Paper B: AI-use disclosure check (academic-paper `disclosure` mode)

- Manuscript: `paper_mechanism/main.tex` ("Chosen Early, Landed Late: When Trained Diffusion Models Copy Their Training Images")
- Checklist: `paper_mechanism/neurips_checklist.tex`
- Venue: NeurIPS 2026 (`\neuripsversion` build, `neurips_2026.sty`). The file header names NeurIPS 2027 as the eventual target, and the 2026 style is a stand-in until the 2027 CFP is out.
- Run date: 2026-12-01
- Protocol: `academic-paper/references/disclosure_mode_protocol.md` (venue track, `--venue=NeurIPS`)
- Policy database: `academic-paper/references/venue_disclosure_policies.md` (v2), NeurIPS row
- **Nothing in the paper or checklist was edited.** The authors' "Use of large language models" subsection is unchanged. The protocol halted, so it rendered no disclosure text, and none is suggested below.

## Summary

| Venue | disclosure_outcome | execution_status | halt_reason | Gaps against the venue requirements |
|---|---|---|---|---|
| NeurIPS 2026 | REQUIRED | HALTED | UNRESOLVED_INPUT, plus one possible INCOMPATIBLE_FACT (see gap 3) | 4 gaps: tool name; version; human review not stated for code, prose and figures, and one proof step not yet human-checked; placement after the references in the NeurIPS build |

## 1. Source paragraph (verbatim, `paper_mechanism/main.tex` lines 1523-1532; the LaTeX comment on lines 1518-1522 is omitted)

> Parts of this work were done with large language models. They wrote and ran experiment and
> analysis code under our direction, restructured and rewrote the manuscript for readers outside the
> field, redrew figures, and checked printed numbers against the result files and the written proofs
> step by step. The first drafts of the proofs of Theorem~\ref{thm:relerr} and
> Propositions~\ref{prop:trap} and~\ref{prop:heun} came from model-based solver runs, which we then
> checked, revised and verified, except the last-step hypothesis added to
> Proposition~\ref{prop:heun}(b) and~(e) in a later revision, which so far has been checked only by
> model-based audits; we wrote and verified all other proofs. We take full responsibility
> for every claim, proof and number in this paper.

Placement: the subsection belongs to the `\paperstatements` macro (lines 1505-1559). The TMLR and ICLR builds print it before the references. In the **NeurIPS build it is printed after `\bibliography{refs}`** (line 1569: `\ifdefined\neuripsversion\paperstatements\fi`). The source comment on lines 1503-1504 gives the reason: everything before the references counts toward the 9-page limit.

Checklist item "Declaration of LLM usage" (`neurips_checklist.tex` lines 246-250): Answer `\answerYes{}`. Justification: "The section on the use of large language models states that they wrote and ran experiment code and produced first drafts of three proofs, which the authors then checked, and names the one proof step checked so far only by model-based audits." This matches the paragraph.

## 2. Phase 2 intake: use records

These records come only from the paragraph. The task brief says this paragraph holds the AI-use facts, and this run treats it as the author-supplied inventory (`external_use_inventory_confirmed = KNOWN(list supplied)`). **The author should confirm that the list is complete.**

| # | Category | Use (paragraph wording) | Operation | Target | Tool identity / version | Human review stated? |
|---|---|---|---|---|---|---|
| B1 | Analysis assistance (research use) | "wrote and ran experiment and analysis code under our direction" | GENERATED (code), ANALYSED | CODE, RESULTS | UNKNOWN / UNKNOWN | Not stated ("under our direction" describes supervision, not review of the output) |
| B2 | Drafting / Revision assistance | "restructured and rewrote the manuscript for readers outside the field" | **UNRESOLVED** (EDITED vs SUBSTANTIVELY_DRAFTED) | WHOLE_PAPER | UNKNOWN / UNKNOWN | Not stated |
| B3 | Visual assistance | "redrew figures" | UNRESOLVED (GENERATED vs EDITED) | RESEARCH_FIGURE_OR_MEDIA | UNKNOWN / UNKNOWN | Not stated |
| B4 | Revision assistance (consistency checking) | "checked printed numbers against the result files and the written proofs step by step" | OTHER_CONFIRMED (the author must map it) | RESULTS, CORE_ARGUMENT | UNKNOWN / UNKNOWN | n/a (checking use) |
| B5 | Drafting assistance (research use: proofs) | "The first drafts of the proofs of Theorem [relerr] and Propositions [trap] and [heun] came from model-based solver runs, which we then checked, revised and verified" | GENERATED | CORE_ARGUMENT, RESULTS | UNKNOWN / UNKNOWN | Yes, except: "the last-step hypothesis added to Proposition [heun](b) and (e) in a later revision, which so far has been checked only by model-based audits" |
| B6 | Peer review simulation | **UNCERTAIN.** It is not stated in the paragraph unless it falls under "model-based audits". Repository logs show model review panels run on this manuscript: `docs/review/paperB_panel_2026-11-30/`, `docs/review/paperB_panel_2026-12-01_mlconf/` and `docs/review/paperB_rereview_2026-12-01_neurips/`. `paperB_panel_2026-12-01_mlconf/provenance_input.json` records `actor_type: model`, `model_family: claude`, `provider: anthropic`. | — | PEER_REVIEW_MATERIAL | Logged for B6 only. It cannot be used as the tool identity for B1-B5 (ledger rule 8). | — |

Manuscript-level fact `ai_listed_or_proposed_as_author`: false as observed (`\author{Anonymous authors}`, line 122). The author should confirm.

## 3. NeurIPS 2026: REQUIRED / HALTED

Database row: NeurIPS, source https://neurips.cc/public/EthicsGuidelines, accessed 2026-04-09.

**Phase 2a, applicability:** REQUIRED. The database row says authors "must disclose any use of generative AI or LLMs during manuscript preparation, including writing, coding, and data analysis". Uses B1-B5 fall within it, and the protocol records no NeurIPS exemption.

**Phase 2a.1:** `ai_listed_or_proposed_as_author` is false as observed. The NeurIPS row prohibits using AI "to fabricate or falsify data", and nothing in the paragraph indicates this. There is no prohibited-use finding.

**Phase 2b, required-fact ledger, compared with the paragraph:**

| Requirement (NeurIPS row) | Met? | Evidence (quote) |
|---|---|---|
| Tool name | **NO** (UNKNOWN) | The paragraph says only "large language models" and "model-based solver runs". Ledger rule 4: generic labels do not satisfy tool fields. |
| Version, when known | **NO** (UNKNOWN; the paragraph does not say whether it is known) | No version is stated anywhere in the paragraph. |
| Specific tasks | YES | "wrote and ran experiment and analysis code ..., restructured and rewrote the manuscript ..., redrew figures, and checked printed numbers ... The first drafts of the proofs ... came from model-based solver runs" |
| Authors reviewed all AI-generated content | **PARTIAL** | Stated for the proofs: "which we then checked, revised and verified". Not stated for code, rewritten prose or redrawn figures (B1-B3). Explicitly not yet done by a human for one item: "except the last-step hypothesis added to Proposition [heun](b) and (e) in a later revision, which so far has been checked only by model-based audits". |
| Full human responsibility | YES | "We take full responsibility for every claim, proof and number in this paper." |
| Placement: Acknowledgements, or a separate "Use of AI Tools" subsection **before References** | **NO** (NeurIPS build) | `main.tex` line 1569: `\ifdefined\neuripsversion\paperstatements\fi`, which prints the subsection after `\bibliography{refs}`. It is before the references only in the TMLR and ICLR builds. |
| AI not listed as an author | YES (as observed) | `\author{Anonymous authors}` |

**Gaps:**
1. **Tool name missing** for every use record. This is a required field, so the render halts with UNRESOLVED_INPUT.
2. **Version missing.** The row requires it "if known", and the paragraph gives no version and does not say whether one is known. It stays UNKNOWN until the author says whether a version is known.
3. **Human review of AI-generated content is incomplete or unstated.**
   - (a) No review statement covers the code, the rewritten manuscript, or the redrawn figures. These are UNKNOWN.
   - (b) For the round-3 last-step hypothesis in Proposition [heun](b) and (e), the paragraph itself says that only model-based audits have checked it. The model drafted the first proof of Proposition [heun]. If the revised step is also AI-produced, the required human-review fact for that record is `KNOWN(false)`, which is INCOMPATIBLE under ledger rule 5. The protocol then halts and does not write an affirmative review sentence. If the step is not AI-produced, the fact stays UNKNOWN for that record.
   - The protocol does not suggest rewording this. The paragraph is accurate as it stands. The only fix is the authors' own human check of that step, after which they update their paragraph themselves. The LaTeX comment on lines 1518-1522 already records this plan.
4. **Placement.** In the NeurIPS build the subsection follows the References, but the database row places it in the Acknowledgements or in a subsection before the References. The source comment on lines 1503-1504 records why it was moved (the page limit). The authors should check where the current NeurIPS rules allow it. Moving the subsection does not require editing its text.

**Checklist consistency:** no gap. The checklist answer (Yes) and its justification match the paragraph, including the step checked only by model-based audits.

**Open intake items.** They are not NeurIPS requirement gaps, but they must be resolved before a protocol render:
- The operations for B2 and B3 are unresolved.
- B4 is an OTHER_CONFIRMED operation that needs mapping.
- B6 (logged model review panels) is UNCERTAIN: is it covered by "model-based audits" or "checked ... the written proofs step by step", or is it a separate use?
- `external_use_inventory_confirmed`: the author should attest that the paragraph lists every AI use.

**Policy drift advisory.** This affects the requirements above, and the authors should check the current NeurIPS rules before submission.
- The database row is dated 2026-04-09. Its "disclose any use ... including writing" requirement differs from the checklist's own wording: "if the LLM is used only for writing, editing, or formatting purposes and does not impact the core methodology ... declaration is not required."
- The NeurIPS 2025 LLM policy page (https://neurips.cc/Conferences/2025/LLM, fetched 2026-12-01) says: "The use of LLMs in implementing the method should be described in the experimental setup section (or equivalent)" when it is "an important, original, or non-standard component of the approach". It also says that writing-only use need not be declared. It is used here as context only.
- The URL https://neurips.cc/Conferences/2026/LLM returned HTTP 404 on 2026-12-01.
- Under the 2025 wording, the research uses B1 and B5 (running experiments, drafting proofs) may need to be described in the experimental-setup section or its equivalent, not only in a statements subsection. This is a drift note only: the protocol evaluates the database row and does not run the live page.

**Side note, outside disclosure scope:** the LaTeX comment on lines 1518-1522 names an author ("Khoi verified ..."). It does not appear in the PDF, but it would expose the author's name if the `.tex` source were shared with reviewers, e.g. as supplementary material.

**Rendered disclosure text:** none. Protocol: "`REQUIRED` produces disclosure blocks only with `execution_status=READY`", and ledger rule 6 forbids placeholder drafts. The NeurIPS check can be rerun once the author supplies the following:
- the tool identity and version state for each of B1-B5;
- human-review confirmation for B1-B3;
- the resolution of the Proposition [heun] step;
- the intake items above.

The authors' paragraph stays unchanged.
