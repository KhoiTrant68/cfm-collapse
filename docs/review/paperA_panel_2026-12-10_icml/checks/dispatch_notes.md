# Dispatch notes — panel paperA-2026-12-10-icml

These are transport facts recorded by the dispatching session. They are not review findings, and nothing in the decision letter comes from them.

## Manuscript
- `manuscript.txt` is `pdftotext -layout -enc UTF-8` of `submit/pdf/A_icml_conf.pdf`.
  - That PDF is 81 pages, built on 2026-12-09 from `paper_theory/main_conf.tex`, the shortened conference version.
- `supplementary_extended_version.txt` is the same extraction of `submit/pdf/A_icml.pdf`.
  - That PDF is 90 pages, built from `paper_theory/main.tex`.

## Seats
- The five seats ran as fresh general-purpose subagents (claude-opus-5-5) in one workflow run (`wf_85772263-258`).
- Each seat ran Phase 1 and Phase 2 in its own context.
- Transcript scan of the tool calls:
  - in every seat, the Phase 1 file was written before the first access to the manuscript, the supplement or the LaTeX sources;
  - no seat accessed another seat's files.
- The domain seat fetched six arxiv.org abstract and PDF pages of cited works by identifier, as the brief allows.
- Disclosed process note: before reading the brief's exclusion list, the domain seat opened `field_analysis.md` and `cards_checkpoint.md` of this panel in one shell command.
  - Those files hold the panel set-up: page and token counts, the card list, and a pointer to the 2026-12-08 folder.
  - They hold no review content.
  - The seat reports this itself, and the synthesizer records it.
- The dispatcher re-ran `check_phase_conformance.py`: PASS for all five seats.
- The dispatcher ran `check_panel_synthesis.py --layer1-only`: PASS.

## Provenance
- `review_panel_provenance.py`: build PASS, validate PASS, build-carrier PASS, validate-carrier PASS.
- The contract SHA-256 matches the plugin template: `e9712090…`.

## Synthesis
- The synthesizer ran as a fresh general-purpose subagent (workflow run `wf_a8648916-ee4`).
- `check_panel_synthesis.py --synthesis` passed on the first attempt, with no retry.
- The dispatcher re-ran it before and after the attachments were appended: PASS both times.
- `checks/editorial_decision.pre_attachments.md` is byte-identical to the first 528 lines of `editorial_decision.md`.

## Attachments
- **#1001**: `verify_panel_recommendations.py` on the R2 and R3 Phase 2 reports, exit 0.
- **#1002**:
  - `audit_panel_claims.py prompt` built the prompt for 34 findings.
  - The unchanged `prompt.md` went to a general-purpose subagent of the session model. It was told to use only Read on that file and one Write.
  - Its reply has 34 of 34 lines, all valid JSON.
  - The report was rendered with `PYTHONUTF8=1`.
- **#849**: `check_acronyms.py --input manuscript.txt --lang en`.

## Advisory verification (not part of the letter)
- One skeptical subagent per finding checked all 41 seat findings; the critical/major ones were checked in workflow 1, the minor ones in workflow 2.
- Results are in `checks/finding_verification.md`.
- The synthesizer did not see them.
