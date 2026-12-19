# Dispatch notes (2026-12-18 panel)

These are disclosures from the dispatching session about how the panel ran. They are not evidence, and they never enter the scoring matrix or the roadmap.

- Each seat ran a paper-blind Phase 1 call and then a paper-visible Phase 2 call, each in its own subagent context. Every call used one model (claude-opus-5-5, provider Anthropic).
- An account usage limit stopped the first run (workflow `wf_7b2aa6a5-f12`). By then these calls had finished:
  - all five Phase 1 calls;
  - the Phase 2 calls of the Journal-Fit Reviewer and the Devil's Advocate;
  - Reviewer 1's numeric-extraction call.

  The Phase 2 calls of Reviewers 1–3 had been dispatched, but they had made no tool call and written nothing. After the limit reset, a continuation run (`wf_1c14da78-9dc`) ran only the calls that had not finished, with the same prompts. Finished results were reused unchanged; no seat's Phase 1 or finished Phase 2 was run again.
- Before the continuation, an automatic resume began re-running finished calls. Among them was Reviewer 1's extraction call, which made 11 read-only tool calls. The resume was stopped after about a minute. It wrote no file, and none of its output was used.
- Reviewer 1 also ran a paper-visible numeric-extraction call. `recompute_receipts.py` computed the 44 receipts in Reviewer 1's card from that extraction (40 consistent, 4 not_computable, 0 mismatch), and they were injected into the card. The dispatching session re-ran the computation and got byte-identical receipts.
- Reviewer 1's Phase 2 call received proof-audit notes from 10 non-seat helper agents (scopes H1–H10, Appendices B–F). A refute-verifier checked each helper's result. The helpers raised 57 issues, all minor; the verifiers confirmed 36, partly confirmed 20 and refuted 1.
- Six more non-seat helpers compared the manuscript's citations with the cited works, each checked by a refute-verifier. Their notes P1–P5 went to Reviewer 2's Phase 2 call, and note P6 (privacy, replication and copy detection) went to Reviewer 3's. They raised 49 issues (all minor) and 33 missing-work suggestions. The verifiers confirmed 31, partly confirmed 43, refuted 7 and could not decide 1.
- One refute-verifier cut off by the usage limit had already written its note for scope H4. That file was set aside before the continuation, which wrote a new note.
- The helpers saw no seat output, and no seat received another seat's notes or output.
- Seats could reach the shared work folder through file tools and were told not to open other seats' files. A transcript audit covered all 86 agent contexts, including the cut-off and stopped ones. It found that no seat or helper opened another seat's file. Three Phase 2 calls listed the folder, which showed file names. `peer_outputs_visible` is therefore recorded as unknown.
- Seats and helpers fetched cited works from arXiv by identifier and searched arXiv with generic keywords. The Journal-Fit Reviewer opened the ICML 2027 call for papers and author instructions. No web request used the manuscript's title or text.
- The review covers the 93-page submission PDF: main text, references and appendix. No supplementary material and no extended version was given to any seat.
