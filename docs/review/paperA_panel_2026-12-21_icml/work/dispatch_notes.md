# Dispatch notes (2026-12-21 panel)

These are disclosures from the dispatching session about how the panel ran. They are not evidence, and they never enter the scoring matrix or the roadmap. The synthesizer did not receive this file.

## Execution

- **Contexts.** Each seat ran a paper-blind Phase 1 call and then a paper-visible Phase 2 call. Each call ran in its own subagent context, dispatched with the Agent tool. No workflow was used. Every call used one model (claude-opus-5-5, provider Anthropic).
- **Reviewer 1's extraction.**
  - Reviewer 1 also ran a paper-visible numeric-extraction call. It transcribed 32 mean ± s.d. cells of Table 2.
  - `recompute_receipts.py` marked all 32 `not_computable (scale_support_unknown)`. Each value is a fraction of 2048 sources, and the paper states no integer scale.
  - The receipts were injected into Reviewer 1's Phase 2 call, and its card reproduces them verbatim.
- **No retries.** All five Phase 1 lints and all five Phase 2 lints passed on the first run. No seat used a retry or filed a dissent.

## Differences from the 2026-12-18 round

- **No helpers.** No proof-audit or prior-work helper agents were run. Each seat did its own checks: proofs, arXiv look-ups and CPU recomputation.
  - Reason: the user did not opt into multi-agent workflows this round.
  - The proofs are largely unchanged since 2026-12-18 apart from renumbering.
- **Manuscript.** The reviewed file is the 67-page PDF (`submit/pdf/A_icml_conf.pdf`). Its appendix was cut to the proofs; the experiments, protocols and full related work moved to the extended version in the supplement.

## Contract hash

`contract.json` is the plugin template `shared/contracts/reviewer/full.json` with `generated_at` set to the run time. That is the only differing key.

The provenance builder pins `contract_sha256` to the template's bytes (`d958bc2a…`), so the provenance record carries the template hash, not the hash of this run's file (`c01458a4…`).

## Peer-output visibility

Seats could reach the work folder through file tools and were told not to open other seats' files. A transcript audit covered all 11 seat contexts.

- **Files opened.** No seat opened another seat's Phase 1, Phase 2, extraction or receipts file, any other seat's card, or any earlier panel.
- **Folder listings.** The Phase 2 calls of all five seats ran `ls -la` on the work folder, against the brief. Those listings showed file names only, including the names of peer outputs that existed at that moment.
- **Recorded value.** `peer_outputs_visible` is therefore recorded as unknown, as in the 2026-12-18 round.

## Limits of the inputs

- **Text layer.** `manuscript.txt` crops pp. 1–12 into two columns at x = 300 pt. Full-width floats on those pages can be cut at the gutter.
  - Two seats met this: Reviewer 1 on the velocity column of Table 2, and the Journal-Fit Reviewer on a Table 1 cell. Both checked the rendered page.
  - The brief told every seat to render a page when a float mattered.
- **Card #1.** It points to "the Coverage list, items 1–19". That list is in `phase0_field_analysis.md`, which the seats were not allowed to open. The Journal-Fit Reviewer counted the S-pointers in the manuscript directly instead.

## Other events

- **Devil's Advocate numerics.** The Devil's Advocate stopped one of its own slow numerical scripts in its scratch folder and re-ran a faster version. Only the second run's numbers are in its report.
- **Web access.**
  - Seats fetched cited works from arXiv by identifier and searched arXiv with generic keywords.
  - No web request used the manuscript's title or text.
  - The suggested-reference check sent only the reviewer-suggested titles and IDs to bibliographic indexes.
- **Claim-check judge.**
  - The judge read `attachments/claim_check/prompt.md` with the file-read tool and wrote its reply with the file-write tool. It was instructed to use no other tool. This differs from the tool-less call the skill describes.
  - The judge ran while the synthesizer was running, in its own context. No call that wrote the decision, the roadmap or the letter saw the attachments.

## Not reviewed

The supplementary material: `submit/supp_A.zip` and the extended version `submit/pdf/A_icml.pdf`. The code archive was not given to the panel either.

## Not run

- The cross-model decision check (`ARS_CROSS_MODEL` is unset).
- The retraction check (opt-in, not requested).
