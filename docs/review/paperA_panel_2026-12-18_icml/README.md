# Paper A: simulated full review for ICML 2027 (2026-12-18)

This is an AI-simulated peer review of `submit/pdf/A_icml_conf.pdf`, a 93-page PDF built from `paper_theory/main_conf.tex` on `main` at commit 9a75c86. It was run with academic-research-skills 3.24.2 (academic-paper-reviewer v1.11.1) in `full` mode, under contract `reviewer/reviewer_full/v2`. The decision is **Major Revision**, from conditions F3 and F5 (F3 takes precedence). All six dimensions are at warn, there is no fatal block, and the Devil's Advocate has no CRITICAL rows. Calibration is `NOT_CALIBRATED`.

## Read first
- `editorial_decision_package.md`: the record. It holds the decision letter, the revision roadmap (85 items: 15 must fix (R1–R15), 39 should fix and 31 to consider), the reviewer summaries and the synthesis working record. The advisory attachments follow it, with the acronym check last. `check_panel_synthesis.py` passed it.
- There is no `author_letter.md` in this round. ARS 3.24.2 has no author-letter step and no `check_author_letter.py`; the 2026-12-13 round ran on a newer ARS that had both.

## Supporting files (`work/`)
- `phase0_field_analysis.md` (one level up): the Coverage section and the four reviewer configuration cards, as confirmed on 2026-12-18 without the extended version.
- `contract.json`, `metadata.json`, `manuscript.txt`, the four `card_*.md` files and `SEAT_BRIEF.md`. `manuscript.txt` is the cropped text layer of the PDF, with `[page N]` markers.
- `<role>.phase1.md` and `<role>.phase2.md` for each of eic, methodology, domain, perspective and da. All Phase 1 and Phase 2 conformance checks passed, and none of the reports files a dissent.
- `methodology.extraction.md` and `methodology.receipts.md`. The receipts cover 44 claims: 40 consistent, 4 not_computable and 0 mismatch. They recompute byte-identically.
- `panel-provenance-input.json`, `panel-provenance.json` and `panel-provenance-carrier.json`. Build, validate and carrier validation all passed. The recorded values:
  - role separation: true;
  - within-panel context separation: true;
  - blind to peer outputs: unknown;
  - one model family and one provider (claude/anthropic), so the correlated-error disclosure is required.
- `dispatch_notes.md`: the dispatching session's disclosures about how the panel ran. The synthesizer received them; they are not evidence.
- `synthesis.md`: the synthesizer's output as checked; `check_panel_synthesis.py` passed it on the first attempt. The package is this file with the attachments appended.
- `proof_audit/` and `prior_work/`: notes from the non-seat helper agents. In each folder, `notes.json` holds each helper's result and its refute-verifier's verdicts.
  - Proof audit: 10 scopes (H1–H10, Appendices B–F). Only Reviewer 1 received these notes. The helpers raised 57 issues, all minor; the verifiers confirmed 36, partly confirmed 20 and refuted 1.
  - Prior work: 6 scopes. P1–P5 went only to Reviewer 2, and P6 (privacy, replication and copy detection) went only to Reviewer 3. The helpers raised 49 issues, all minor, and 33 missing-work suggestions; the verifiers confirmed 31, partly confirmed 43, refuted 7 and could not decide 1.
  - The helpers saw no seat output.
- `finding_verification.md`: an advisory check of the 48 findings in the five Phase 2 reports. Each finding went to an agent that tried to refute it: 31 were confirmed, 16 partly confirmed and 1 (from Reviewer 1) refuted. No call that wrote the decision, the roadmap or the letter saw this file. `verify/` is empty; the per-finding checks are in this file.
- `attachments/`: the raw output of the suggested-reference check, the reviewer claim check (prompt, key and judge reply) and the acronym check.

## Run notes
- **Usage-limit cutoff.** An account usage limit stopped the first workflow run (`wf_7b2aa6a5-f12`) after 28 of its 45 calls had finished:
  - all five Phase 1 calls;
  - the Phase 2 calls of the Journal-Fit Reviewer and the Devil's Advocate;
  - Reviewer 1's numeric-extraction call;
  - the proof-audit helpers H1–H9 and the prior-work helpers P1–P6, with five of their refute-verifiers.

  The Phase 2 calls of Reviewers 1–3 had been dispatched but had made no tool call and written nothing. A continuation run (`wf_1c14da78-9dc`) ran the 17 calls that had not finished and the 8 that had not started, with the same prompts; all 25 finished. Finished first-run results were reused unchanged.
