contract_role: eic

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: warn
trigger: "an appendix sketch leaves a main-text claim uncheckable without the supplementary extended version"

### D6: venue_fit_and_contribution
score: warn
trigger: "some named audiences are not served by the results"

## Review Body

Journal-Fit Reviewer (Reviewer Configuration Card #1): senior area chair for ICML 2027 main-track full papers, working on the theory of diffusion and flow-matching models. I judge the submission (manuscript.txt) by the venue's general standards only. No conformance to formal venue criteria is claimed. I read the eight-page main text, the required statements, the reproducibility statement and the appendix organisation in full. I read the appendix proofs at the level needed to locate each headline proof and to see whether it is complete or a sketch. I used the supplementary extended version only to check what it holds and how it is numbered. I do not judge proof correctness or numerical status (Peer Reviewer 1), precedence against recent preprints or the learned-model experiments (Peer Reviewer 2), or privacy semantics (Peer Reviewer 3). My originality judgement takes the manuscript's own precedence statements (Section 2, Appendix C.1, Table 8) at face value and depends on Peer Reviewer 2's precedence map.

### Summary of the submission

The paper studies the exact conditional flow-matching field, the population minimiser for a finite training set, and asks which sampling interventions move its ODE endpoints off the training atoms. It assumes priors strictly positive on a common finite support, which is the case under Gaussian label noise on identifying labels. In that regime, positive mixtures of fields, fixed affine combinations of two fields and bounded nonnegative guidance schedules of bounded variation all end on an atom almost surely (Theorems 5.1 and 5.2; the fixed-strength core is conceded to prior work). A signed combination of three fields can charge an off-atom point, called a blend. At a two-atom tie, a blend requires a subtracted field with intermediate half log-odds (Proposition 5.5). The conjunction of compositional generation charges the midpoint exactly when w > w_c = 1/sinh²B, in every training set (Theorem 5.3, Corollary C.15). A spectral criterion classifies hyperbolic profiles in any dimension (Theorem 5.4). Under hard conditioning a two-field average already blends, and for shared labels only local results are given. A Lipschitz learned field has no endpoint atoms (Proposition D.1). Small learned networks (d ≤ 2) reach the blend only with an oracle input centred at the tie.

### Overall assessment

The theory is substantial, clearly scoped and in scope for the main track. A reader who works on the exact-score account of memorisation (Biroli et al., Raya & Ambrogioni, Kamb & Ganguli, Bertrand et al.) gains three things: an exact-limit statement of which modifications of the regression target can move endpoint mass off a finite training set; a sharp, memorable threshold; and a spectral tool. The advance over the closest convergence results is specific and stated up front. Liu & Zuazua (2026) leave open which nearest-support equilibria are reached, and this paper answers that question for signed constant-coefficient combinations. The main weakness at the venue level is the significance case. Of the two audiences the paper names, only memorisation theorists are served once the paper's own qualifiers are applied (W1). The other issues are about presentation and the submission package (W2–W8). The main text fits in eight pages and carries precise statements of the new results. Every headline result has a full proof in the submitted appendix, which is well signposted. A few peripheral main-text claims rest on sketches whose full proofs are only in the supplement, and that supplement is numbered differently from the submission. Preliminary overall signal, as input to the synthesiser and not a decision: borderline for the main track. In journal terms I lean towards Major Revision, because W1 requires rewriting the significance argument. No new result or experiment is required.

### S1: The scope is mapped honestly in the main text
Table 1 sets every intervention against the positive-prior regime, the hard regime with identifying labels and the hard regime with shared labels. It marks uncovered cells explicitly and lists what is out of scope. Section 8 and the last sentence of the abstract say that the results concern the regression target, not trained samplers. A main-track reader leaves knowing exactly where each result applies, which is uncommon for theory papers in this area.
**Evidence Anchor**: table: Table 1, p. 3 — three regime columns with "–: not covered" cells and the out-of-scope list in the caption

### S2: A sharp, memorable headline result
The conjunction threshold w_c = 1/sinh²B is exact, holds in every training set at a two-atom tie (Corollary C.15, including the nonhyperbolic case w = w_c through Theorem C.14), and has the interpretable asymptotic w_c ≈ 4e^{-2B}. Theorem 5.4 generalises it to a spectral test in any dimension. Main-track readers will remember and cite a result of this kind.
**Evidence Anchor**: equation: Eq. (7), Theorem 5.3, p. 5 — threshold w_c = 1/sinh²B

### S3: Precedence is stated up front and auditable
Contribution 3 concedes that the fixed-strength "only reweight" result follows from prior work and isolates what is new: arbitrary mixing measures and bounded-variation schedules. Appendix C.1 carries out the deduction from the prior results explicitly, and Table 8 sets every result beside the closest prior theorem. A precedence check therefore has a precise target.
**Evidence Anchor**: text: §1, Contributions item 3, p. 2 "this follows from Jiang & Ma (2026) with Liu"

### S4: The appendix is navigable for a reviewer with limited time
The organisation paragraph and the Table 4 proof roadmap give, for each result, the section that proves it and the ingredients it uses. Results are restated with their main-text numbers before their proofs, and long proofs are divided into headed steps (for example, Theorem 5.4 in Steps 1–10). A reviewer can find the proof of each headline result in under a minute.
**Evidence Anchor**: table: Table 4, p. 15 — proof roadmap mapping Thm. 5.3 to C.6, Thm. 5.4 to C.7, Prop. 5.5 to C.8, Thms. C.13–C.14 and Cor. C.15 to C.9

### S5: The reproducibility statement is specific and candid
Every figure and table is mapped to named scripts. Seeds are stored with the results, and the CPU environment is pinned by a lock file. GPU types and software versions are recorded. The statement also says which scripts were rebuilt and which trained weights were not kept, and labels the affected d = 8 and d = 32 grid as an anecdote.
**Evidence Anchor**: text: Reproducibility statement, p. 15, l. 801 "All numbers are produced by code in the supplementary material (anonymised for review)"

### S6: A conceptual takeaway for memorisation theory
The paper reframes the known symmetry breaking at a tie of the exact score. A signed combination of three fields can reverse that instability, and no fixed two-field combination with positive priors can. Theorists can build on this observation independently of the privacy framing.
**Evidence Anchor**: text: §5.3, p. 6, l. 280 "describe as symmetry breaking; new is that a signed combi-"

### W1: The significance case rests on only one of the two named audiences
**Problem**: The introduction addresses the results to "theorists of memorisation and to designers of guidance and composition rules". For designers, the paper's own qualifiers remove nearly every actionable consequence:
- **No deployed regime.** The blend threshold lives in the positive-prior regime. The authors know of no pipeline that averages, guides or composes such labels, and Appendix A.1 says that B, which sets the threshold, has no direct analogue for class or text conditioning and is not estimated.
- **Little in the CFG training regime.** In the regime where classifier-free guidance is trained (hard conditioning with shared labels) only local results hold (Theorem B.7). Under hard conditioning with identifying labels, a two-field average blends trivially (eq. (5)).
- **No transfer to trained networks.** Trained velocity networks miss the blend unless given an oracle input centred at a tie known in advance (Table 2), and Proposition D.1 removes endpoint atoms from every Lipschitz network.
- **A limit statement only.** The atom-versus-blend dichotomy is a statement about t → 1. At ε = 10⁻³, h = 0.05 and w = 0, with no composition at all, 0.32 of the sources already lie within 0.05 of the midpoint, and this mass is not bounded uniformly in h (Section 8).

What remains for designers is a cautionary point (copying reductions from these knobs do not come from the limiting target) and the remark that fixed-step samplers are not a reliable mitigation, which rests on one positive control. For memorisation theorists, by contrast, the results survive intact.
**Evidence Anchor**: text: §1, p. 1 right column beside l. 036 and p. 2 l. 078–079 "The results are addressed to theorists of" and "deployed pipeline that then averages, guides or composes"
**Why it matters**: A main-track reader who takes the introduction at its word will look for design guidance and not find it. The many qualifiers then read as undercutting the paper rather than delimiting it. This is the most likely reason for a low significance score from the venue's reviewers, even if the theory is correct and new.
**Suggestion**:
- Rebuild the audience sentence and the "What the answer changes" paragraph around memorisation and generalisation theory. Three points carry the case: an exact-limit characterisation of which target modifications can create off-support mass; signed composition as the minimal mechanism in the exact field; and the spectral criterion as a reusable tool.
- Present the designer-facing content as one explicitly conditional corollary. Alternatively, drop designers as a named audience, or add one consequence a designer could act on without the oracle input.
- Move the finite-cutoff caveat from Section 8 next to the "only reweight" statement in Section 1.
**Severity**: Major
**Confidence**: 4 — core expertise: diffusion and flow-matching theory; venue standards

### W2: The headline threshold is parameterised inconsistently, by a factor of two
**Problem**: The abstract and Section 5.5 state the conjunction threshold for conditions with log-odds ±2B. Contribution 2 states it for "log-odds B, 0, −B". Eq. (12) defines B(p) = ½ log(p(a)/p(b)) and calls it the "log-odds restricted to the tie", while Table 3 calls B "half the prior log-odds". A reader who takes Contribution 2 literally substitutes the log-odds for the half log-odds in w_c = 1/sinh²B and obtains a wrong threshold, off by a factor of about e² in w_c ≈ 4e^{-2B}.
**Evidence Anchor**: text: §1, Contributions item 2, p. 2, l. 105–106, versus §5.5, p. 6 right column beside l. 318–319, "with log-odds B, 0, −B, the conjunction" versus "±2B, the threshold (7) satisfies wc ≈ 4e−2B"
**Why it matters**: The headline formula is the part of the paper most likely to be quoted, so it must be unambiguous in the abstract and in the contributions.
**Suggestion**: Call B(p) the "half log-odds" everywhere, as Table 3 does, and state Contribution 2 with log-odds ±2B and 0.
**Severity**: Minor
**Confidence**: 5 — checked against eq. (12), Table 3, the abstract and Section 5.5

### W3: Some main-text claims rest on sketches, despite the statement that all results are proved in the appendices
**Problem**: The reproducibility statement says that all results are proved in the appendices. Two main-text claims are proved in the submitted appendix only as sketches ending "The supplementary material gives the full proof":
- **Theorem B.7.** Cited in main-text Table 1 and Section 5.5 for the shared-label regime, and behind the abstract's "only local results hold".
- **Example A.1.** Cited in the Table 1 caption and Section 5.1 for the hyperplane exceptional set.

Two results behind the numerical evidence are stated and proved only in the supplement: the per-source trapping test (F.2, p. 75) and the handoff envelope and retention rule behind the CIFAR-10 midpoint fractions (F.2, p. 78). Table 4 lists B.3 and C.4 as the proofs of Theorem B.7 and Example A.1 without saying that they are sketches. Every headline result (Theorems 5.3 and 5.4, Proposition 5.5, Theorem C.14 and Corollary C.15) is proved in full in the submission, so the core can be checked without the supplement. The claims listed above cannot.
**Evidence Anchor**: text: Reproducibility statement, p. 16, l. 844, versus proof sketch of Theorem B.7, p. 30, l. 1631, "Every assumption is stated where it is used, and all results are proved in the appendices." versus "The supplementary material gives the full proof."
**Why it matters**: Reviewers at this venue are not obliged to read supplementary material. A completeness statement that is false as written also costs credibility with exactly the reviewers who check.
**Suggestion**: Include the full proofs of Theorem B.7 and Example A.1 in the submitted appendix; both are short relative to the appendix. Otherwise, mark them as sketches in Table 4 and change the reproducibility sentence to say which statements are proved in full and which only in the supplement.
**Severity**: Minor
**Confidence**: 5 — verified in the submitted appendix and in Table 4

### W4: The supplement numbers the appendix differently from the submission
**Problem**: The supplement is the place the submission sends reviewers for complete arguments, but it numbers several appendix results differently (submission number first, supplement number second):
- Corollary C.15 is Corollary C.13.
- Theorem C.14 is Theorem C.12.
- Theorem C.13 is Theorem C.11.
- Proposition C.8 is Proposition F.1.
- Appendix Figure 5 is Figure 7.

The supplement's own copy of the main text cites the new numbers. A reviewer who follows the submission's citation of Corollary C.15 into the supplement finds no such corollary. Theorem B.7 and Example A.1 keep their numbers, so the practical impact is limited today, but the package invites cross-reference errors in reviews and rebuttals.
**Evidence Anchor**: text: §5.5, p. 7 right column beside l. 363 "exactly when w > wc (Corollary C.15)"
**Why it matters**: A reviewer who checks a claim against the supplement can easily end up at the wrong statement.
**Suggestion**: Build the supplement with the submission's labels for every shared result, or put a one-table concordance at its start.
**Severity**: Minor
**Confidence**: 5 — checked by comparing the two documents' main texts and appendix headers

### W5: The main text is very dense
**Problem**: The eight pages carry the claims, but at a high cost to the reader:
- **Abstract.** About 280 words, with nested regime conditions and the terms "nondegenerate profile" and "face condition".
- **Contributions.** Each item carries two or three qualifiers.
- **Section 3.** The proof template, the candidate sets and both time changes are compressed into a few lines.
- **Section 7, right column.** It reports CIFAR-10 copy shares at SSCD cosine thresholds and null quantiles whose meaning needs Appendix F.1.
- **Supporting statements.** Two results that support the contributions appear in the main text only as prose with appendix numbers: Corollary C.15 for "in every training set" in Contribution 2, and Proposition C.8 for negative prompts in Contribution 1.
**Evidence Anchor**: text: Abstract, p. 1, l. 038, and §7, p. 8 right column beside l. 400, "nondegenerate profile (a rescaled" and "pling with label noise and no composition, they leave 0.168"
**Why it matters**: The correct takeaway can be recovered, but only on a second reading. Main-track reviewers form their view of significance from the abstract and the first two pages.
**Suggestion**:
- Cut the abstract to the four claims, with one qualifier each.
- Open each contribution with a one-line plain takeaway, then give its qualifiers.
- Promote Corollary C.15 and Proposition C.8 to one- or two-line numbered main-text statements.
- Pay for the space by moving the CIFAR-10 trained-network paragraph of Section 7 to Appendix A.4.
**Severity**: Minor
**Confidence**: 4 — venue presentation standards

### W6: Half of the contributions list is context, not new results
**Problem**: Of the four listed contributions, item 3 concedes that its fixed-strength core follows from prior work. Item 4 rests on a standard property of Lipschitz flows plus d ≤ 2 experiments that show the results do not transfer. Listing them on a par with items 1 and 2 weakens the case for the genuinely new results. The spectral criterion (Theorem 5.4), arguably the most reusable tool, is folded into item 2 rather than named.
**Evidence Anchor**: text: §1, Contributions item 4, p. 2 right column beside l. 091 "has no endpoint atom, a standard property of Lipschitz"
**Why it matters**: Main-track reviewers judge originality from the contributions list, and two items that announce prior or standard results invite a "limited novelty" reading.
**Suggestion**: Lead with the sign rule, the exact threshold and the spectral criterion as the contributions. Present items 3 and 4 afterwards as scope ("by contrast") and non-transfer ("what does not transfer").
**Severity**: Minor
**Confidence**: 4 — venue originality standards; precedence taken from the manuscript pending Peer Reviewer 2

### W7: Avoidable double-blind signals in the appendix and the archive
**Problem**: The submitted appendix names 14 scripts and result folders with a "paperA_" prefix (19 in the supplement). The reproducibility statement mentions scripts "of earlier passes". Neither reveals identity, but both signal a companion paper and a revision history that a reviewer could use as search cues.
**Evidence Anchor**: text: Reproducibility statement, p. 15, l. 817 "Two analysis scripts of earlier passes were not kept and were rebuilt"
**Why it matters**: Double-blind hygiene covers the appendices and the supplementary archive as well as the title page.
**Suggestion**: Rename to neutral identifiers in the paper and in the anonymised archive, and drop "of earlier passes".
**Severity**: Minor
**Confidence**: 5 — counted in manuscript.txt and the supplement

### W8: Editorial slips in the appendix
**Problem**:
- A.4 opens with two consecutive sentences saying it is the full version of Section 7.
- A.1 points to a Section 1 paragraph called "What transfers to trained samplers", which does not exist; the item is "What transfers to a learned field".
- Table 4 places the row for Proposition F.2 between rows belonging to C.9.
- The organisation paragraph cites F.2 for two different items without telling them apart.
**Evidence Anchor**: text: Appendix A.4, p. 21, l. 1141 "This is the full version of Section 7. The learned runs ask what Proposition D.1 leaves open"
**Why it matters**: These are small, but they sit in the parts a time-limited reviewer reads first.
**Suggestion**: Fix in copy-editing.
**Severity**: Minor
**Confidence**: 5 — verified in the text

### Detailed comments

**Title and abstract.** The title is accurate. It names the object (the exact flow) and the question, and does not promise statements about trained samplers. The abstract sets correct expectations and ends with the trained-network caveat. Its weaknesses are density (W5) and the log-odds parameterisation (W2).

**Main text and page limit.** The body (Sections 1–9) ends on page 8. The AI Use Statement and the Impact Statement are on page 9, and the references run to page 13, so the main text is within the 8-page limit. The new results (Theorems 5.3 and 5.4, Proposition 5.5) are stated with full hypotheses in the main text. Theorems 5.1 and 5.2 are stated in compressed form, which is acceptable given that their core is conceded to prior work. Corollary C.15, Proposition C.8 and Proposition D.1 appear in precise prose; see W5 for the recommendation to number the first two.

**Appendix and package.** The appendix runs to 68 pages (pp. 14–81), with about 45 pages of proofs. The proofs of the new headline results occupy roughly pp. 46–65 (C.6–C.9). I do not count the length against the paper, because Table 4 makes every headline proof easy to find (S4). What does count is that a few main-text claims are sketch-only in the submission (W3), and that the supplement holding their full proofs is numbered differently (W4).

**Required statements and anonymity.** The Impact Statement and the AI Use Statement are present. The reproducibility statement and the artifact description are specific, apart from the completeness sentence corrected in W3. The title page and the archive description are anonymised, and the only hygiene issues are the naming cues in W7. I found no instruction-like or reviewer-directed text in the manuscript.

**Originality and precedence.** The manuscript locates its advance precisely: which equilibria are reached under signed combinations of three or more fields, a question it says Liu & Zuazua (2026, Section 7) leave open. Several precedence-critical works are 2026 preprints: Jiang & Ma (2026, v2), Liu & Zuazua (2026, v2), Cai et al. (2026) and Cao et al. (2026). My judgement that the advance is main-track sized assumes Peer Reviewer 2 finds none of them already characterising which ties attract positive mass. If one does, my D6 view would move towards block.

### Dimension rationale

**D5 (writing_and_structure), warn.**
- *Why not block:* the main text is within the 8-page limit, no identity is revealed, and every headline result has a full proof that can be located in the submitted appendix.
- *Why warn:*
  - Theorem B.7 and Example A.1, both cited in the main text, can only be fully checked with the supplementary extended version (W3).
  - The supplement uses a different numbering (W4).
  - The headline parameterisation is inconsistent (W2), and the main text is very dense (W5).
  - W7 and W8 are minor.

**D6 (venue_fit_and_contribution), warn.**
- *Why not block:* the topic is squarely in scope, and the advance over the closest prior work is specific and stated up front (S3). For memorisation theorists the significance case survives the paper's own qualifiers (S2, S6). The reproducibility statement and the required statements are adequate.
- *Why not fatal:* nothing in the manuscript suggests that the core contribution is already established.
- *Why warn:* one of the two named audiences, designers of guidance and composition rules, is not served once the stated scope limits are applied (W1), and the contributions list does not put the new results first (W6).
