# Paper A: simulated full review for ICML 2027 (2026-12-13)

This is an AI-simulated peer review of `submit/pdf/A_icml_conf.pdf`, an 87-page PDF built from `paper_theory/main_conf.tex`. It was run with academic-paper-reviewer v1.11.1 in `full` mode, under contract `reviewer/reviewer_full/v2`. The decision is **Major Revision**, from conditions F3 and F5. There is no fatal block, the Devil's Advocate has no CRITICAL rows, and calibration is `NOT_CALIBRATED`.

## Read first
- `author_letter.md`: the review, written for the authors. `check_author_letter.py` passed it.
- `editorial_decision_package.md`: the record. It holds the decision letter, the revision roadmap (R1–R46 must fix, S1–S2 should fix), the reviewer summaries and the synthesis working record. The advisory attachments follow it, with the acronym check last. `check_panel_synthesis.py` passed it.

## Supporting files (`work/`)
- `phase0_field_analysis.md` (one level up): the Coverage section and the four reviewer configuration cards, as confirmed.
- `contract.json`, `metadata.json` and `manuscript.txt`. The last is the cropped text extraction of the PDF.
- `<role>.phase1.md` and `<role>.phase2.md` for each of eic, methodology, domain, perspective and da. All Phase 1 and Phase 2 conformance checks passed, and none of the reports files a dissent.
- `methodology.extraction.md` and `methodology.receipts.md`. The extraction holds 182 GRIM claims; the receipts show 137 consistent, 45 not_computable and 0 mismatch. They recompute byte-identically.
- `panel-provenance-input.json`, `panel-provenance.json` and `panel-provenance-carrier.json`. Build, validate and carrier validation all passed. The recorded values:
  - role separation: true;
  - within-panel context separation: true;
  - blind to peer outputs: unknown;
  - one model family and one provider (claude/anthropic), so the correlated-error disclosure is required.
- `synthesis.md`: the synthesizer's output as checked. The package is this file with the attachments appended.
- `proof_audit/notes.json` and `prior_work/notes.json`: notes from the non-seat helper agents.
  - 10 proof-audit scopes and 6 prior-work scopes, each paired with a refute-verifier.
  - Only Reviewer 1 received the proof-audit notes, and only Reviewer 2 received the prior-work notes.
  - The helpers saw no seat output.
- `attachments/`: the raw output of the suggested-reference check, the reviewer claim check (prompt, key and judge reply) and the acronym check.

## Run notes
- **Peer-output visibility.** Seats could reach this folder through file tools, so `peer_outputs_visible` is recorded as unknown. A transcript audit found that no seat opened another seat's Phase 1 or Phase 2 file; some folder listings showed file names.
- **The Reviewer 2 card.** Reviewer 2 noticed that its card had changed on disk after it wrote it. Its transcript shows that only its own edits touched the file: a Python replacement run through Bash, followed by two Edit calls. No hook is configured.
- **The claim-check judge.** The judge received `prompt.md` by reading the file, because the file is about 388 KB. Its transcript shows only Read calls on that file, followed by the hand-back.
- **Web access.**
  - Seats and helpers fetched cited works from arXiv and opened the ICML 2027 call for papers.
  - No search used the manuscript's title or text.
  - The suggested-reference check sent only the reviewer-suggested titles and IDs to bibliographic indexes.
- **Not reviewed.** The supplementary material: `submit/supp_A.zip` and the extended version.
- **Not emitted.** No `revision-roadmap/1.1` JSON was emitted, because no block manifest is bound to a LaTeX/PDF submission.
- **Not run.** The cross-model decision check (`ARS_CROSS_MODEL` is unset) and the retraction check (opt-in, not requested).
