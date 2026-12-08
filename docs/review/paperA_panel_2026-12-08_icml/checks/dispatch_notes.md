# Dispatch notes — panel paperA-2026-12-08-icml

These are transport facts recorded by the dispatching session. They are not review findings, and nothing in the decision letter comes from them.

## Manuscript
- `manuscript.txt` is `pdftotext -layout -enc UTF-8` of `submit/pdf/A_icml.pdf`.
- That PDF was built locally (MiKTeX) on 2026-12-07 from `paper_theory/` at HEAD. It has 86 pages.
- Local MiKTeX pagination differs from the server's TeX:
  - In the local build, the ICML Conclusion runs about 10 lines onto p. 9.
  - In the server build, it reportedly ends at the bottom of p. 8.
- The Journal-Fit Reviewer's page-limit finding was made on the local build.

## Seats
- The five seats were fresh general-purpose subagents (claude-opus-5-5). They were dispatched together after the author accepted the four cards.
- Each seat stopped on API rate limits twice and was resumed in its own context. The resume messages carried no peer content.
- Transcript scan:
  - no tool input names another seat's file;
  - no tool result contains another seat's `contract_role:` line.
- The dispatcher re-ran `check_phase_conformance.py`: PASS for all five seats, both phases.
- The dispatcher also ran `check_panel_synthesis.py --layer1-only`: PASS.

## Provenance
- `review_panel_provenance.py` was run from an LF copy of the plugin's script and `shared/contracts/reviewer/*.json`.
  - Reason: the plugin cache stores those contracts with CRLF line endings, and their raw SHA-256 differs from the pinned contract hash.
  - The LF copy matches `e9712090…`.
- build: PASS. validate: PASS. build-carrier: PASS. validate-carrier: PASS. Carrier status: `valid`.

## Synthesis
- The synthesizer was a fresh general-purpose subagent. It stopped once on the 5-hour usage limit and was resumed in the same context.
- `check_panel_synthesis.py --synthesis` passed on the first attempt (exit 0), with no re-run.
- After the attachments were appended, it was re-run and still passed.
- `checks/editorial_decision.pre_attachments.md` is the letter as the synthesizer wrote it. The first 874 lines of `editorial_decision.md` are byte-identical to it.

## Attachments
- **#1001**: `verify_panel_recommendations.py` was run on the R2 and R3 Phase 2 reports (exit 0).
  - Its stdout was cp1252 on this machine.
  - The one non-ASCII byte (the en dash in Stadler et al.) was transcoded to UTF-8. The report is otherwise unchanged.
  - The JSON is in `checks/suggested_refs.json`.
- **#1002**: `audit_panel_claims.py prompt` built the prompt for 32 findings.
  - The no-tool route, `claude -p --tools ""`, failed because the CLI's OAuth session had expired.
  - The unchanged `prompt.md` was then given to a general-purpose subagent of the session model (claude-opus-5-5). It read the file with the Read tool and wrote `checks/claims/reply.md` with one Write call, and was told to use no other tool or file.
  - It stopped on the usage limit after writing the reply. The reply has 32/32 lines, all valid JSON.
  - The report was rendered with `PYTHONUTF8=1`.
- **#849**: `check_acronyms.py --input manuscript.txt --lang en`.
