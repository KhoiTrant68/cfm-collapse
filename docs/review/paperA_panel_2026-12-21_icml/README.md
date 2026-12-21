# Paper A: simulated full review for ICML 2027 (2026-12-21)

This is an AI-simulated peer review of `submit/pdf/A_icml_conf.pdf`. The PDF has 67 pages and was built from `paper_theory/main_conf.tex` in the working tree on `main`. That tree is 18524d2 plus the Thang-feedback revisions, which were not yet pushed.

The review ran with academic-research-skills 3.24.6 (academic-paper-reviewer v1.11.1) in `full` mode, under contract `reviewer/reviewer_full/v2`.

**Decision: Major Revision.** It follows from conditions F3 and F5, and F3 takes precedence.
- All six dimensions are at warn. There is no block and no fatal block.
- The Devil's Advocate has no CRITICAL rows.
- No seat found a mathematical error.
- Calibration is `NOT_CALIBRATED`.

## Read first

- **`author_letter.md`** is the review written for the author, in Vietnamese.
  - It holds 34 numbered changes: 1–7 required and 8–34 suggested.
  - `check_author_letter.py` passed its quotation and machine-line checks.
  - The script reports the item map as not matching. The package writes transport refs as `R1 (REV-1)`, a form the script's ref parser does not read, so it finds no roadmap refs at all. I checked by hand: the item map lists each of R1–R7 and S1–S27 exactly once.
  - Under template Rule 8, the letter carries a one-line note under its title.
- **`editorial_decision_package.md`** is the record. It holds:
  - the synthesizer's output (`work/synthesis.md`, which `check_panel_synthesis.py` passed on the first attempt);
  - the advisory attachments, in this order: suggested references, reviewer claim check, retraction (not run), and acronyms last.
- **The roadmap** has 34 items: 7 must fix (R1–R7), 24 should fix and 3 to consider (S1–S27).

## Fixes applied after the review

- **`fix_drafts_build.md`** holds the drafts B1–B7 for the build and cross-reference defects (letter items 4, 5, 6, 13, 16 and 17). The author approved them on 2026-12-21 ("Đưa vào cả hai"). They were applied in `revision_wip/paperA_panel_build_fixes.patch`.
  - Three sentences on page 8 were shortened from the drafts so that the body still ends on page 8. The last section of the file records the wording that was applied.

## Supporting files (`work/`)

- **Phase 0.** `phase0_field_analysis.md` (one level up) holds the Coverage section and the four reviewer configuration cards. The author confirmed it on 2026-12-21 with the reply "Duyệt, bỏ bản mở rộng".
- **Panel inputs.**
  - `contract.json`, `metadata.json`, `manuscript.txt`, the four `card_*.md` files and `SEAT_BRIEF.md`.
  - `manuscript.txt` is the text layer of the PDF with `[page N]` markers.
  - Pages 1–12 are cropped as two columns at x = 300 pt, so full-width floats can be cut at the gutter.
- **Seat reports.** `<role>.phase1.md` and `<role>.phase2.md` for eic, methodology, domain, perspective and da.
  - All ten conformance checks passed on the first run.
  - No seat filed a dissent.
- **Reviewer 1's receipts.** `methodology.extraction.md` and `methodology.receipts.md`.
  - There are 32 receipts, all `not_computable (scale_support_unknown)`.
  - The values are mean ± s.d. cells of Table 2: fractions of 2048 sources, with no integer scale.
- **Provenance.** `panel-provenance-input.json`, `panel-provenance.json` and `panel-provenance-carrier.json`. Build, validate and carrier validation all passed.
  - Role separation: true.
  - Within-panel context separation: true.
  - Blind to peer outputs: unknown.
  - One model family and one provider, so the correlated-error disclosure applies.
- **`dispatch_notes.md`** holds the dispatching session's disclosures:
  - no helper agents this round;
  - the contract hash;
  - the folder listings;
  - the text-layer limit;
  - card #1's pointer to a list the seats could not open;
  - how the claim-check judge ran.
- **`attachments/`** holds the raw output of the three advisory checks: suggested references, claim check (prompt, key and judge reply) and acronyms.

## Differences from the 2026-12-18 round

- **Manuscript.** It is 67 pages instead of 93. The appendix was cut to the proofs, and the experiments and protocols moved to the extended version.
- **No helpers.** There were no proof-audit or prior-work helpers. Each seat ran its own checks: proofs, arXiv look-ups and CPU recomputation.
- **Author letter.** There is an author letter, written from the ARS 3.24.6 template.

## Not reviewed, not run

- **Not reviewed.** The supplementary material: `submit/supp_A.zip`, the extended version `submit/pdf/A_icml.pdf`, and the code archive.
- **Not run.** The cross-model decision check and the retraction check, which is opt-in and was not requested.
- **Not emitted.** No `revision-roadmap` JSON, because no block manifest is bound to a LaTeX/PDF submission.
