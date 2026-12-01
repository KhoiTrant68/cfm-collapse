# Proposed "Use of large language models" paragraphs (2026-12-01)

These are proposals only. Under the revision rules the authors' LLM paragraph is never edited by an assistant, so nothing below has been applied: the authors copy it into `main.tex` themselves, if they want it.

The drafts close the gaps the disclosure check found (`paperA_disclosure.md`, `paperB_disclosure.md`). Each draft keeps every fact of the current paragraph and adds only:
- the tool names and versions;
- the human check of each kind of AI output;
- the AI review panels.

## What the authors must fill in

Values in `[[…]]` are placeholders. The session cannot supply them: this repository records only the tool used in the current revision sessions, not the tools of the earlier work.

| Placeholder | What is known | What the authors must supply |
|---|---|---|
| `[[TOOLS_EARLY]]` | Nothing in the repository | Tools and versions used before the revision sessions: experiment code, the first manuscript, the "model-based solver runs" that drafted the proofs of Thm 4.1 and Props C.1/C.2 in B, and the proof checks in A |
| `[[TOOLS_REVISION]]` | The revision sessions of 2026-11 to 2026-12 ran Anthropic's Claude (Claude Opus models in Claude Code); `provenance_input.json` of the review panels records `provider: anthropic`, `model_family: claude` | Confirm, and add the version string you want to print (e.g. "Claude Opus 4.x/5.x via Claude Code") |
| `[[HUMAN_CHECK_CODE]]` | — | How the authors checked AI-written code (e.g. reran scripts and compared against hand-computed cases) |

Delete any clause the authors cannot confirm. It is better to say less than to claim a check that was not done.

## Paper A (TMLR and ICLR)

> Parts of this work used large language models: [[TOOLS_EARLY]] and, for the revision of the manuscript, [[TOOLS_REVISION]]. They helped us write and run experiment and analysis code, restructure the manuscript and rewrite its prose for readers outside the field, redraw figures from the saved results, and cross-check printed numbers against the result files. They also served as additional checkers of the written proofs, and we used them to simulate reviews of drafts. The authors checked the code by [[HUMAN_CHECK_CODE]], read and approved every rewritten passage and redrawn figure, and wrote and verified all statements and proofs. The authors take full responsibility for every statement, proof and number in the paper.

How this meets the gaps:
- ICLR asks for the tool name; the two placeholders supply it.
- The human-check sentence covers the code, the text and the figures.
- The simulated-review clause makes the use of the AI review panels explicit.
- TMLR's policy (responsibility; no LLM authors) was already met and still is.

## Paper B (NeurIPS 2026, ICLR and TMLR layouts)

> Parts of this work were done with large language models: [[TOOLS_EARLY]] and, for the revision of the manuscript, [[TOOLS_REVISION]]. They wrote and ran experiment and analysis code under our direction, restructured and rewrote the manuscript for readers outside the field, redrew figures from the saved results, checked printed numbers against the result files and the written proofs step by step, and simulated reviews of drafts. We checked the code by [[HUMAN_CHECK_CODE]] and read and approved every rewritten passage and redrawn figure. The first drafts of the proofs of Theorem~\ref{thm:relerr} and Propositions~\ref{prop:trap} and~\ref{prop:heun} came from model-based solver runs, which we then checked, revised and verified, except the last-step hypothesis added to Proposition~\ref{prop:heun}(b) and~(e) in a later revision, which so far has been checked only by model-based audits; we wrote and verified all other proofs. We take full responsibility for every claim, proof and number in this paper.

How this meets the gaps:
- **Gaps 1–2 (tool name and version):** the placeholders. If a version is unknown, write that the version is not recorded.
- **Gap 3a (human check of code, text and figures):** the second sentence.
- **Gap 3b (the Prop. heun last-step hypothesis):** the wording cannot fix it. The protocol stays halted until an author checks that step by hand. After the check, drop the clause "except the last-step hypothesis … model-based audits" (the source comment above the paragraph says the same), and update checklist Q3 in `neurips_checklist.tex`.
- **Gap 4 (placement):**
  - In the NeurIPS layout the paragraph prints after the references, because NeurIPS counts everything before the references toward the 9 pages.
  - The checklist item "Declaration of LLM usage" is NeurIPS's own channel and already answers [Yes] with a pointer.
  - Recommendation: keep the paragraph after the references, and say in the checklist justification that it is there.
  - The other option is a one-line pointer before the references ("Use of large language models: see the statement after the references"), which costs one line on page 9. Page 9 of the NeurIPS layout has little or no spare space (not measured).

## Also

The comment above B's LLM paragraph (`paper_mechanism/main.tex`, the lines beginning "% 2026-11-24: Khoi verified …") names an author. The build strips comments, so the PDFs are clean. Remove the comment before any LaTeX source is shared with reviewers.