- **Stopped automatic resume.** Before the continuation, an automatic resume began re-running finished calls, among them Reviewer 1's extraction call, which made 11 read-only tool calls. It was stopped after about a minute. It wrote no file, and none of its output was used. A proof-audit note for H4 that a cut-off refute-verifier had already written was set aside before the continuation, which wrote a new one.
- **Peer-output visibility.** Seats could reach this folder through file tools, so `peer_outputs_visible` is recorded as unknown. A transcript audit covered all 86 agent contexts of both runs, including the cut-off and stopped ones.
  - No seat or helper opened another seat's file, and no seat opened a helper note addressed to another seat.
  - The Phase 2 calls of the Journal-Fit Reviewer, the Devil's Advocate and Reviewer 1 listed this folder. Reviewer 2's Phase 2 call listed `prior_work/`, which also holds P6, the note for Reviewer 3. These listings showed file names only.
  - `dispatch_notes.md` was written before the `prior_work/` listing was noticed, so it mentions only the three listings of this folder.
- **The claim-check judge.** `prompt.md` (about 439 KB) was embedded in the judge's task text rather than read from disk. The workflow harness put a fixed preamble before it and indented every line by two spaces. It also turned one U+001C control character, a PDF-extraction artefact in the text "gβ ≪ 1", into a line break. Otherwise the judge received `prompt.md` unchanged. The judge used no tool: it only returned its reply. It ran while the synthesizer was running, in its own context. Its output, like the other two attachments, was held outside this folder until the checker passed.
- **Web access.**
  - Seats and helpers fetched cited works from arXiv by identifier and searched arXiv with generic keywords. The Journal-Fit Reviewer opened the ICML 2027 call for papers and author instructions.
  - No web request used the manuscript's title or text.
  - The suggested-reference check sent only the reviewer-suggested titles and IDs to bibliographic indexes.
- **Differences from the 2026-12-13 round.**
  - The ARS version is older (3.24.2). Its contract template words D3 without the clause on premises about who benefits, who bears the cost and who is left out.
  - There is no author letter and no retraction attachment, because this install defines neither.
  - Prior-work note P6 went to Reviewer 3; in the 2026-12-13 round, only Reviewer 2 received prior-work notes.
- **The synthesizer ran twice.** The usage limit cut off the first synthesizer call (workflow `wf_5ed5ec35-1c8`) while it was writing `synthesis.md`; it had reached the Decision section. That partial file was moved out of this folder, unchecked and unused. The second call ran in a fresh context with the same prompt plus two lines: one adding `supplementary_extended_version.txt` to the files it must not open, and one asking it to write the file in a few large steps.
- **Not reviewed.** The supplementary material: `submit/supp_A.zip` and the extended version `submit/pdf/A_icml.pdf`. `supplementary_extended_version.txt`, the extended version's text layer, was made during the Phase 0 check to locate the items the manuscript defers to it. The transcript audit found that no seat, helper or judge opened it.
- **Not emitted.** No `revision-roadmap` JSON was emitted, because no block manifest is bound to a LaTeX/PDF submission.
- **Not run.** The cross-model decision check (`ARS_CROSS_MODEL` is unset) and the retraction check (opt-in, not requested).
- **Claim check and roadmap.** The claim-check judge marked two findings as contradicted by the manuscript, with quotes the script verified: the Journal-Fit Reviewer's W6 (Liu & Zuazua credited only in the appendix; App. A.3, p. 22 cites the same results) and Reviewer 1's W5 (the proof of Corollary 5.6(a) covers only 0 ≤ w ≤ wc; the proof of Proposition 5.5, Step 5, states the claim for every w ≤ wc). They underlie roadmap items R5 and R10. The attachment does not change the roadmap; the author decides.
- **Criteria-binding disclosure.** The synthesizer noted that only the Journal-Fit Reviewer and Reviewer 3 write the literal token `criteria_binding_unavailable`; the other three seats say the same in prose. It treated the prose as disclosure, and the checker passed.
