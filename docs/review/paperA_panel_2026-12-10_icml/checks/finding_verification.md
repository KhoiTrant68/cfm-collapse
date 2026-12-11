# Dispatcher verification of seat findings (advisory, 2026-12-10)

This file is not part of the editorial decision. The synthesizer did not see it, and nothing in the letter or roadmap comes from it.
After each seat committed its report, one fresh subagent per finding tried to refute the finding against:
- manuscript.txt;
- the supplementary extended version;
- main_conf.tex and main.tex.
Every finding was checked, minor ones included. All verifiers are the same model family as the seats, so agreement here is not independent confirmation.

| Seat | ID | Severity | Verdict | Confidence | Supplement closes gap |
|---|---|---|---|---|---|
| eic | W1 | major | partly_confirmed | high | not_applicable |
| eic | W2 | minor | confirmed | high | not_applicable |
| eic | W3 | minor | confirmed | high | yes |
| eic | W4 | minor | confirmed | high | not_applicable |
| eic | W5 | minor | confirmed | high | not_applicable |
| eic | W6 | minor | partly_confirmed | high | not_applicable |
| eic | W7 | minor | partly_confirmed | high | not_applicable |
| eic | W8 | minor | confirmed | high | not_applicable |
| methodology | W1 | minor | confirmed | high | not_applicable |
| methodology | W2 | minor | partly_confirmed | high | partly |
| methodology | W3 | minor | confirmed | high | yes |
| methodology | W4 | minor | partly_confirmed | high | not_applicable |
| methodology | W5 | minor | partly_confirmed | high | not_applicable |
| methodology | W6 | minor | confirmed | high | no |
| methodology | W7 | minor | partly_confirmed | high | not_applicable |
| methodology | W8 | minor | confirmed | high | yes |
| methodology | W9 | minor | partly_confirmed | high | not_applicable |
| domain | W1 | minor | confirmed | high | not_applicable |
| domain | W2 | minor | partly_confirmed | high | not_applicable |
| domain | W3 | minor | partly_confirmed | high | not_applicable |
| domain | W4 | minor | partly_confirmed | high | not_applicable |
| domain | W5 | minor | confirmed | high | not_applicable |
| domain | W6 | minor | confirmed | high | not_applicable |
| perspective | W1 | major | confirmed | high | not_applicable |
| perspective | W2 | minor | partly_confirmed | high | not_applicable |
| perspective | W3 | minor | partly_confirmed | high | not_applicable |
| perspective | W4 | minor | partly_confirmed | high | partly |
| perspective | W5 | minor | confirmed | high | partly |
| perspective | W6 | minor | partly_confirmed | high | not_applicable |
| perspective | W7 | minor | partly_confirmed | high | not_applicable |
| da | M1 | major | confirmed | high | not_applicable |
| da | M2 | major | partly_confirmed | high | not_applicable |
| da | M3 | major | partly_confirmed | high | not_applicable |
| da | M4 | major | partly_confirmed | high | not_applicable |
| da | MN1 | minor | confirmed | high | not_applicable |
| da | MN2 | minor | confirmed | high | not_applicable |
| da | MN3 | minor | confirmed | high | not_applicable |
| da | MN4 | minor | partly_confirmed | high | not_applicable |
| da | MN5 | minor | partly_confirmed | high | not_applicable |
| da | MN6 | minor | confirmed | high | not_applicable |
| da | MN7 | minor | partly_confirmed | high | not_applicable |

## eic W1 (major)

**Finding.** The case for significance rests on only one of the two audiences the paper names. The introduction addresses 'theorists of memorisation' and 'designers of guidance and composition rules'. For designers, the paper's own qualifiers remove nearly every actionable consequence. (i) The blend threshold lives in the positive-prior regime: the authors know of no deployed pipeline that averages, guides or composes such labels, and B has no direct analogue for class or text conditioning (A.1). (ii) In the regime where classifier-free guidance is trained (hard conditioning, shared labels) only local results hold (Thm B.7), and under hard conditioning with identifying labels a two-field average blends trivially (eq. 5). (iii) Trained velocity networks miss the blend unless given an oracle input centred at the tie, and Prop D.1 rules out atoms for every Lipschitz network. (iv) The atom-versus-blend dichotomy is a t->1 statement: at eps=1e-3, h=0.05 and w=0, with no composition at all, 0.32 of the sources already lie within 0.05 of the midpoint, and this mass is not bounded uniformly in h (Sec. 8). For memorisation theorists the results do survive: an exact-limit characterisation, a sharp threshold, a spectral tool, and a reversal of symmetry breaking.

**Verdict:** partly_confirmed (high).

**Textual check.** All anchors exist as quoted. Sec. 1, l. 034-039: "it does not say what a trained sampler produces, and a network with integrable Lipschitz bounds has no endpoint atoms at all (Proposition D.1). The results are addressed to theorists of memorisation and to designers of guidance and composition rules." (The text is at l. 037-039, one line below the cited 036; main_conf.tex l. 281-282.) Sec. 1, l. 078-081: "we know of no deployed pipeline that then averages, guides or composes such labels across records, so the log-odds B that set our thresholds have no measured deployed value." App. A.1, l. 880-882: "whether the guidance strengths of a deployed sampler exceed it depends on its B, which we do not estimate, and which has no direct analogue for class or text conditioning."

Item (ii) is accurate: abstract l. 044-047 ("for labels shared by many examples only local results hold"), Table 1 ("no global result (Thm. B.7)"), Sec. 5.5 l. 312-317, eq. (5).

Item (iii) is accurate: Table 2, l. 385-394 (the velocity network scores 0.000 at every w; only the "oracle" columns track the exact field), and Contribution 4, l. 096-097.

Item (iv) is accurate: Sec. 8, l. 414-420 ("0.32 of the sources lie within 0.05 of the midpoint at eps = 10^-3 for h = 0.05 ... we bound it neither uniformly in h nor for learned fields").

The paper already handles part of this. Sec. 1 gives the non-transfer caveat right before the audience sentence (l. 034-037). The "What the answer changes" paragraph already opens with "For memorisation theory". Its designer half already concedes that "The atom-versus-blend dichotomy does not transfer" (l. 136-141). Sec. 1 also already says "as t -> 1" (Contribution 3, l. 082) and names "the finite cutoff" as a possible source of reduced copying (l. 104-106). What appears only in Sec. 8, App. F.2/Table 15 and the Impact Statement is the size of the finite-cutoff mass (0.32). The extended version has the same audience sentence (supplement l. 037-038).

**Substantive check.** The core claim survives. Once the paper's own qualifiers are applied, the headline content (the sign rule, w_c = 1/sinh^2 B and the matrix test) lives only in the positive-prior regime. The paper says no deployed pipeline uses that regime and that B has no analogue for class or text labels. It also says the dichotomy does not reach trained networks. What a designer can take away is mainly a negative point: knobs that only reweight do not change the limiting target.

I checked the cited numbers myself. Table 15 gives x* = 0.4172 at B = 1/h^2 = 400, and 2Phi(0.4172) - 1 = 0.3235. The heuristic x* ~ (B - log(1/eps) + 0.5 log B) eps/0.95 gives about 0.417, which grows with B. So this mass really is not uniform in h: it tends to the hard-conditioning behaviour of eq. (5), where averaging goes to the midpoint from every source.

Three parts of the finding are overstated or imprecise:
(a) Item (ii) treats Thm B.7 as one more qualifier. It is in fact the one positive designer-relevant result in the regime where CFG is trained. Under hard shared (class) labels, B.7(b),(c) give positive probability to virtual atoms and to cross-class ties for every w >= 0. I checked (c): near z = (a+b)/2 each class posterior mean is about its unique nearest atom, so the averaged class field is about z - x. The subtracted unconditional term pushes away from whichever of a, b the point leans towards, so the tie attracts an open set even at w = 0. "Local" means the endpoint law is not classified. It does not mean the result is empty.
(b) Item (iii): Prop D.1(a) (l. 3564-3568) excludes atoms only when the Lipschitz constant L(t) and |v(0,t)| are integrable on [0,1). It does not cover every Lipschitz network. A network with L ~ eps^-2, such as one with the oracle input asinh(tx/eps^2), is outside it, and that is exactly why the oracle networks can reach the blend.
(c) Item (iv): "with no composition at all" is loose. The w = 0 case is label averaging, a two-field positive mixture (Table 15 caption). "No guidance" would be accurate.

None of these changes the conclusion. Point (a) cuts both ways: it removes even the threshold from the CFG regime, which weakens the designer case for the headline, but it hands the author the conditional corollary the seat asks for.

On severity: the fix is editorial (the audience sentence, one paragraph and one clause), and the seat itself says no new result is needed. Whether that counts as "major" depends on the venue's significance scoring. It is not a correctness problem.

**Minimal fix.** 1) Sec. 1, l. 037-039: replace the audience sentence with: "The results are addressed to theorists of memorisation; for designers of guidance and composition rules they give conditional consequences for the exact target only." Then, in "What the answer changes", lead with the memorisation points: an exact-limit characterisation of which target modifications create off-support mass; signed composition as the minimal mechanism; the spectral criterion as a reusable tool; and the reversal of symmetry breaking. Move the clause "a reduction of copying they bring ... comes from the fit, the finite cutoff or the discretisation" from the memorisation half to the designer sentence, because it is the designer-facing point. Add Thm B.7(c) there as the one statement in the CFG-trained regime: "under hard class conditioning a two-class conjunction charges a cross-class tie at every w >= 0 (local)". 2) After "only reweight as t -> 1" (Contribution 3, l. 081-082), add one clause: "at a finite cutoff eps = 10^-3, label averaging at h = 0.05 still leaves 0.32 of the sources within 0.05 of the midpoint, a mass we do not bound uniformly in h (Sec. 8)." 3) In the response letter, do not concede item (ii) as phrased, and say that Prop D.1 requires integrable Lipschitz bounds, not just Lipschitz continuity.


## eic W2 (minor)

**Finding.** The headline threshold is parameterised inconsistently. The abstract and Section 5.5 state it for conditions with log-odds +/-2B. Contribution 2 states it for 'log-odds B, 0, -B'. Eq. (12) defines B(p) = 1/2 log(p(a)/p(b)) and calls it the 'log-odds restricted to the tie', while Table 3 calls it half the log-odds. A reader who takes Contribution 2 literally substitutes the log-odds for the half log-odds in w_c = 1/sinh^2 B and gets a threshold off by about a factor e^2 in w_c ~ 4e^{-2B}.

**Verdict:** confirmed (high).

**Textual check.** Confirmed in both manuscript.txt and main_conf.tex. The same symmetric configuration is described at two scales:
- Abstract, l.030-033 (tex l.185): "if its two conditions have log-odds ±2B, it sends positive probability to the midpoint ... exactly when the guidance weight exceeds wc = 1/sinh^2 B."
- Contribution 2, l.105-107 (tex l.314-315): "For two training examples nearest to their midpoint, with log-odds B, 0, −B, the conjunction gives the midpoint positive probability exactly above wc = 1/sinh^2 B". This bare "log-odds B" appears before Eq. (12) defines B(p), so the reader has only the abstract's "±2B" to go on.
- Section 5.5, l.318-319 (tex l.1492): "For the symmetric two-atom conjunction with log-odds ±2B, the threshold (7) satisfies wc ≈ 4e−2B".
- Eq. (12), l.357-360 (tex l.1547): "define its log-odds restricted to the tie, B(p) = 1/2 log p(a)/p(b)". Then l.361 (tex l.1588) says "restricted log-odds ±B, 0".
- Appendix Table 3, l.747: "B, B(p): half the prior log-odds of the two tied atoms".
- Theorem 5.3(c), l.248-251, says "log-odds 2B_k ... 2B_u", which matches the abstract.
The finding also misses one instance: Intro l.080 (tex l.295) says "the log-odds B that set our thresholds", which again calls B the log-odds. Nothing else in the submission fixes the convention before Contribution 2. The extended version (main.tex l.399-401) avoids the problem by giving no formula in Contribution 2 ("a threshold w_c set by the conditions' log-odds between them"). So the inconsistency was introduced in the conference build.

**Substantive check.** The criticism is correct on the merits. In the proof (Step 1 of Thm 5.3, supplement l.2532-2539), a prior with log-odds 2b has posterior mean tanh(ζ+b). So B(p) is half the log-odds of the restricted prior, and "log-odds restricted to the tie" is a misnomer: the log-odds of p restricted to {a,b} is log(p(a)/p(b)), not half of it. Contribution 2, read literally, claims that conditions with full log-odds ±B have threshold 1/sinh^2 B. The true threshold for those conditions is 1/sinh^2(B/2).

One detail of the finding is wrong. The size of the error is not "about a factor e^2". The two possible misreadings give exact ratios of 4cosh^2(B/2) ≈ e^B and 4cosh^2(B) ≈ e^{2B}:
- 1/sinh^2(B/2) vs 1/sinh^2 B: ratio 4cosh^2(B/2) ≈ e^B.
- Plugging the full log-odds 2B into sinh, 1/sinh^2(2B) vs 1/sinh^2 B: ratio 4cosh^2(B) ≈ e^{2B}.
Both ratios grow with B. At B=1 they are 5.09 and 9.52; at B=3 they are 22.1 and 405. The accurate description is that the argument of sinh is off by a factor of two, which puts a factor of 2 in the exponent of wc ≈ 4e^{-2B} (the report's own W2 heading says "by a factor of two"). The response letter should not repeat "e^2". This does not change the verdict or the fix. It is a presentation issue, not a mathematical error in the paper.

**Minimal fix.** In main_conf.tex:
1. Contribution 2, l.314-315: replace "with log-odds $B,0,-B$" by "whose two conditions have log-odds $\pm2B$ (the unconditional field $0$)". This matches the abstract and Sec. 5.5.
2. Intro, l.295: replace "the log-odds $B$ that set our thresholds" by "the log-odds $2B$ that set our thresholds", or drop the symbol as main.tex l.379 does.
3. Eq. (12) lead-in, l.1547: replace "its log-odds restricted to the tie" by "its half log-odds at the tie". In the other uses of "restricted log-odds" (l.1588, 1623, 1654, 1662, 5850), use "half log-odds" too, as Appendix Table 3 already does.
A lighter alternative for step 3: keep the term but add "(half the log-odds of p restricted to {a,b})" at Eq. (12). If the panel response mentions the size of the misreading, describe it as a factor 2 in the exponent (e^B or e^{2B}), not e^2.


## eic W3 (minor)

**Finding.** The reproducibility statement says all results are proved in the appendices, but two main-text claims have only proof sketches in the submitted appendix, each ending 'The supplementary material gives the full proof'. Theorem B.7 is cited in main-text Table 1 and Section 5.5 for the shared-label regime and underlies the abstract's 'only local results hold'. Example A.1 is cited in the Table 1 caption and Section 5.1. The per-source trapping test and the CIFAR-10 handoff envelope and retention rule are stated and proved only in the supplement. Table 4 does not flag these as sketches. All headline results (Thms 5.3 and 5.4, Prop 5.5, Thm C.14, Cor C.15) are proved in full in the submission, so the core can be checked without the supplement; these peripheral claims cannot.

**Verdict:** confirmed (high).

**Textual check.** I checked every cited location in manuscript.txt (review line numbers) and in main_conf.tex.
(1) The reproducibility statement, p. 16, l. 844, reads: "Every assumption is stated where it is used, and all results are proved in the appendices." (main_conf.tex l. 2152).
(2) Theorem B.7, p. 30, l. 1626-1631, has only a "Proof sketch", which ends: "The flow map up to t1 is a diffeomorphism, so the initial points form a nonempty open set. The supplementary material gives the full proof." (tex l. 2793).
(3) Example A.1, p. 40, l. 2194-2198, has only a "Proof sketch of Example A.1", which ends: "...it is a1. The supplementary material gives the full proof." (tex l. 3502).
(4) Appendix F.2: "A per-source trapping test on floating-point trajectories ... passes every source ...; the supplementary material states and proves the trapping test." (p. 75, l. 4097-4100). Also: "The supplementary material states and proves both results (the envelope and the retention rule)" (p. 78, l. 4286-4287).
(5) Table 4, p. 15, l. 775 lists "Thms. B.5, B.7 (hard conjunction) | B.3" and l. 780 lists "Thm. 5.1(d),(e); Ex. A.1 | C.4, Sec. 5.2". Neither row says it is a sketch.
(6) The main text depends on both results:
- Table 1, l. 125-128, shared-label column: "a two-class tie has positive probability for every w ≥ 0; no global result (Thm. B.7)".
- The Table 1 caption, l. 111: "an exceptional set that can be a hyperplane (Example A.1)".
- Section 5.1, l. 241-243: "for two atoms it is a hyperplane (Example A.1 in Appendix A.3)".
- Section 5.5, l. 313-317: "(Theorem B.7(c)), a local result".
- Abstract, l. 045-047: "for labels shared by many examples only local results hold".
(7) Nothing else in the submission corrects this. A search for "sketch" and "supplementary" finds two other proof sketches, for Thm 5.2 (l. 2416) and Thm 5.4 (l. 2835). Both are followed by full proofs in the submission (l. 2424 ff., l. 2846 ff.). So B.7 and A.1 are the only results with sketches alone, as the finding says. The organisation paragraph (l. 723-725) also says that Table 4 "shows where each result is proved", with no caveat.
One small imprecision in the finding: the retention condition itself is stated in the submission, "(Σ|c_k|) θ D⋆ < d⋆/2" at l. 4285-4286. Only its proof, and the formal statement of the envelope, are in the supplement alone. The trapping test is neither stated nor proved in the submission.
The page and line anchors are correct: footer "15" at txt line 1149 and "16" at 1227 bracket l. 844, Table 4 is on p. 15, the B.7 sketch is on p. 30 and the A.1 sketch on p. 40.

**Substantive check.** The criticism is right: by the authors' own labels, the completeness sentence overclaims. They call B.7 and A.1 sketches and send the reader elsewhere for the full proof. They also call the envelope and retention rule "both results" proved only in the supplement. Read in context, "the appendices" means the appendices of this PDF, because Table 4 maps every result to a section of that appendix. The idea that "appendices" could include the separate extended version barely softens the point.
I worked through both sketches to see whether the gap is a correctness problem. It is not.
Example A.1: with A0 = |ν|^2, ζ' = A0 tanh(βζ) − ζ. If ν·x0 = 0, then ζ ≡ 0, and x = εx0 + tc solves dx/dτ = c − x, so x → c.
For 0 < ζ ≤ A0/4 and A0 β > 2:
- if βζ ≤ 1, tanh(βζ) ≥ βζ tanh 1 ≥ βζ/2, so ζ' ≥ ζ(A0 β/2 − 1) > 0;
- if βζ > 1, ζ' ≥ 0.76 A0 − A0/4 > 0.
So ζ ≥ min{ζ(τ1), A0/4}, and with C = {c−ν, c, c+ν} the limit is a1. The sketch is correct and almost complete.
Theorem B.7: away from Voronoi boundaries the class posteriors concentrate at rate e^{−t^2 γ/2ε^2}. (b) is a contraction toward vJ. (c) needs ⟨x−z, m_u − z⟩ ≥ −η(t). That bound comes from the log-sum-exp bound and monotonicity in Steps 2-3 of Theorem B.5, and B.5 is proved in full in the submission. The flow-map diffeomorphism then gives an open set of initial points. The structure is sound, but the error bookkeeping (choice of ρ, ∆S, t1) is left out.
So this is a minor completeness and accuracy issue, not an error. The headline results (Thms 5.3, 5.4, Prop 5.5, Thm C.14, Cor C.15) do have full proofs in the submission.
Venue norm: ICML reviewers are not required to read supplementary material, so a sentence claiming self-contained proofs should be literally true. The trapping test and the handoff envelope back only floating-point checks. The main text already calls the CIFAR fractions "uncertified magnitudes" (l. 430-432), and F.2 says "This is a floating-point evaluation on stored trajectories, not a certification" (l. 4292). They are therefore peripheral, but they still make the sentence at l. 844 false as written. Severity "minor" is right.

**Minimal fix.** 1. Replace the two sketches in main_conf.tex with the full proofs from main.tex. In the supplement text these are: Theorem B.7 at supp. l. 1722-1751 (about 30 lines, Setup, Steps 1-3, Conclusion) and Example A.1 at supp. l. 2314-2357 (about 45 lines). Together that is about one page, and ICML does not limit appendix length. Delete the two sentences "The supplementary material gives the full proof." (main_conf.tex l. 2793 and l. 3502).
2. Rescope the sentence at l. 844 (tex l. 2152) to the material that stays supplement-only, for example: "Every theorem, proposition, lemma and example is proved in full in the appendices; the per-source trapping test and the post-handoff envelope and retention rule used for the floating-point checks of Appendix F.2 are stated and proved in the supplementary material."
3. Optionally, add a Table 4 row for those two numerical tools pointing to the supplement. They are Props. F.4 and F.10-F.12 there; note that the supplement numbers differ from the submission's (W4).
4. Fallback if the proofs are not moved: add "(sketch; full proof in the supplement)" to the B.7 and Ex. A.1 rows of Table 4, and name B.7 and A.1 in the rescoped sentence.


## eic W4 (minor)

**Finding.** The supplement is where the submission sends reviewers for complete arguments, but it numbers several appendix results differently: the submission's Cor C.15, Thm C.14, Thm C.13, Prop C.8 and appendix Figure 5 are Cor C.13, Thm C.12, Thm C.11, Prop F.1 and Figure 7 in the supplement, whose own copy of the main text cites the new numbers. A reviewer following the submission's 'Corollary C.15' into the supplement finds no such corollary. Thm B.7 and Example A.1 keep their numbers, so the practical impact is limited, but the package invites cross-reference errors.

**Verdict:** confirmed (high).

**Textual check.** Every factual claim in the finding holds, and the finding understates how far the mismatch goes.

(1) Submission §5.5, l. 363–365 (manuscript.txt 552–554): "exactly when w > wc (Corollary C.15): below ... and at wc Theorem C.14 applies". In the same place, l. 359 (manuscript 548) cites "appendix Figure 5". The supplement's copy of this passage (supplementary 548–554) reads "appendix Figure 7", "(Corollary C.13)" and "Theorem C.12 applies". The supplement's l. 076, l. 127 and its Table 4 (l. 789–793) also use the new numbers ("Prop. F.1 (negative prompts) F.2", "Thms. C.11, C.12, Cor. C.13"). The submission's Table 4 (l. 789–793) has "Prop. C.8", "Thms. C.13, C.14, Cor. C.15" and "Prop. F.2 ... Lemma F.1".

(2) Statement headers confirm each mapping:
- Submission Prop C.8 (l. 3324) = supplement Prop F.1 (l. 4168).
- Thm C.13 (l. 3477) = Thm C.11 (l. 3593).
- Thm C.14 (l. 3525) = Thm C.12 (l. 3641).
- Cor C.15 (l. 3536) = Cor C.13 (l. 3652).
- Fig 5 (l. 1231) = Fig 7 (l. 1341).
- No "C.15" or "C.14" string occurs anywhere in the supplement.

(3) Thm B.7 (submission l. 1611, supplement l. 1706) and Example A.1 (submission l. 1087/2190, supplement l. 1127/2310) do keep their numbers.

(4) Mismatches the finding does not list:
- Lemma C.9 (exact profile equation, l. 3391) = supplement Lemma F.7 (l. 4623).
- Lemma C.10 = Lemma C.8.
- Lemma C.11 (l. 3433) = Lemma C.9 (l. 3549).
- Lemma C.12 (submission l. 3531, "By Lemma C.12") = Lemma C.10 (supplement l. 3647).
- Lemma F.1 = Lemma F.3.
- Prop F.2 (certified lower bound, l. 4077) = Prop F.5.
- Figures 4, 6, 7, 8, 9 = Figures 6, 8, 9, 10, 11. The supplement adds new Figures 4–5 and Table 20.

Several of these are collisions: the same label names a different result in the other document. Examples: "Lemma C.9", "Theorem C.13" vs the supplement's "Corollary C.13", "Figure 7", and "F.1/F.2". A reader who follows such a reference lands on the wrong statement, which is worse than finding nothing.

(5) Nothing in the package handles this. Neither document has a concordance. The supplement's appendix intro (l. 717–724) promises only that "Each main-text result is restated, with its original number". That covers the shared §4–5 numbers, not the appendix numbers. Its l. 764 even mentions "the conference version" without mapping labels.

One overstatement: the submission sends readers to the supplement for full proofs only for Thm B.7 (l. 1631), Example A.1 (l. 2197–2198) and unnumbered supplement-only results (trapping test l. 4100, handoff envelope and retention rule l. 4286–4287). Prop C.8 and Thm C.13–Cor C.15 have full proofs in the submitted appendix (manuscript 4591, 4785, 4843, 4855). So no submission pointer actually takes a reader to the supplement looking for "Corollary C.15". The finding already concedes the practical impact is limited.

**Substantive check.** This is a presentation and consistency point, not a mathematical one, and it is correct.

The supplement is offered as the extended version holding full proofs, and the submission cites it for several arguments. A reviewer who checks the submission's appendix results against it, or who writes a review or rebuttal quoting appendix labels, will hit labels that are missing or that point to different statements. Two examples:
- Supplement "Corollary C.13" is the threshold result, while submission "Theorem C.13" is the null-basin theorem.
- Supplement "Lemma C.9" is the w = wc monotonicity lemma, while submission "Lemma C.9" is the exact profile equation.

ICML reviewers need not read supplementary material, which keeps this at minor severity. Still, a package whose two documents disagree on appendix labels invites cross-reference errors in reviews and in the author response, as the finding says. The submitted appendix contains full proofs of every result whose label shifted, so no correctness gap follows. The impact is navigational only, so the severity is right.

**Minimal fix.** Put a one-table concordance (submission number → supplement number) at the start of the supplement's appendix, next to "Organization of the appendix" (l. 715–724). Alternatively, add a "Supplement no." column to the submission's Table 4. The table should cover every shifted label, not just the five the finding lists:
- Prop C.8 → F.1
- Lemma C.9 → F.7
- Lemma C.10 → C.8
- Lemma C.11 → C.9
- Lemma C.12 → C.10
- Thm C.13 → C.11
- Thm C.14 → C.12
- Cor C.15 → C.13
- Lemma F.1 → F.3
- Prop F.2 → F.5
- Figures 4–9 → 6–11
Add a note that labels such as Lemma C.9, C.13, Figure 7 and F.1/F.2 name different results in the two documents.

Also name the supplement numbers in the submission's pointers to supplement-only results: the trapping test (Prop F.4) at l. 4100, and the envelope and retention rule (Prop F.10, Prop F.12) at l. 4286–4287.

A cleaner but costlier alternative is to build the supplement with the conference labels for every shared result, for example by fixing the counters or using xr/\externaldocument.


## eic W5 (minor)

**Finding.** The main text carries the claims but is very dense. The abstract runs to about 280 words, with nested regime conditions and the terms 'nondegenerate profile' and 'face condition'. Each contribution carries two or three qualifiers. Section 3 compresses the proof template, candidate sets and time changes into a few lines. The CIFAR-10 copy-share paragraph in Section 7 needs Appendix F.1 to interpret. Corollary C.15 (behind Contribution 2's 'in every training set') and Proposition C.8 (negative prompts, Contribution 1) appear in the main text only as prose with appendix numbers. The correct takeaway can be recovered, but only on a second reading.

**Verdict:** confirmed (high).

**Textual check.** Almost every textual claim holds. One location is wrong.

(1) ABSTRACT, l.012-048: 269 words if each math expression counts as one word ("about 280" is fair). It has 8 sentences: 29/52/45/29/26/48/25/15 words. Sentence 2 (l.016-023, "For combinations of exact fields ... whose priors are strictly positive on a common finite support, as under Gaussian label noise on labels that identify each example, positive mixtures, bounded nonnegative guidance schedules ...") reads as a garden path, because the list of interventions seems to continue the "as under" clause. Two terms are undefined, quoted at l.038/041: "at each nondegenerate profile (a rescaled limit of the approach to a blend)" and "if every profile is nondegenerate and a face condition holds". The finding understates one point: the main text never says "nondegenerate". It says "hyperbolic if Γ is invertible" (l.303) and "at a hyperbolic profile" (Contribution 2, l.076). So the abstract's term is also out of step with the main text.

(2) CONTRIBUTIONS, l.094-108 and right column l.076-097: each item stacks qualifiers. Examples: item 1 has "With positive priors, among combinations ... with constant coefficients ... at a two-atom tie ... only for a bounded interval of negative scales". Item 2 has "In symmetric configurations its matrix threshold is exact for the central profile ξ = 0, which need not be the only one; elsewhere it is sufficient." Partial mitigation: every item already opens with a bold heading. Items 3 ("By contrast, mixtures and two-field combinations only reweight as t → 1") and 4 already work as plain takeaways. Items 1 ("A sign rule ...") and 2 ("Thresholds.") are labels, not takeaways.

(3) "SECTION 3" IS THE WRONG LOCATION. Section 3 (Setup and notation, l.153-202) has no template. The candidate sets C ⊆ C′ (eq. 4, l.181-188) and the box "Notation and template. Time τ = −log ε; scale β = t/ε² ... (S1) ... (S2)" (l.190-209) sit at the start of Section 5 on p.4. That box defers its hypotheses ("the continuity and limit-point conditions on m̄ of Lemma C.2"). The second time change, dτ̃ = β dτ, appears only in the proof idea of Thm 5.4 (l.280). The content is as dense as claimed; only the section number is wrong.

(4) CIFAR PARAGRAPH, Sec.7 right column, l.398-406: "they leave 0.168 (h = 4) and 0.276 (h = 6) of the samples off the training images ... SSCD copies of one image (0.715 and 0.752 at cosine 0.5), and 0.170 are nearer in feature space to a pair average than to either image, falling to 0.082 and 0.077 at the 99% quantile of a held-out null (Appendix F.1)." Several meanings are given only in the appendix:
- what "off the training images" means (the 1/3 nearest/second-nearest ratio of Yoon et al. 2023, F.1 l.3779);
- that 0.170 is pooled over both bandwidths;
- that the 0.170 share also requires the cosine to exceed the threshold.

The problem is worse than the finding says. The numbers 0.082 and 0.077 appear nowhere in the submitted appendix: F.1 (l.3795-3801) gives only the 99% copy shares 0.560/0.571 and defers "the intervals and the threshold sweep" to the supplement, which has them at its l.3936. So even F.1 cannot fully decode the paragraph.

(5) Cor. C.15 is in the main text only as prose at l.360-365: "in any training set and dimension, the midpoint has positive probability under N(0, Id) exactly when w > wc (Corollary C.15) ...". Contribution 2 (l.077) and Table 1 (l.127) cite it. Prop. C.8 is likewise prose at l.367-375 ("Negative prompts. ... only for one bounded interval of negative scales at each s (Proposition C.8): at B(ppos) = 2, B(pneg) = 14 it is (3.41, 6.06) ..."). Both statements are confirmed. Appendix A.4 exists ("Numerical evidence"), so the proposed destination is valid.

**Substantive check.** The finding is about presentation, not mathematics, and it holds on the merits.

Venue norm: as I recall the ICML template (it is not among the local files), it asks for a single-paragraph abstract of "ideally 4–6 sentences". This abstract has 8, two of them about 50 words long. That is not a gross violation, but it is above the norm. It also brings in two technical terms ("nondegenerate profile", "face condition") that a reader cannot parse from the abstract, and one of them differs from the main text's term.

The contributions carry hypotheses and side remarks better placed in Section 5, such as the exactness of the symmetric-configuration ξ = 0 threshold.

Contribution 2's headline, "exactly above wc ... in every training set", rests on Cor. C.15. In the main text C.15 is only prose, and the numbered results there (Thm 5.3: d = 1, two atoms; Prop 5.5(c) together with Thm 5.4(c)) do not cover w = wc, which needs Thm C.14. So promoting C.15 to a numbered statement has real value, beyond taste. Promoting C.8 is less necessary: the prose is precise and Prop 5.5(b) already gives the necessary condition. It is still reasonable.

The space trade is sound. Page 8 is full (Conclusion ends l.437, with the statements on p.9). The CIFAR paragraph takes about 9 column lines and is the least self-contained text in Section 7. Two catches if it moves:
- the intro sentence at l.138-141 ("trained label-noise networks leave the CIFAR-10 training images ... (Section 7)") must be pointed to the appendix;
- A.4/F.1 must then define the metrics and actually contain 0.082/0.077.

Overstatements in the finding: "Section 3" should be "start of Section 5". "Open each contribution with a plain takeaway" is already half done, since items 3 and 4 have takeaway headings. Neither changes the conclusion.

**Minimal fix.** (a) Abstract: cut it to at most 6 sentences and roughly 180-200 words. Give the regime its own short clause, e.g. "When the combined fields' priors are strictly positive on a common finite support (e.g. Gaussian label noise on identifying labels), ...". Replace "nondegenerate profile ... face condition" with the main-text term, or simply say "in any dimension, a spectral test decides whether a blend attracts an open set of initial points". Keep only the load-bearing qualifiers: positive priors, exact field rather than a trained network, and the hard-conditioning contrast.

(b) Contributions: turn the headings of items 1 and 2 into takeaways, e.g. "Leaving the training set needs a subtracted intermediate field" and "The conjunction blends exactly above wc = 1/sinh²B". Move the symmetric-configuration/ξ = 0 remark and the negative-prompt interval detail into Section 5.

(c) Replace the prose at l.360-365 with a numbered Corollary 5.6 (= C.15), one to two lines. Optionally add the C.8 negative-prompt statement as Prop 5.5(d) in place of the prose at l.367-375.

(d) Pay for (c) by moving the CIFAR-10 trained-network sentences (l.398-406) to Appendix A.4, leaving at most one sentence plus a pointer in Section 7. Point the intro sentence at l.138-141 to A.4. In A.4/F.1, define "off the training images" (the 1/3 ratio criterion). Say that 0.170 is pooled over h and counts samples that are nearer the pair average and above the cosine threshold. Add 0.082/0.077 to the submitted F.1: they are currently only in the supplement.

(e) No change to Section 3 is needed. The template/candidate-set box is at the start of Section 5, and any loosening of it belongs there.


## eic W6 (minor)

**Finding.** Half of the contributions list is context rather than new results. Item 3 concedes that its fixed-strength core follows from Jiang & Ma (2026) with Liu & Zuazua (2026). Item 4 rests on 'a standard property of Lipschitz' flows plus d<=2 experiments that show the results do not transfer. Listing these on a par with items 1 and 2 weakens the case for the genuinely new results, and the spectral criterion (Thm 5.4), arguably the most reusable tool, is folded into item 2 rather than named.

**Verdict:** partly_confirmed (high).

**Textual check.** The quote is accurate. Contributions item 4 (manuscript.txt, right column, review lines 090-097) reads: "4. What transfers to a learned field. A regular network has no endpoint atom, a standard property of Lipschitz flows; in one dimension a data predictor ends at the fixed points of its prediction, and the attracting ones carry mass (Prop. D.1) ... Standard velocity MLPs in d <= 2 miss the blend; networks find its basin reliably only with an oracle input centred at a known tie (Sec. 7)." Item 3 (lines 081-089) says: "By contrast, mixtures and two-field combinations only reweight as t -> 1 (Thms. 5.1, 5.2). At fixed strength this follows from Jiang & Ma (2026) with Liu & Zuazua (2026, version 2) ... new are arbitrary mixing measures, which are not fields of a mixed prior, and schedules of bounded variation with jumps or slow approach (Lemma C.4)." The spectral criterion appears only as the second sentence of item 2, whose bold heading is just "Thresholds." (left col. 105-108, then right col. 076-080): "at a hyperbolic profile a spectral test decides whether a blend attracts an open set in any dimension (Thm. 5.4)". All four items sit in one numbered list (main_conf.tex 305-332). The finding overstates or misses three things. (i) The proposed reordering is already in place: items 1-2 (sign rule, threshold plus spectral test) come first, item 3's heading already opens with "By contrast", and item 4 is already framed as "What transfers to a learned field". (ii) Item 3 is not only context. It explicitly claims new parts: arbitrary mixing measures, and BV schedules with jumps or slow approach (Lemma C.4). (iii) Item 4 does not rest only on a standard fact plus experiments. It also cites Prop. D.1(b), the 1-D fixed-point and basin result, which the appendix calls new (line 3575-3576: "Part (a) is a standard property ... recorded for completeness; the new part is (b)"). The spectral criterion is also in the abstract (lines 037-043), so it is not hidden in the paper as a whole.

**Substantive check.** This is a presentation judgement, not a mathematical or precedence error. The finding attributes nothing incorrectly. Two parts hold up. (a) Item 4 leads with the standard Lipschitz-flow fact (Hartman Ch. V) and never says in the list that the 1-D part (b) is the new piece, so a novelty-minded reader sees "standard property" first. (b) The bold heading "Thresholds" undersells Thm. 5.4, the dimension-free spectral criterion, which is a separate tool from the 1/sinh^2 B threshold. Other parts are weaker or wrong. Item 3 does contain stated new generalisations, and attributing the fixed-strength core to prior work is the honest practice that ICML reviewers expect; removing it from the list would not raise originality and could invite precedence complaints. "Half of the contributions list is context" is too strong, since items 3 and 4 each carry a claimed new result. Including a non-transfer finding is common at ML venues and is not a defect. The eic seat's confidence note concedes the precedence is "taken from the manuscript". The real gap is narrow: the bold labels and the first clause of item 4 put the standard or prior material ahead of the new results. Severity is minor at most, closer to a nit.

**Minimal fix.** Keep the current order, which already leads with the new results and opens item 3 with "By contrast". Make two word-neutral edits in main_conf.tex lines 314-331. (1) Rename item 2's bold heading from "Thresholds." to "An exact threshold and a spectral criterion." (or move the Thm. 5.4 sentence into its own short item, "A spectral criterion in any dimension."). (2) Reorder item 4 so the new result comes first, e.g. "In one dimension a data predictor ends at the fixed points of its prediction, and the attracting ones carry mass (Prop. D.1(b)); a network with integrable Lipschitz bounds has no endpoint atom (Prop. D.1(a), standard) ...". Optionally, in item 3 put "new:" before the arbitrary-mixing-measure and jump/slow-approach generalisations so the novelty is not buried after the attribution. Do not drop items 3 or 4, and do not merge them into a scope sentence: each carries a claimed new result, and the attribution in item 3 should stay.


## eic W7 (minor)

**Finding.** The appendix and archive contain avoidable double-blind signals. Scripts and result folders carry a 'paperA_' prefix, and the reproducibility statement mentions scripts 'of earlier passes'. Neither reveals identity, but both signal a companion paper and a revision history that a reviewer could use as search cues.

**Verdict:** partly_confirmed (high).

**Textual check.** The textual claims are accurate. The counts are slightly off because the reviewer counted lines, not occurrences.
(a) The reproducibility statement, manuscript.txt l. 817-819, reads: "Two analysis scripts of earlier passes were not kept and were rebuilt: paperA_table9_offsupport_targets.py for the CIFAR-10 off-support targets of Table 9, and paperA_e7_learned_composition_nd.py with paperA_e7_summarize_nd.py for the d = 8 and d = 32 grid". This is main_conf.tex l. 2138-2141.
(b) The 'paperA_' prefix appears 15 times on 14 lines of the submission: l. 817, 818, 819, 1638 (paperA_hard_conjunction_check.py), 3559 (results/paperA_proofs_20261203/...), 3788, 3796 (paperA_e7_offsupport_sscd.py), 3797 (paperA_sscd_threshold.py), 4089, 4098, 4100 (certified_sink / certified_sink_cert / simplex_sampling), 4288 (twice: handoff_bound_check, handoff_bound), and 4418-4419 (results/paperA_table9_20261206/, results/paperA_sscd_threshold_20261206/). The supplement has 20 occurrences on 19 lines, including paperA_e7_simplex8_rotations.py and paperA_e7_spectral_angle_scan.py.
(c) Revision-history wording beyond l. 817: Appendix l. 3784-3792 says "A second pass integrates ...", "The analysis script of the original pass was not kept, so paperA_table9_offsupport_targets.py recomputes every quantity ... It reproduces all 30 fractions of the original pass exactly", and "The original hull solver had stopped early...". The finding does not mention these lines. Its fix ("drop 'of earlier passes'") would leave them in place.
(d) Nothing elsewhere in the submission handles the point. The title page (l. 10, 54-55) and the archive description (l. 801, 'anonymised for review'; l. 4412 onward) are otherwise anonymised.
(e) Not visible in the PDF: main_conf.tex has LaTeX comments that would leak if the source were shipped. Line 7 reads '% TMLR submission ...' and line 1324 cites 'results/paperA_figs_20261203/'.

**Substantive check.** The core point holds as a hygiene item. Part of the rationale is overstated.
(1) No rule is broken, and the finding says so ("Neither reveals identity"). ICML-style double-blind rules forbid identifying the authors, including in supplementary material and code, and forbid links to non-anonymous repositories. Internal file names like 'paperA_' are not prohibited. Calling it minor is right.
(2) The 'companion paper' signal is real. 'paperA' implies a 'paper B'. Under a dual-submission policy, that is an unforced prompt for a reviewer to ask about an overlapping concurrent submission. Renaming costs nothing, so this part survives.
(3) The 'search cue' claim is overstated. 'paperA_' is not a distinctive search string. It only becomes a cue if the code or a companion preprint with the same file names is public. The same goes for the 'e7_' experiment-number prefix.
(4) The 'revision history' reading is weak. Throughout the paper, 'pass' means a computational analysis run, not a manuscript version. Appendix l. 3784-3790 defines 'a second pass' and 'the original pass' as two runs of the Table 9 analysis, so 'earlier passes' at l. 817 means earlier runs of those scripts. Only out of context does it read as 'earlier versions of the paper'. Hints of a resubmission are not an anonymity breach at ICML anyway. The date-stamped folder names (results/*_20261016 to *_20261206) already expose a timeline and are harmless. Dropping 'of earlier passes' is still fine because it removes an ambiguity at no cost. The disclosure that two scripts were rebuilt must stay: it is honest provenance reporting, and the appendix shows the rebuilt script reproduces all 30 fractions exactly.
(5) The fix is more work than the finding suggests. The paper promises "Every results/ path in this paper is the same relative path in the supplementary archive" (l. 4412). The scripts also hard-code 'results/paperA_*' paths. A read-only grep finds them both in prefixed scripts and in unprefixed ones (table2_per_seed.py, finite_cutoff_midpoint.py, negative_prompt_region.py, spectral_criterion_check.py, critical_tie_embedded_check.py and others), including a 'results/paperA_rev_20261209' folder whose 'rev' is itself a revision cue. Renaming only in the paper would break that promise. Paper and archive must be renamed together.
(6) There are no name collisions. None of the stripped names (table9_offsupport_targets.py, learned_composition_nd.py, summarize_nd.py, offsupport_sscd.py, sscd_threshold.py, certified_sink(_cert).py, simplex_sampling.py, handoff_bound(_check).py, hard_conjunction_check.py) exists in scripts/ today.
Net: the renaming recommendation should be done. The 'revision history' and 'search cue' parts of the rationale are weaker than stated.

**Minimal fix.** 1. Strip the 'paperA_' and 'e7_' prefixes from every script and results folder named in main_conf.tex and main.tex. In main_conf.tex these are l. 2139-2141, 2803, 5259, 5553, 5563-5564, 5981, 5994, 5996, 6278 and 6422-6423, plus the extra paperA_e7_simplex8_rotations.py and paperA_e7_spectral_angle_scan.py in the extended version. For example, use table9_offsupport_targets.py, learned_composition_nd.py, summarize_nd.py, offsupport_sscd.py and results/table9_20261206/; none of these names collides with an existing script.
2. Make the identical renames in the anonymised archive: file names, folder names, the README, and the hard-coded 'results/paperA_*' paths inside the scripts, including unprefixed scripts such as table2_per_seed.py, finite_cutoff_midpoint.py and negative_prompt_region.py, and the paperA_rev_* folder. This keeps the l. 4412 promise that paper paths match archive paths, and avoids leaving the cue in the code.
3. At l. 817 (main_conf.tex l. 2138), change the wording to "Two analysis scripts were not kept and were rebuilt: ..." and keep the rebuild disclosure.
4. Optional: in Appendix l. 3788-3790, say "the first computation" instead of "the original pass". Keep the provenance content.
5. If LaTeX source goes into the supplement, strip comments first. main_conf.tex l. 7 ('TMLR submission') and l. 1324 ('paperA_figs') would otherwise leak.


## eic W8 (minor)

**Finding.** Editorial slips in the appendix. A.4 opens with two consecutive sentences saying it is the full version of Section 7. A.1 points to a Section 1 paragraph 'What transfers to trained samplers', which does not exist (the item is 'What transfers to a learned field'). Table 4 places the Prop F.2 row between rows belonging to C.9. The organisation paragraph cites F.2 for two different items without telling them apart.

**Verdict:** confirmed (high).

**Textual check.** I found all four slips in the submission (manuscript.txt).
(a) A.4 says the same thing twice. Line 1140 reads "This subsection is the full version of Section 7; Table 2 stays in the main text." Line 1141 follows with "This is the full version of Section 7. The learned runs ask what Proposition D.1 leaves open..." The cause is in main_conf.tex. The A.4 header text at l.2357 has the sentence, and the moved block numA at l.1784 starts with it again, so the build prints it twice. The extended supplement (l.1188) prints it once.
(b) A.1, lines 847-848, reads "the list below expands the paragraph 'What transfers to trained samplers' of Section 1." Section 1 has no paragraph with that name. It has contribution item 4, "What transfers to a learned field" (l.090), and the run-in paragraph "What the answer changes" (l.099-108). A heading "What transfers to trained samplers, and what does not" does exist in main_conf.tex l.475, but it is an item inside the A.1 list itself, and \ificlr\else removes it from this build. The pointer is therefore dangling. The supplement repeats it at l.849.
(c) Table 4, lines 791-794, runs "Thms. C.13, C.14, Cor. C.15 (w = wc) | C.9", then "Prop. F.2 (certified sinks) | F.2", then "Lemma C.9 (profile at a two-atom tie) | C.9". The LaTeX at main_conf.tex l.2252-2254 has the same order, so this is not a pdftotext interleaving artifact.
(d) The organisation paragraph, lines 722-723, reads "a certified sink test for the spectral configurations (Appendix F.2) and a bound after the two-atom handoff on CIFAR-10 (Appendix F.2)." Both labels (apx:certsink, apx:pf-handoff) belong to \paragraphs inside F.2 "Interventions" (manuscript l.4067 and l.4280), so both print as "F.2".
Nothing elsewhere in the submission corrects any of these.

**Substantive check.** This is an editorial finding with no mathematics to check. On the merits:
- (a) and (b) are real errors. (a) is a verbatim duplicated sentence. (b) is a cross-reference to a heading that does not exist in this build.
- One correction to the reviewer's implied repair for (b). The reviewer says "the item is 'What transfers to a learned field'". But in the ICML build the A.1 list covers the knobs giving no guarantee against replication, record identifiability, the sign rule, and fixed-step samplers. That is the content of the Section 1 paragraph "What the answer changes" (memorisation theory; guidance and composition; samplers), not item 4. The correct target is "What the answer changes".
- (c) is a valid but weak nit. The table is not strictly ordered by proof location anyway: B.4 comes before B.3 in rows 774-775, and Lemma C.9 follows Thms. C.13-C.15. Still, putting an Appendix F row between two C.9 rows inside the C group looks like a slip.
- (d) is not wrong, since both items really are in F.2. But the identical parenthetical repeated within one sentence reads like a broken reference. Calling it a minor clarity nit is fair.
All four are cosmetic and affect no result. The finding is correct, and "minor" is the right severity.

**Minimal fix.** (a) Delete the opening sentence of the numA block, main_conf.tex l.1784, "This is the full version of Section~\ref{sec:intervention-tests}." The A.4 header at l.2357 already says it. Alternatively, guard that sentence with \ificlr\else...\fi.
(b) At main_conf.tex l.2277-2278, change "expands the paragraph ``What transfers to trained samplers''" to "expands the paragraph ``What the answer changes''". In the ICML build that paragraph is the one the A.1 list actually expands. Do not point it at item 4, "What transfers to a learned field". The same fix applies to main.tex l.2322.
(c) In tab:roadmap, move the "Prop. F.2 (certified sinks) | F.2" row below the "Lemma C.9 ... | C.9" row, so both C.9 rows are adjacent. It could also go after the Prop. E.1 row in its own \addlinespace group.
(d) In the organisation paragraph, l.2182-2184, write "...a certified sink test for the spectral configurations and a bound after the two-atom handoff on CIFAR-10 (both in Appendix F.2)". Alternatively, name the paragraphs: "(Appendix F.2, 'A certified sink test')" and "(Appendix F.2, 'A bound after the two-atom handoff')".


## methodology W1 (minor)

**Finding.** B and the word 'log-odds' each carry two normalisations, including in the headline threshold wc = 1/sinh^2 B. Eq. (12) defines B as half the log-odds but calls it the 'log-odds restricted to the tie'. The abstract and Theorem 5.3(c) use log-odds ±2B, while Contribution 2 says 'log-odds B, 0, −B'. The triangle and simplex configurations use B as the full log-odds, so Table 6 has to substitute B/2 for B. Table 2 mixes both conventions in adjacent rows.

**Verdict:** confirmed (high).

**Textual check.** I checked every passage the finding cites, in manuscript.txt and in main_conf.tex, and each says what the finding claims.

- **Eq. (12)** (review ll. 357-360): "For p ∈ P+ define its log-odds restricted to the tie, B(p) = ½ log(p(a)/p(b))". The quantity is half the log-odds, but the text calls it the log-odds.
- **Abstract** (l. 031): "if its two conditions have log-odds ±2B, it sends positive probability to the midpoint ... exceeds wc = 1/sinh²B". Here B is half the log-odds.
- **Section 5.5** (l. 318): "symmetric two-atom conjunction with log-odds ±2B". Half-log-odds sense.
- **Theorem 5.3(c)** (ll. 248-251): "conditional priors with log-odds 2B_k ... unconditional prior have log-odds 2B_u". Half-log-odds sense.
- **Theorem 5.3 setting** (l. 234): B = u0ℓ/h². With Gaussian K_h the prior ratio at the query is exp(2u0ℓ/h²), so B is again half the log-odds.
- **Contribution 2** (ll. 105-106): "with log-odds B, 0, −B, the conjunction gives the midpoint positive probability exactly above wc = 1/sinh²B". This is the same configuration as the abstract, which says ±2B, so the two disagree.
- **Introduction** (l. 080): "the log-odds B that set our thresholds". Same loose usage.
- **Restricted log-odds**: l. 361 ("restricted log-odds ±B, 0"), the Table 6 caption (l. 1155) and the Fig. 5 caption (l. 1232) use this name for B(p). The submission's own appendix calls the same quantity "half the prior log-odds" (notation table, l. 747) and "half log-odds B_n = ½ log(p_n,1/p_n,2)" (l. 2716). The word "half" never appears in the main text.
- **Simplex and triangle** (App. C.7 Step 4, l. 3180): "Take the priors p_k,j ∝ e^{B·1{j=k}}". Here B is the full log-odds of the favoured vertex against each other vertex, so the restricted B(p) on an edge is B/2. Table 6's last row (l. 1172) has to say "(c) with B/2 for B".
- **Table 2** (main text, ll. 391-393): the adjacent rows "two atoms, B = 1: midpoint" and "triangle, B = 2: centre" use the two conventions. Fig. 6 does the same (l. 1279: "two atoms, B = 1 / two atoms, B = 2 / triangle, B = 2").

Two things make this worse in the ICML build:
- The paragraph that defines the simplex and triangle priors is a \moveblock{simplex} that the ICML build moves to the appendix (main_conf.tex l. 1430; it appears at review l. 1123-1124). So the main text never defines the triangle's B, and the only main-text definition a reader has is (12).
- Under (12), the triangle's B = 2 would be read as edge log-odds 4. The true value is 2, the same as the two-atom row at B = 1.

**Handling elsewhere in the submission:** it is only partial.
- l. 362 ("The two averaged priors of Theorem 5.3 have B(p±) = ±B with B = u0ℓ/h², so both uses of B agree") reconciles Theorem 5.3's B with (12). It does not fix the name "log-odds", and it does not cover the simplex.
- Table 6's "B/2 for B" admits the second normalisation, but only inside an appendix table cell.

**Substantive check.** The criticism is correct, and its severity (minor) is right.

**No theorem is wrong.** Theorem 5.3 states its B precisely (B = u0ℓ/h²), and so do Prop. 5.5 (via (12)) and C.7 Step 4 (p_k,j ∝ e^{B·1{j=k}}). The problem is the prose and the reuse of one symbol for two quantities.

**Using B = half the log-odds is a reasonable parametrisation.** On atoms ±1, p ∝ e^{Bσ} gives the posterior mean tanh(ζ+B), the Ising external-field convention. But on a two-atom tie, restricting to the tie does not halve anything. Theorem 5.3's priors live only on {−1, 1}, so by the paper's own wording their "log-odds" is 2B (Thm 5.3(c)), while their "log-odds restricted to the tie" is B ((12) and l. 361). The same object gets two values under near-identical names. That is an inconsistency, not merely a convention.

**The reviewer's sensitivity numbers check out:**
- 1/sinh²(1) = 1/1.3811 = 0.724.
- 1/sinh²(2) = 1/13.154 = 0.076.

A reader who takes Contribution 2 literally and sets B equal to a log-odds L = 2 gets wc = 0.076 instead of 0.724, about 9.5 times too small. "Off by roughly a factor of ten" is accurate. Because wc ≈ 4e^{−2B} is exponential in B, the factor-of-2 ambiguity matters for the headline number.

**The Table 2 point also holds.** For the triangle with p_k,j ∝ e^{2·1{j=k}}:
- The favoured vertex against each other vertex has log-odds 2, which is half log-odds 1 on that edge.
- So "triangle, B = 2" carries the same pairwise log-odds as "two atoms, B = 1".
- It sits next to rows using the other convention (Table 2), and next to "two atoms, B = 2" (Fig. 6). This invites a wrong comparison of how confident the conditions are.

The proposed fix is appropriate and needs no new mathematics or computation.

**Minimal fix.** This is a text-only fix. The theorems and the computed numbers stay as they are.

1. **Eq. (12), l. 357:** change the lead-in to "define its half log-odds restricted to the tie, B(p) = ½ log(p(a)/p(b))". Make the same change ("restricted half log-odds") at l. 361, in the Table 6 caption, the Fig. 5 caption and the negative-prompt passage (App. F.2, l. 5458).
2. **Contribution 2, ll. 105-106:** change "with log-odds B, 0, −B" to "with log-odds 2B, 0, −2B", matching the abstract (l. 031) and l. 318.
3. **Introduction, l. 080:** change "the log-odds B" to "the log-odds 2B".
4. **Triangle and simplex parameter:** give it its own symbol, e.g. p_k,j ∝ e^{κ·1{j=k}}, where κ is the log-odds of the favoured vertex against each other vertex.
   - Apply it in App. C.7 Step 4, l. 1124 (m = (e^κ−1)/(e^κ+N−1)), the Table 6 last row (κ/2 for B), Tables 2, 7 and 16, Fig. 6 and Section 7/F.2.
   - Since the ICML build moves the simplex paragraph to the appendix, add one clause to the Table 2 caption, e.g. "triangle: κ = 2, so each edge adjacent to the favoured vertex has B(p) = 1, as in the two-atom row".
   - The alternative is to reparametrise the triangle as e^{2B·1{j=k}} and relabel it B = 1 throughout.


## methodology W2 (minor)

**Finding.** Contribution 2 claims positive midpoint probability 'exactly above wc, in every training set'. The main text does not carry the w = wc case for a general training set: the profile there is nonhyperbolic, so Theorem 5.4 does not apply, and the case rests on Theorem C.14 and Corollary C.15. Neither is stated or sketched in the main text, which only points to them.

**Verdict:** partly_confirmed (high).

**Textual check.** The core point holds. Three details are wrong.

(1) Contribution 2 (lines 105-107, continuing in the right column at line 076) reads: "the conjunction gives the midpoint positive probability exactly above wc = 1/sinh2 B, in every training set (Thm. 5.3, Cor. C.15)". Table 1 (lines 125-127) says the same.

(2) The quoted passage (right column, lines 361-365) reads: "For the conjunction at any two-atom tie (restricted log-odds ±B, 0), in any training set and dimension, the midpoint has positive probability under N(0, Id) exactly when w > wc (Corollary C.15): below wc the only profile, ζ = 0, repels, so Theorem 5.4(c) gives a null basin, and at wc Theorem C.14 applies." For w = wc, the main text gives a pointer and no mechanism.

(3) Nothing else in the main text covers w = wc for a general training set.
- Theorem 5.3 is the toy case "d = k = 1 and D = {(−1, −ℓ), (1, ℓ)}" (lines 231-232). Its proof idea, "for (b) a lower barrier keeps every positive source away from 0, also at w = wc" (lines 272-273), covers only that set.
- Sec. 5.4 says "Nonhyperbolic profiles ... are not covered" and that "along w they occur at the thresholds themselves" (lines 291-295).
- Limitations (lines 420-421) says "Nonhyperbolic profiles and degenerate faces (Remark C.7) are not classified". To a reader of the main text alone this seems to sit uneasily with "exactly ... in every training set".
- The only mechanism summary is the roadmap row at review line 791 ("pin the profile; a cone estimate gives a Lipschitz graph"), and that row is in the appendix (p. 15).

(4) The LaTeX shows the conference build cut text that the extended build keeps.
- main_conf.tex ~1590-1592: the \ificlr branch prints only "at $w_c$ Theorem~\ref{thm:wc} applies". The \else branch has "where it is nonhyperbolic, $F_w$ is nondecreasing and Theorem~\ref{thm:wc} shows that the sources reaching $z$ form a null set".
- main_conf.tex ~1445-1447: the conference build drops "at $w=w_c$ the conjunction at a two-atom tie has probability $0$ in every dataset (Theorem~\ref{thm:wc})".

Inaccuracies in the finding:
- "Neither is stated" is wrong for Cor. C.15. Lines 361-363 state its conclusion C.15(c) in prose, including the qualifier N(0, Id). Only Theorem C.14 is unstated, and only the w = wc case is unsketched.
- The passage is in Sec. 5.5 ("Composing conditions", which starts at line 299), not Sec. 5.3.
- The page reference for C.14/C.15 is right: review lines 3525-3547, p. 65.

**Substantive check.** The finding is correct that the w = wc case rests on the appendix alone.

For the symmetric conjunction:
- F_w(ζ) = (1+w)sinh2ζ/(cosh2ζ+cosh2B) − w tanhζ = 2 tanhζ (cosh²ζ − w sinh²B)/(cosh2ζ + cosh2B).
- So F_w'(0) = (1+w)sech²B − w, which is 0 at w = wc.
- Then Γ(0) = r²F_w'(0)ee^T = 0, so ζ = 0 is nonhyperbolic and Theorem 5.4(a)-(c) do not apply.
- Prop. 5.5(a) does not apply either, because the intermediate field (B = 0) has coefficient −w < 0.
- So for a general training set, nothing in the main text proves the null case at wc. The word "exactly" depends on that case.

The claim itself is true. I worked through the Appendix C.9 chain:
- Lemma C.12 (pinning): u = s − Q is nondecreasing while s > 0. The bound F_w ≥ κ min{ζ³,1} for ζ ≥ 0 holds because cosh²ζ − w sinh²B ≥ sinh²ζ when w ≤ wc. That bound forces s ≳ β/2, which contradicts q → 0.
- Theorem C.13 (cone): φ'(τ1) ≥ λθγ(4−3θ) > 0. Also e^τ α is bounded below while e^τ/β → 0. This gives a 1-Lipschitz graph, so the set is null.
- Both arguments are sound. The problem is therefore exposition only, not correctness.

On venue norms: ICML allows proofs in the appendix, and Contribution 2 already cites Cor. C.15 openly, so "minor" is the right ceiling. Still, the paper sketches every other main-text result. The hardest case of a headline claim gets only a pointer, and the conference build cut a clause the extended build keeps, so a fix is warranted and cheap.

The proposed fix is slightly wrong in two places:
- F_w is not a cubic. It is ζ³/cosh²B + O(ζ⁵), with a global lower bound κ min{ζ³,1}, where the paper's κ = 1/(cosh2 + cosh2B) is not the Taylor coefficient. The local cubic term alone does not pin the profile: Step 2 of Lemma C.12 needs F_w bounded away from 0 on [δ, ∞).
- The seat report's version says the cone estimate "keeps the trajectory from approaching the tie". It does not. It makes the set of sources that do approach a null Lipschitz graph.
- "Restating Corollary C.15" is mostly done already. What is missing is the w = wc mechanism.

**Minimal fix.** Do not restate C.15 and do not weaken Contribution 2. In main_conf.tex, replace the conference-branch clause "and at $w_c$ Theorem~\ref{thm:wc} applies." (~line 1591) with something like: "and at $w_c$, where $\zeta=0$ is nonhyperbolic, $F_w$ is still increasing with $F_w(\zeta)\ge\kappa\min\{\zeta^3,1\}$ for $\zeta\ge0$; this pins the profile at $0$ against the doubly exponentially small off-pair terms, and a cone estimate puts the sources that reach $z$ on a Lipschitz graph of codimension one, a null set (Theorem~\ref{thm:wc})."

If space is tight, use the existing \else text in the conference build instead ("where it is nonhyperbolic, $F_w$ is nondecreasing and Theorem~\ref{thm:wc} shows that the sources reaching $z$ form a null set"). Optionally, restore the \else clause at ~1445-1447, or change Limitations (~line 1934) to "Nonhyperbolic profiles other than the conjunction at $w_c$ (Theorem~\ref{thm:wc}) ...", so that the main text does not appear to contradict itself.

Do not use the reviewer's "F is a cubic" wording.

Separately: the supplementary extended version numbers these results Theorem C.12 and Corollary C.13, not C.14 and C.15. The numbering should be brought into line, or the difference noted, if reviewers are pointed to the supplement.


## methodology W3 (minor)

**Finding.** The main-text (S2) sketch of Theorem 5.2 stops at the identity for Θ and the remark that the last term is nonnegative. It omits the step a reader must verify: m_w is small only in mean square on unit τ-intervals, and β grows by a bounded factor per interval. It also omits that c < 0 reduces to w ≥ 0 by swapping p and q. Separately, the appendix proof sketch of Theorem 5.2(a)/(b) is placed directly under Proposition C.5.

**Verdict:** confirmed (high).

**Textual check.** (i) Main-text sketch, manuscript.txt review lines 262-268 (p. 5): "For (S1), the relative entropy of a posterior to a fixed positive prior is bounded, and integration by parts against w absorbs its time dependence (Lemma C.4); for (S2), at distance r from the nearest atoms of an off-support limit, Θ = r² −|m_w|² + w(1+w)|m_c − m_u|² + o(1) with the conditional, unconditional and guided posterior means relative to the limit, and the last term is nonnegative for w ≥ 0." It ends there. Nothing in the main text says how −|m_w|² is controlled or mentions β's growth. The appendix table row (review line 995) also says only "last term ≥ 0 for w ≥ 0". The mean-square step appears only in the appendix: Proof overview at ~2297 ("the middle term is small in mean square along a converging trajectory"), Step 3 at 2331, and the moved sketch at 2421. (ii) The c<0 reduction is never stated in the main text. Theorem 5.2(a) at 254 is stated "for every c ∈ R", but the sketch speaks only of w ≥ 0. The reduction appears only in the appendix, Step 1 at 2365-2372 ("(1+w)v_q − w v_p, w = −c > 0, c < 0"). (iii) Appendix placement. Proposition C.5 (2383-2393) has parts (a) and (b). After it come its proof (2395-2400) and the bottleneck discussion (2402-2414). Then, at 2416, a bare "Proof sketch. For (a), (S1) survives the negative coefficient ... For (b), a Gibbs inequality gives |x_t − t a_i|² ≤ ε²[...]" with no result named. A reader will take it as a sketch of C.5(a)/(b), but its content is Theorem 5.2(a)/(b). One correction to the proposed fix: the sketch already sits directly before "Proof of the guidance case of Theorem 5.2(a), and of (b)" (line 2424). In main_conf.tex, \placeblock{sketchcfg} comes right before that \begin{proof}. So the "move" part of the fix is moot. What is missing is a heading that names Theorem 5.2. The extended-version txt (its lines 2595-2604) has the same placement, and the same main-text sketch (its lines 262-268).

**Substantive check.** I worked the step myself. The identity is correct: (1+w)|u|² − w|v|² = |(1+w)u − wv|² − w(1+w)|u−v|² for every real w. With tr Cov_qp(a) = r² − |m_p − z|² + e_p, it gives Θ = r² − |m_w|² + w(1+w)|m_c−m_u|² + (1+w)e_pc − w e_pu. The nonnegative last term removes only one obstacle; the term −|m_w|² still has to be handled. Here m_w = ẋ + x − z, and ẋ need not tend to 0 pointwise. The posterior weights over the tied atoms depend on β(x − tz), and the derivative of ẋ is not bounded, so finite kinetic energy gives only ∫_n^{n+1}|m_w|² ≤ 2∫(|x−z|² + |ẋ|²) → 0. Getting from this to the β-weighted integral needs β(n+1)/β(n) = e(e^{n+1}−1)/(e^n−1) ≤ e²/(1−e^{−1}). I checked this, and it yields ∫_n^{n+1} βΘ dτ ≥ ½r²β(n), which is condition (25) along integers n, as Lemma C.3 requires. So the reviewer correctly names the non-obvious step and correctly says the main-text sketch leaves it out. Two caveats. First, the c<0 omission is trivial: c v_p + (1−c) v_q = (1+|c|)v_q − |c|v_p. Even without swapping, w = c−1 ≤ −1 gives w(1+w) ≥ 0. The main text also implicitly covers c ∈ [0,1] through Theorem 5.1. Second, the reviewer's proposed wording "the average of Θ over each interval stays above a positive multiple of r²" is imprecise. The unweighted average needs no β-growth step; the statement that is actually proved is ∫βΘ ≥ ½r²β(n). On venue norms: incomplete main-text proof ideas are normal at ICML. The full proof is complete, so Minor severity is right.

**Minimal fix.** (1) Main text, after "the last term is nonnegative for w ≥ 0" (review line 268; main_conf.tex ~line 1092), add a clause along these lines: "; since m_w = ẋ + x − z, finite kinetic energy makes |m_w|² small in mean square on unit τ-intervals, over which β grows by a bounded factor, so ∫_n^{n+1} βΘ dτ ≥ ½ r² β(n) for large n (Appendix C.6). The case c ∈ [0,1] is Theorem 5.1, and c < 0 is c > 1 with p and q exchanged." (2) Appendix, line 2416: do not move the sketch, because it already sits directly before the Theorem 5.2(a)/(b) proof. Instead, give it a heading that names the result, e.g. change \begin{proofsketch} in the sketchcfg block to \begin{proof}[Proof sketch of Theorem~\ref{thm:twofields}(a) and (b)]. This heading is harmless in the extended build, where the block follows Theorem 5.2. A cleaner alternative for the conference build is to drop \placeblock{sketchcfg}: the "Proof overview" after the restated Theorem 5.2 (~line 2295) already gives the same (S2) argument, including the mean-square remark. In that case, add the one-line Gibbs-inequality remark for (b) to that overview.


## methodology W4 (minor)

**Finding.** The main-text Table 2 column headed 'exact' holds computed values. The two-atom entries are floating-point bisections with stopping rules from the proofs, not interval-verified. The triangle entries are Monte Carlo fractions of the finite-time proxy |ξ| < 5, which the appendix says is not forward invariant. The caption does not state the epistemic status of either.

**Verdict:** partly_confirmed (high).

**Textual check.** The finding quotes the caption correctly. Table 2 caption, review lines 385-388 (main_conf.tex l.1507-1515): "...exact: probability under π0, for the triangle the fraction of 4096 sources (s.e. at most 0.008). At the two-atom midpoint and the triangle centre, 'data, oracle' is within 0.012 of the exact field's fraction of the same sources in every seed." The column header (l.390) is "exact". The values are 0.406/0.878 for two atoms, and 0.133, 0.426 and 0.306 for the triangle. The caption does not say that the two-atom entries are floating-point bisections that were not checked by interval arithmetic. It does not say that the triangle entries count the finite-time proxy |ξ|<5. The appendix says both. Table 17 caption, l.4148-4150: "floating-point exact-flow computations with stopping criteria justified by the proof, and bisection; they are not verified by interval arithmetic". App. F.2, l.4050-4051: "The bound |ξ| < 5 at a finite fast time is not forward invariant by a proof ... a source counted there could still leave". l.4183-4184: the triangle exact value is "the fraction of the first 4096 sources whose profile stays bounded, |ξ| < 5".

The main text does handle the point outside the caption, on the same page. This undercuts the seat's claim that "a reader of the main text alone cannot tell that the reference values are computed, not proved":
- Sec. 7 opens (l.410-412): "Exact-field computations are finite-time evaluations, not proofs; where they can fail they agree with the theorems (Appendices A.4 and F)."
- l.414-415: "On the line, with stopping rules taken from the proofs (stiff Radau and bisection), the midpoint probability...".
- Limitations, l.422-423: "Outside one dimension the numerics are proxies, except the interval-certified sink balls of Appendix F.2."
- The Table 7 caption (l.1290-1291) calls |ξ|<5 at τ̃=10^4 "a proxy for Pr(X1 = z)".
- The caption's own "s.e. at most 0.008" already marks the triangle entries as sampled.

The word "exact" is the paper's defined shorthand for the exact field, i.e. the minimiser of (2) (Sec. 4 l.203-205; notation table l.734). The caption itself writes "the exact field's fraction". So the column contrasts the exact field with learned networks; it does not claim the values are exact. Only the caption phrase "exact: probability under π0" invites the reading "exact probability". The finding has a small inaccuracy: the edge-midpoint entries (0.426, 0.306) come from the theory_basin_map classifier (within 0.2 of the edge midpoint, edge profile bounded by 5; l.4054-4055), not from the centre proxy |ξ|<5. They are still finite-time proxies of the same kind.

**Substantive check.** On the merits, both status claims are right. (i) Two-atom entries: floating-point stiff integration plus bisection for the threshold source, with no interval enclosure (Table 17 caption). In 1-D the stopping rules are forward invariant (l.4050, "unlike the one-dimensional stopping rules"), so the only error is the floating-point error in locating the threshold. The values are reliable, and the seat recomputed 0.4059. Calling them uncertified is accurate but low-stakes. (ii) Triangle entries: Monte Carlo fractions of a finite-time classifier that the paper itself says is not forward invariant. The per-source trapping test (supplement l.4390-4395) is reported for the Table 16 sources (seed 11, 2048), not for the 4096 Table 2 sources. Its own text also says it runs on floating-point trajectories "and therefore not certified". (iii) "Prop. F.2 certifies only positivity": correct. The certified triangle lower bound at 2wc is 2.937e-3 (l.4091), against the estimate 0.133, and l.4097 says the bounds "are not estimates of the basin size". Prop. F.2 also needs S = A with every atom tied (l.4077), so it does not cover the edge-midpoint entries at all.

The real defect is narrow. ICML tables should be self-contained, and the one main-text table that sets a learned network against a reference gives the reference's epistemic status only in surrounding prose and the appendix, with a caption phrase that can be read as "exact probability". The seat overstates two things: that the main text conceals the status, and that the label "exact" itself is wrong, when it is the paper's term for the field. The proposed note on Prop. F.2 is optional, because the main text (l.419-420) already says interval arithmetic certifies only "a positive basin probability" in the sink rows. Severity: minor wording fix.

**Minimal fix.** Fix only the Table 2 caption in main_conf.tex (l.1510-1511); it costs about one caption line. Replace "exact: probability under $\pi_0$, for the triangle the fraction of $4096$ sources (s.e. at most $0.008$)" with "exact: the exact field's probability under $\pi_0$, computed in floating point by bisection with the proofs' stopping rules (Table 17, not interval-verified); for the triangle, the fraction of $4096$ sources classified at the centre ($|\xi|<5$) or an edge midpoint at $\tilde\tau=10^4$, a finite-time proxy (s.e. at most $0.008$; App. F.2)". Optionally rename the column header to "exact field" so it cannot be read as "exact value". Do not add "(computed)" or a Prop. F.2 sentence: Sec. 7 l.419-420 already says the certificate gives only a positive basin probability. If space allows, end the caption with "Prop. F.2 certifies that the centre basin is positive, not its size". Make the matching edit to the ICLR/extended caption branch (main.tex l.1530) for consistency.


## methodology W5 (minor)

**Finding.** Statements that cannot fail by construction sit beside checks that can. Below wc the CIFAR-10 classifier assigns every nonzero projection to a pair atom by Theorem 5.3(b), yet the Figure 9 headline reports no source reaching the midpoint below wc. Sec. 7 lists the zero midpoint probability below wc, which is Theorem 5.3(b) itself, as numerical evidence. The 143 of 3841 signed combinations check a proved implication (Proposition 5.5(a)) and are only a code-consistency check.

**Verdict:** partly_confirmed (high).

**Textual check.** I checked all three quoted passages, and each appears in the submission as the finding says. In two places the paper already discloses the mechanism, which the reviewer does not mention.

(1) Figure 9 caption, review l. 4327-4331 (main_conf.tex l. 6289-6296). The caption opens: "exact guided label averaging sends no source to the midpoint below wc and a positive fraction for every pair from 2wc on." Its last sentence, which the reviewer leaves out, already says: "At the sampled strengths below wc, the reduced classifier assigns every nonzero projection to an atom." App. F.2 l. 4256-4257 says: "Below threshold the reduced model assigns every nonzero projection to a pair atom by Theorem 5.3(b)". App. F.2 l. 4273-4275 adds that Theorem 5.4 and Theorem C.14 fix the below- and at-wc outcome in the full CIFAR field. So the caption tells the reader how the result arises. What it does not do is say that the headline clause is therefore not an observation.

(2) Sec. 7, l. 410-418. It opens: "where they can fail they agree with the theorems". It then lists: "with stopping rules taken from the proofs (stiff Radau and bisection), the midpoint probability of Theorem 5.3 is zero below wc and grows linearly just above it". The same paragraph (l. 420-422) labels the analogous spectral source/saddle rows: "classify only the profile ξ = 0 and end no source at z, which agrees with Theorem 5.4 but does not test it". The below-wc zero gets no such label. App. A.4 l. 1189-1191 repeats it unlabelled ("its probability under π0 is zero below wc"). The appendix does disclose the mechanism. Table 17 caption, l. 4147-4148: "The entry 0 ... means that only the source x0 = 0 reaches the midpoint, as Theorem 5.3(b) states". l. 3900: "Below the threshold the stopping rule labels every source other than 0 an atom at its first check."

(3) Sec. 7 l. 422-424: "The 143 of 3841 random signed combinations with a profile with F′ < 0 all subtract an intermediate prior (Proposition 5.5)". App. A.4 l. 1253-1255 adds: "Proposition 5.5 holds in every sampled combination, and it is not sufficient."

**Substantive check.** Items (1) and (2) are correct. Item (3) is overstated.

(1) CIFAR below wc. In the pipeline (App. F.2 l. 4246-4257), the full-field stage ends a source in one of two ways: it is retained at a single atom, or it is handed off to the pair. After the handoff, below wc, the reduced model sends every nonzero projection to an atom, citing Theorem 5.3(b). No path labels a source "midpoint" below wc. The a-posteriori envelope test can only leave a source unresolved, never send it to the midpoint. Independently, l. 362-365 (Corollary C.15 with Theorem 5.4(c)) proves midpoint probability 0 below wc for the conjunction at any two-atom tie, in any training set and dimension. So the headline clause cannot fail by construction, and the theorem already proves it. By contrast, "positive fraction for every pair from 2wc" with 512 sources is a real finite-sample observation that could have failed.

(2) The line computation (Algorithm 1, l. 3963-3977). Below wc the only root of Fw is 0. The rule "ζ > max(0, ζmax) → 1" therefore fires at the first check for every x0 ≠ 0. The Radau stage is odd and order-preserving, so the sign of x0 survives it. Hence P0 = 0 is fixed once the root bracketing returns only ζ = 0, and the root bracketing is already checked separately in Fig. 2(a). This is the same logic as the source/saddle rows, which the paper itself says do not test Theorem 5.4. Its own standard should apply here, and the formal near-threshold law above wc is the part that actually tests something.

(3) The randomized check does not use Proposition 5.5 as a classifier. It computes the profiles of F and the signs of F′, then inspects the coefficient pattern. It is a random test of the contrapositive of Prop. 5.5(a), and it could fail through an error in the proof as well as through a coding error. So the reviewer's claim that it "can fail only through a coding error" is wrong, and under the paper's own "where they can fail" framing it legitimately belongs in Sec. 7. A more precise label ("randomized check of Prop. 5.5(a)") is optional polish, not a defect. The proposed three-group restructuring is more than this needs: the problem is two unlabelled by-construction clauses in an otherwise careful text. This is a presentation issue, not a correctness one, and "minor" is the right severity for ICML.

**Minimal fix.** (a) Figure 9 caption: start with "exact guided label averaging sends a positive fraction of the sources to the midpoint for every pair from 2wc on." Replace the last sentence with: "Below wc the reduced classifier assigns every nonzero projection to an atom (Theorem 5.3(b)), so the zeros there hold by construction, as Corollary C.15 requires."

(b) Sec. 7, l. 414-418: rewrite to mirror the source/saddle sentence. Suggested text: "On the line, with stopping rules taken from the proofs, the midpoint probability of Theorem 5.3 grows linearly just above wc, as a formal near-threshold law predicts (Figure 2(b)); below wc the stopping rule labels every nonzero source an atom, which agrees with Theorem 5.3(b) but does not test it."

(c) Make the same change in App. A.4 l. 1190.

(d) Optional: for the 143/3841 sentence, write "a randomized check of Proposition 5.5(a)". Do not reclassify it as a by-construction or code-only check. No three-group restructuring is needed.


## methodology W6 (minor)

**Finding.** The claim that matching the exact field at a tie needs a spatial Lipschitz constant 'of order ε^-2' is informal. 'Matching' is undefined, and the App. D mean-value argument gives only a lower bound for the data predictor (ε^-3 for the velocity). Sec. 1 broadens it to 'the exact blend needs' this constant, but App. D's own bounded-derivative predictor reproduces the attraction threshold, and Proposition D.1 says attracting fixed points of a 1D data predictor carry mass.

**Verdict:** confirmed (high).

**Textual check.** The submission says what the finding says, and nothing elsewhere in it fixes the point.

(a) Sec. 6, lines 400-403 (main_conf.tex 1730-1732): "Matching the exact field at a tie requires a spatial Lipschitz constant of order ε−2, which the input asinh(tx/ε2) resolves, so the atom-versus-blend dichotomy does not survive regular approximation (Section 1)." No norm, tolerance or neighbourhood is given. The sentence just before it (lines 381-383) introduces "spatial Lipschitz constant L(t)" as the Lipschitz constant of the learned velocity vθ.

(b) Sec. 1, lines 136-139 (main_conf.tex 463-466): "The atom-versus-blend dichotomy does not transfer: the exact blend needs a Lipschitz constant of order ε−2 and standard velocity networks miss it". This is broader still: it attaches the requirement to "the exact blend" and puts it next to velocity networks.

(c) App. D, lines 3688-3690: "The exact two-atom mean varies by a fixed amount across an interval of width O(ε2) near the tie. Matching this variation forces the spatial Lipschitz constant to grow at least as ε−2 by the mean value bound." This is a lower bound, and it is stated for the mean (the data predictor). "Matching" is again undefined.

(d) The paper's own conventions make the Sec. 6 sentence a statement about the velocity:
- Eq. (3), lines 172-176, defines the "exact field" as the velocity v_p = Σ q_j (a_j − x)/ε, with ε = 1 − t (line 173).
- Line 3677 uses L(t) for that velocity: "The exact field toward one atom, (a − x)/ε, has L(t) = 1/ε".

(e) The appendix itself contains the counterexample to the Sec. 1 wording:
- Line 3685: "A bounded-derivative predictor can reproduce the same attraction threshold."
- Prop. D.1(b), lines 3569-3572: a fixed point with g′(z) < 1 is the limit of a nonempty open interval of states.

(f) App. F.2, line 1204, adds that a data predictor without the ε²-scale input "reaches it in a single seed at B = 1, 2wc" (see also Table 2, "data" column, 0.083 ± 0.166).

The unused \else branch at main_conf.tex 1736-1738 says "of order at least ε^{-2}, because the exact two-atom mean varies...", but it is not in the submitted build. The supplementary extended version (lines 170-171, 604-606, 5202-5207) has the same wording as the submission.

**Substantive check.** I worked the step myself. Posterior weights are q_j ∝ p_j exp(−|x − t a_j|²/(2ε²)), so D_x m = (t/ε²) Cov_q(a).

At a two-atom tie, m = z + ((a − b)/2) tanh(B + t⟨x − tz, a − b⟩/(2ε²)).
- The mean changes by a fixed fraction of |a − b| across a layer of width about ε²/(t|a − b|).
- Its slope reaches t|a − b|²/(4ε²).
- So Lip(m) = Θ(ε⁻²) near the tie.

Now take an approximation m̂ with sup|m̂ − m| ≤ δ < Δ/2 on a segment of length Cε² across the layer, where Δ is the change in m over the segment. The mean value theorem gives Lip(m̂) ≥ (Δ − 2δ)/(Cε²).

The velocity is v = (m − x)/ε. It changes by about Δ/ε over the same segment, so any v̂ within δ < Δ/(4ε) of it has Lip(v̂) ≥ c/ε³. Equivalently, D_x v = (D_x m − I)/ε = Θ(ε⁻³).

Point by point:
1. "Matching" is undefined: correct.
2. ε⁻³ for the velocity: correct. Read with the paper's own definitions ("exact field" = velocity, L(t) = the velocity's Lipschitz constant), the Sec. 6 order ε⁻² is wrong by a factor of 1/ε. It is right for the data predictor, or for the τ-time field m − x. The conclusion is unaffected, because ε⁻², ε⁻³ and even ε⁻¹ are all non-integrable.
3. "Lower bound, not an order": a weak sub-point. The argument does give only a lower bound, but the exact mean attains Θ(ε⁻²), so ε⁻² is the tight required order for the data predictor. "Requires ... of order" already reads as a necessity claim. The only defect is the dropped "at least".
4. Sec. 1 broadening: correct. Take a bounded data predictor with continuous ∂_x x̂1, so its data Lipschitz constant is O(1) and its velocity constant is O(1/ε). Under the linear-growth hypothesis, Prop. D.1(b) gives an attracting fixed point positive mass under a Gaussian source. The time-independent example in App. D even reproduces w_c exactly. So reaching a blend, even with the exact threshold, does not need ε⁻²; only matching the exact field near the tie does. The paper proves nothing showing that reproducing "the exact blend" (its probability) needs ε⁻².

Severity: minor. This is wording and precision, not a mathematical error in any proved result.

**Minimal fix.** 1. Sec. 6, lines 400-403. Replace the sentence with: "If an approximation of the exact posterior mean stays within δ of it on a segment of width Cε² across a two-atom tie, with δ below half the mean's variation Δ there, the mean value theorem forces its spatial Lipschitz constant to be at least (Δ − 2δ)/(Cε²). The exact mean attains this order. For the velocity (m − x)/ε, the order is ε⁻³. Both are non-integrable, so the atom-versus-blend dichotomy does not survive regular approximation (Proposition D.1(a))." Keep the asinh(tx/ε²) clause.

2. Sec. 1, lines 137-138. Replace "the exact blend needs a Lipschitz constant of order ε−2" with "matching the exact field near a tie needs a data-predictor Lipschitz constant of order ε⁻² (ε⁻³ for the velocity)". Optionally add "although a bounded-derivative predictor can still blend (Appendix D)".

3. App. D, lines 3688-3690. State δ, the neighbourhood and both parametrisations in the same one-sentence form. A formal lemma is optional, since the proof is two lines.


## methodology W7 (minor)

**Finding.** Three sentences in the introduction are broader than the theorems behind them. (i) 'The support of the regression target is fixed by the number and signs of the combined fields', although Proposition 5.5 makes number and signs necessary only, and 'regression target' should be 'endpoint law'. (ii) Contribution 1 omits the normalisation Σc_k = 1 that Proposition 5.5 assumes. (iii) 'Every endpoint is determined there', although nonhyperbolic profiles and degenerate faces are unclassified.

**Verdict:** partly_confirmed (high).

**Textual check.** All three quoted passages are in the submission. Review line numbers are from manuscript.txt, where the two columns interleave.

(i) Right column, lines 099-104: "For memorisation theory: as t → 1 the support of the regression target is fixed by the number and signs of the combined fields, so label noise, label averaging, guidance with w ∈ [−1, 0) and bounded nonnegative schedules leave it on the training set". The LaTeX source is main_conf.tex:456-458. The submission states the necessity-only scope elsewhere:
- line 358-360: "A blend of two examples thus needs a subtracted intermediate field ...; this is necessary, not sufficient"
- Limitations, 421-422: "Proposition 5.5 is necessary only"
- Contribution 1 itself says "needs".
So only this sentence is loose. The abstract (012-013) and the Conclusion (437) use "regression target" for the field, so "support of the regression target" is a category slip for the endpoint law.

(ii) Contribution 1, left column, lines 096-099 (main_conf.tex:308-309): "With positive priors, among combinations of exact fields with constant coefficients, leaving the training set needs three or more fields, one of them subtracted". The normalisation is missing. Proposition 5.5 assumes it (371-374: "constant coefficients summing to one"), as do Thm 5.2(a) (254: "c v_p + (1 − c) v_q"), Thm 5.4 (291), the Sec. 5 template (195: "ẋ = m̄ − x") and Lemma C.4 ("Σ_k c_k(t) = 1"). The abstract carries it through "fixed affine combinations ... such ... combinations", and line 046 says "every fixed affine combination of two fields". The reviewer missed two further instances of the same omission:
- Contribution 3 (right column, 081): "mixtures and two-field combinations only reweight"
- the Conclusion (431-433): "Among combinations with constant coefficients, leaving the training set needs three or more fields".

(iii) Left column, lines 081-083 (main_conf.tex:296): "We study the regime because every endpoint is determined there, so interventions can be compared exactly." Limitations (420-422) says "Nonhyperbolic profiles and degenerate faces (Remark C.7) are not classified".

**Substantive check.** (i) Holds. "Fixed by" reads as "determined by", which makes number and signs sufficient. Proposition 5.5 makes them necessary only. With three fields and one subtracted, whether the endpoint law leaves the training set also depends on the restricted log-odds and the magnitudes: Prop. 5.5(b) needs the subtracted field to be intermediate, and 5.5(c) blends only for w > 1/sinh²B. The consequence the sentence draws ("so label noise ... leave it on the training set") is correct, but it rests on Thms 4.2, 5.1 and 5.2, not on "number and signs" fixing the support.

(ii) Holds, and the reviewer's counterexample is right. With τ = −log ε, a field c·v_p gives dx/dτ = c(m_p − x). For c = −1 the atoms repel and |x| grows like 1/ε, so no source ends on an atom. An even simpler case is two fields with one subtracted and coefficients summing to zero, v_p − v_q. Here dx/dτ = m_p − m_q, which is bounded and decays like exp(−c/ε²) away from ties. So X_1 is a C¹ deformation of X_0, its law is absolutely continuous, and almost every source leaves the training set with only two fields. Read literally, Contributions 1 and 3 and the Conclusion are false without "summing to one".

(iii) Does not hold as an overclaim. Lemma C.4 (manuscript.txt ~line 3068; App. C) proves the following: for every signed combination with positive priors and coefficients summing to one, including bounded-variation schedules, trajectories are unique and bounded and converge to a point of C′. So in this regime every endpoint does exist and is a deterministic function of the source, which is the natural reading of "determined". "So interventions can be compared exactly" can be misread as "the theory classifies every case". That is a mild ambiguity, not a claim broader than the theorems. The reviewer's replacement wording is accurate because of Lemma C.4, but it is optional.

Overall, (i) and (ii) stand as minor scope and quantifier slips, (ii) being the substantive one; (iii) is cosmetic.

**Minimal fix.** (i) Line 100 (main_conf.tex:456-457): replace "the support of the regression target is fixed by the number and signs of the combined fields" with "the endpoint law of the regression target can leave the training set only through a signed combination of three or more fields (a necessary condition)". Alternatively use the reviewer's wording: "whether the endpoint law can leave the training set is constrained by the number and signs of the combined fields".

(ii) Contribution 1 (main_conf.tex:308-309): write "among affine combinations of exact fields (constant coefficients summing to one)". Make the same change in Contribution 3 ("mixtures and affine two-field combinations") and in the Conclusion (line 431, main_conf.tex:2013: "Among affine combinations with constant coefficients").

(iii) Optional. At line 082 write "because the field is explicit there and every trajectory converges (Lemma C.4), so each endpoint is a deterministic function of the source and interventions can be compared on an exact target". This needs no new proof.


## methodology W8 (minor)

**Finding.** The reproducibility statement says all results are proved in the appendices. Theorem B.7, Example A.1, the post-handoff envelope, the single-atom retention rule and the per-source trapping test are proved only in the supplementary extended version. They do appear there (Prop. F.10, Cor. F.11, Prop. F.12, Props. F.4-F.5), but its result numbering differs from the manuscript's. No headline theorem depends on these results.

**Verdict:** confirmed (high).

**Textual check.** The finding is accurate. The reproducibility statement, review line 844, says: "Every assumption is stated where it is used, and all results are proved in the appendices." Five results in the submission have only a sketch or nothing, and each one sends the reader to the supplement:
- Theorem B.7: "Proof sketch." at 1626, then "The supplementary material gives the full proof." at 1631.
- Example A.1: "Proof sketch of Example A.1." at 2194, then "The supplementary material gives the full proof." at 2197-2198.
- Per-source trapping test, 4100: "the supplementary material states and proves the trapping test".
- Post-handoff envelope and single-atom retention rule, 4286-4287: "The supplementary material states and proves both results (the envelope and the retention rule)".

Nothing else in the submission corrects line 844. The word "extended" never appears in the manuscript, so the reader is never told that "supplementary material" means a separate extended version. The phrase also means the code archive at line 801. The Table 4 proof roadmap adds to the problem. It gives "Thms. B.5, B.7 (hard conjunction) | B.3" (775) and "Ex. A.1 | C.4, Sec. 5.2" (780), yet those sections hold only sketches for B.7 and A.1. It has no row at all for the handoff results.

The numbering claim is also correct, and the mismatch is wider than the finding says:
- Manuscript Prop. F.2 / Lemma F.1 (certified sinks, 793, 4077) are supplement Prop. F.5 / Lemma F.3. The trapping test is supplement Prop. F.4.
- Manuscript Prop. C.8 (negative prompts, 3324) is supplement Prop. F.1.
- Manuscript Lemma C.9 is supplement Lemma F.7.
- Manuscript Thms. C.13, C.14 and Cor. C.15, which the main text cites at 363-365, are supplement C.11, C.12 and C.13.

One small imprecision: Theorem B.7 and Example A.1 keep the same numbers in both documents. The supplement numbers in the finding (F.4-F.5, F.10-F.12) apply only to the trapping and handoff results. This does not affect the finding.

The claim that no headline theorem depends on these results holds. Still, Theorem B.7(c) backs a main-text sentence: "Under hard conditioning on class labels the threshold disappears ... (Theorem B.7(c))" (lines 312-317). Example A.1 backs the sentence that "The null set in Theorem 5.1 cannot be removed" (240-243).

**Substantive check.** The criticism is correct, and it is about precision, not mathematics. The submission is honest in each local passage: it labels the sketches as sketches and points to the supplement. But the global sentence at 844 and the roadmap at 775/780 claim that every proof is in the appendices, and that is false for five results. ICML allows proofs in the supplementary material. It does not make deferring them an error. The fault is the inaccurate statement, together with pointers that give no section or result number in a supplement whose numbering differs. A reader checking those results cannot find them by number, and some numbers collide: manuscript Prop. F.2 is supplement Prop. F.5, and supplement F.1/F.2 are other results. This makes cross-checking error-prone, as the seat says.

I checked that the deferred proofs are actually complete in the supplement.
- Example A.1 (supplement 2314-2357): I re-derived each step. |x−t(c−ν)|²−|x−t(c+ν)|² = 4tζ gives odds e^{2βζ}, so m_p = c+ν tanh(βζ). The ODE is ζ' = A0 tanh(βζ) − ζ, since t+ε=1. If A0β>2, then 0<ζ≤A0/4 implies ζ'>0 in both cases (tanh x ≥ x/2 on [0,1]; and A0 tanh 1 − A0/4 > 0). With the limit set C={c−ν, c, c+ν}, the limit is a1. Correct.
- Theorem B.7 (supplement 1722-1751): a full proof, with a concentration bound on posteriors, forward-invariant balls, and the flow-map diffeomorphism argument.
- Prop. F.4 (4320-4352): a trapping-ball proof.
- Props. F.10, Cor. F.11, Prop. F.12 (4663-4756): each stated with a Setup/Step proof.

Minor severity is appropriate.

**Minimal fix.** 1. Replace line 844 (main_conf.tex near line 2111ff, in the reproducibility paragraph) with: "Every assumption is stated where it is used. All results are proved in the appendices, except Theorem B.7, Example A.1, the per-source trapping test and the post-handoff envelope and retention rule. Their full proofs are in the extended version in the supplementary material (Thm. B.7, Ex. A.1, Prop. F.4, Prop. F.10, Cor. F.11 and Prop. F.12 there)."
2. At lines 1631, 2197-2198, 4100 and 4286-4287, replace "the supplementary material" with "the extended version in the supplementary material (Prop. F.4 / Props. F.10-F.12 there)", as appropriate.
3. In Table 4, mark the B.7 and Ex. A.1 rows "sketch; full proof in supplement", and add a row for the handoff results.
4. Either make the extended version keep the conference numbering, or add a short concordance table. The table needs at least these pairs (manuscript → supplement): C.8→F.1; C.9→F.7; C.13/C.14/C.15→C.11/C.12/C.13; F.1→F.3; F.2→F.5.

Cheaper alternative for items 1-2: move the short full proofs of B.7 (about 30 lines) and Ex. A.1 (about 40 lines) into the appendix. Then only the Appendix-F results need supplement pointers.


## methodology W9 (minor)

**Finding.** Two quantitative statements in the prose disagree with what is proved. (27) bounds the squared distance by ε^2(C + 2w log N log(1/ε)), so the distance exceeds ε by a factor of order sqrt(log(1/ε)), not log(1/ε) as App. A says. The main text says equal negative scales 's ≤ 10 never blend there', while App. C.8 proves this for every s > 0.

**Verdict:** partly_confirmed (high).

**Textual check.** Part 1, the log(1/ε) factor in App. A: refuted. The text the reviewer read comes from a pdftotext error. manuscript.txt review lines 1095-1096 read: "Under hard conditioning, part p(b) says that guidance does not prevent collapse. Our bound exceeds the rate ε of the unguided / field only by a factor of order log(1/ε)". The LaTeX has "part~(b)", with no "p". The stray "p" is the large radical sign from the line below. pdftotext writes the cmex radical as "p" and often moves it up one line. The same thing happens at review line 2651 (manuscript.txt 3685-3686), where the display \sqrt{2/\pi} comes out as a lone "p" above "P0 = 2/π". Radicals also disappear at review lines 277 ("cosh ζu = w/wc"), 862 ("ρ d/M") and 880 ("asinh(1/ w)"). The source of the build, main_conf.tex:1157-1158, reads "Our bound exceeds the rate $\eps$ of the unguided field only by a factor of order $\sqrt{\log(1/\eps)}$". main.tex:1177 is the same. The file is dated Dec 9 19:03, before the Dec 10 04:12 text extraction. So the submission already gives the factor the reviewer proposes.

Part 2, s ≤ 10 vs any s > 0: confirmed. Sec. 5.3, review lines 374-375 (manuscript.txt 567-568; main_conf.tex:1602, the \ificlr branch that was built), says: "at B(ppos) = 2, B(pneg) = 1/4 it is (3.41, 6.06) at s = 0.91, which contains a recipe with midpoint probability 0.316, and equal scales sneg = s ≤ 10 never blend there." There is no pointer to the stronger result. App. C.8, review lines 3374-3376, proves: "...impossible when (r+ − 2)(r− − 2) ≤ 3. At B(pneg) = 1/4, r− < 2, so equal scales never blend there, at any s > 0." The bound s ≤ 10 comes from the numerical grid in App. F (review line 4003: "on a grid of step 0.01 in [0.05, 10]"). The main text gives no stronger version anywhere else. The other branch (main_conf.tex:1616-1617) and the extended version (main.tex:1621, 1636; supplement line 374) also say "s ≤ 10".

**Substantive check.** Part 1. I checked (27) step by step. Step 2 gives 2t u·(ai − m) ≤ 2ε² log N. Step 3 gives Ẏ ≤ −2Y/ε + 2wε log N / t, so d(Y/ε²)/dt ≤ 2w log N/(tε). Integrating with ∫ ds/(s(1−s)) = log(t(1−t0)/(t0 ε)) gives |xt − t ai|² ≤ ε²[C + 2w log N log(1/ε) + O(1)]. The distance is therefore O(ε·sqrt(log(1/ε))), as the reviewer says. The submission states exactly this factor, so it has no error here. Even the reviewer's reading, log(1/ε), would only have been loose, since it is a valid upper bound.

Part 2. I re-derived the App. C.8 result for equal scales. With s_neg = s, the unconditional coefficient is 1 > 0, and F = tanh ζ + s[tanh(ζ+B+) − tanh(ζ+B−)]. Multiplying by (1+x)(1+r+x)(1+r−x), with x = e^{2ζ}, gives r+r−x³ + [2s(r+−r−) + r+ + r− − r+r−]x² + [2s(r+−r−) + 1 − r+ − r−]x − 1, which matches the paper. By Prop. C.8, a sink, or any degenerate profile, needs three positive zeros counted with multiplicity. By Descartes' rule that needs signs (+,−,+,−), i.e. r+ + r− − 1 < 2s(r+−r−) < r+r− − r+ − r−. That is possible only if (r+−2)(r−−2) > 3. At B(pneg) = 1/4, r− = e^{1/2} ≈ 1.65 < 2 and r+ = e^4 > 2, so the product is negative. Otherwise there is exactly one simple positive zero, F crosses it upward, F' > 0 there, and Pr(X1 = z) = 0. So the appendix does prove the claim for every s > 0. The main text is true but reports only the grid range, which understates the theorem. A reader could wrongly infer that s > 10 is open or blends. The finding calls this a "disagreement"; it is really an understatement, which is how the reviewer's own report describes it ("Both statements understate the proved result"). Severity: minor, presentation only.

**Minimal fix.** Drop the first half of W9. main_conf.tex:1158 and main.tex:1177 already read "a factor of order $\sqrt{\log(1/\eps)}$". An optional step, so that text extraction cannot lose it again, is to write it as $(\log(1/\eps))^{1/2}$. For the second half, in main_conf.tex:1602 (\ificlr branch) replace "and equal scales $s_{\mathrm{neg}}=s\le10$ never blend there." with "and equal scales $s_{\mathrm{neg}}=s$ never blend there, at any $s>0$ (Appendix~\ref{apx:negprompt})." Make the same change at main_conf.tex:1616-1617 and at main.tex:1621 and 1636. Optionally, App. F (main_conf.tex:5841) could add one clause saying that the grid result for (2, 1/4) agrees with the all-s proof in App. C.8.


## domain W1 (minor)

**Finding.** Table 1 is the paper's map of interventions against regimes. In its hard shared-label column, the regime of classifier-free guidance as trained with condition dropout on class labels, the rows for guidance with w ≥ 0, positive mixtures and fixed two-field combinations are marked as not covered. The cited version, Liu & Zuazua (2026, v2), covers two finite atomic laws with different supports and any λ ≥ 0. I checked its full text: Theorem 2.5 gives convergence of every trajectory to a finite equilibrium set, and Corollary 3.7 (nested supports, λ > 1, i.e. class field against unconditional field) places every deterministic endpoint in the class atoms or at ties of class atoms. Through App. C.1's change of variables this fixes the support for the guidance cell up to mass at ties. The manuscript cites Corollary 3.7 only for identifying labels. Readers come away thinking nothing is known in the practice-relevant regime, and the paper misses that its Theorem 5.4 method could decide the one open part, whether class ties carry mass.

**Verdict:** confirmed (high).

**Textual check.** The submission says what the finding reports. Table 1 caption (lines 110-111): "Hard: h = 0, at identifying labels or at class labels shared by several. ... –: not covered." In the "Hard, shared labels" column, the rows "Positive field mixtures, e.g. label averaging, guidance w ∈ [−1, 0)" (118-119), "Guidance w ≥ 0, fixed or a bounded nonnegative schedule" (120-122) and "Any fixed affine combination of two fields" (123-124) all read "–". The only filled cells in that column are the single class field (Thm 5.1 on the class, 116-117) and the conjunction (Thm B.7, 125-128). In the main_conf.tex source this is the Table 1 block at roughly lines 421-457.

Corollary 3.7 of Liu & Zuazua is cited only for identifying labels. Lines 1096-1097: "for a fixed w > 0, Liu & Zuazua (2026, Theorem 2.5(ii) and Corollary 3.7) give the rate O(ε)", in the context of Thm 5.2(b). App. C.1, lines 1819-1822: "for guidance under hard conditioning with a fixed w > 0, the convergence of every trajectory to the labelled atom in Theorem 5.2(b) also follows from their Theorem 2.5 and Corollary 3.7. General pairs of supports ... which Liu & Zuazua (2026) treat, are not considered here." Neither the main text nor the appendix carries their nested-support result over to class labels.

Partial handling elsewhere:
- App. A.2 (940-943) reports that Thm 2.5 covers two finite atomic laws with λ ≥ 0 and every trajectory converging to finitely many nearest-support equilibria.
- Table 8 (1841-1843) says "Two finite atomic laws, possibly different supports, fixed weight | Every trajectory converges ... A tie can be an endpoint."
So the bare convergence fact is in the appendix, which makes the finding's "readers think nothing is known" a little strong. But it is never linked to the shared-label column, and the confinement to class atoms or class ties is stated nowhere.

Other passages make the misreading easier:
- The abstract (043-047) says "for labels shared by many examples only local results hold".
- §1 (083-086) says only "our results do not say that such guidance only reweights".
- Limitations (410-412) says "Hard conditioning beyond the conjunction (Appendix B.3), different supports ... are not covered".
- The caption's "–" is ambiguous between "not proved here" and "unknown". The caption's other "not covered" items, such as score smoothing, suggest "here".
- The extended version is identical on all these points (supp. lines 1558, 2743-2745, 2772).

**Substantive check.** The criticism holds on the merits. I could not open Liu & Zuazua v2 (no web access and no local copy), so I checked the key claim by deriving it from Thm 2.5 as the manuscript itself reports it.

Setup. The hard shared-label guidance field (1+w)v_{p_c} − w v_unc, where p_c is uniform on class S_c and p_unc uniform on A, has weights summing to one. Under App. C.1's change of variables (lines 1764-1765, x = t y, same endpoint) it becomes λ∇log μ^1 + (1−λ)∇log μ^2 with λ = 1+w > 1 and nested supports A1 = S_c ⊆ A2 = A. That is exactly their two-law setting.

Equilibrium condition. A limit y of the heat flow must satisfy y = λu1 + (1−λ)u2, where u_k lies in the convex hull of N_k(y), the nearest points of A_k. The reason: posterior weights on non-nearest atoms vanish exponentially, and the drift (target − y)/2s must vanish along a subsequence for the trajectory to converge. This matches the manuscript's "nearest-support equilibria".

Derivation. Rewrite the condition as u1 = y/λ + (1 − 1/λ)u2. Then |u1 − y| ≤ (1 − 1/λ)·r2 < r2 ≤ r1, where r_k = dist(y, A_k) and r2 ≤ r1 because A1 ⊆ A2. If N1(y) = {a} is a single atom, then |u1 − y| = r1, a contradiction unless r2 = r1 = 0, i.e. y = a ∈ A1. So every endpoint is a class atom or a point with at least two nearest class atoms (a class tie).

Consequences:
- This is what the reviewer attributes to Cor. 3.7. It also agrees with the authors' own use of Cor. 3.7 for a singleton A1, where it yields "the labelled atom".
- Through C.1 (finite-time diffeomorphism, lines 1799-1801), every CFM source under fixed w > 0 converges to a class atom or a class tie. That is a global result in the cell the paper marks "–", and it contradicts a reading of the abstract's "only local results hold" as a statement about the field.
- For the two-field affine row, Thm 2.5 gives at least convergence of every trajectory.
- For the positive-mixture row, only two-field mixtures are covered, by convergence alone, and nested λ ∈ [0,1) gives no confinement: blends λa + (1−λ)b are equilibria when λ < 1/2. So filling that row adds less than the summary implies.
- Prior results apply to fixed w only, not to the table's bounded-variation schedules.

The reviewer's suggested tool is probably the wrong one. Theorem 5.4 and the B.7 trap are stated for P_N+ priors and look for positive mass. The paper's own (S2)/Lemma C.3 template seems to settle the open part in the opposite direction. At an off-class-atom limit z: Θ = (1+w)r1² − w r2² − |m_w − z|² + w(1+w)|m_c − m_u|² + o(1) ≥ r1² + o(1) > 0, using r2 ≤ r1 and w ≥ 0. Then βΘ − d → +∞, so the basin of every class tie would be Lebesgue-null, and hard class-label guidance at fixed w would end on class atoms a.s. This is my unverified sketch: Lemma C.3's hypotheses under a prior that is zero off S_c still need checking.

Overall, the core finding stands: the cited prior work says more in the practice-relevant cell than the paper relays. It is minor and fixable by rewriting.

**Minimal fix.** 1. Table 1 (main_conf.tex, Table 1 block around lines 421-457), "Hard, shared labels" column:
   - Guidance row: replace "–" with "fixed w > 0: every source → a class atom or a tie of class atoms (Liu & Zuazua 2026, Thm 2.5, Cor. 3.7, via App. C.1); mass at ties open".
   - Two-field affine row: replace "–" with "fixed coefficients: every source converges (Liu & Zuazua 2026, Thm 2.5)".
   - Positive-mixture row: if wanted, "two fields: every source converges (ibid.)".
   - Caption: change "–: not covered" to "–: not covered by this paper or the cited results". If space is tight, mark the three cells with a dagger and add one caption sentence instead.
2. App. C.1, paragraph at lines 1819-1822 (main_conf.tex around line 3032): add one sentence, e.g. "With class labels the class support is nested in the full one, and for fixed w > 0 their Theorem 2.5 and Corollary 3.7 place every endpoint at a class atom or at a tie of class atoms; we do not decide whether such ties carry mass."
3. Section 2, convergence paragraph (lines 155-159): add one clause to the same effect.
4. Abstract (line 046-047, main_conf.tex line 193): change "only local results hold" to "we prove only local results", so it does not imply that no global result exists.
5. Optional and worth checking before submission: the (S2) computation Θ ≥ r1² + o(1) > 0 at any off-class-atom limit suggests Lemma C.3 gives null basins at every class tie. If it holds, the guidance cell becomes "atoms of the class, a.s. (fixed w ≥ 0)", and §1 (083-086) could say that class-label guidance on the exact field keeps the class atoms.


## domain W2 (minor)

**Finding.** The appendix says the paper asks where composition ends on the exact empirical field and is not aware of any analysis of that question. Liu & Zuazua v2 present their setting as combining scores to favour a condition or compose information. They analyse fixed signed mixtures of two possibly unrelated finite atomic laws and prove convergence to a finite equilibrium set that includes ties. That covers where two-condition compositions end. What is new here is the three-field signed conjunction and the decision of which ties carry mass.

**Verdict:** partly_confirmed (high).

**Textual check.** The sentence is in the submission as quoted. App. A.2, "Composition" paragraph, review lines 949-956 (main_conf.tex l. 669; identical in main.tex l. 688 and in the extended version at its review l. 967). It opens: "Compositional generation adds the guidance terms of several conditions (Liu et al., 2022)" (l. 949). It closes: "These works ask whether composition samples the intended law. We ask where it ends on the exact empirical field, and we are not aware of an analysis of that question." (l. 955-956). The sentence has no qualifier.

The paper does credit Liu & Zuazua elsewhere, and the "not aware" claim is not repeated in the main text:
- The paragraph directly before it (App. A.2 "Convergence of the flow", l. 939-947) says "Liu & Zuazua (2026, Theorem 2.5, version 2) prove that for a mixture or guidance of the scores of exactly two finite atomic laws, with weights λ and 1 − λ ... every trajectory converges to one of finitely many nearest-support equilibria", notes the midpoint (tie) limit of their Remark 2.7, says "which equilibria are reached is left open (their Section 7)", and ends with "ours, which add arbitrary mixtures, schedules of bounded variation and three-field blends."
- Contribution 3 (l. 81-89) and §2 (l. 155-159) credit the fixed-strength two-field result to Jiang & Ma plus Liu & Zuazua.
- App. C.1 (l. 1764-1765, Table 8 l. 1841-1843) states that combinations of exact fields map to the same combinations of heat scores of the weighted empirical laws, and that under Liu & Zuazua "A tie can be an endpoint."

So the needed facts sit one paragraph above the sentence, but the sentence itself is not limited to the part that is new. I could not check the reviewer's quote from Liu & Zuazua ("to favor a prescribed condition or compose information") offline. The refs.bib note that their v1 was titled "Geometric Asymptotics of Score Mixing and Guidance in Diffusion Models" fits that framing.

**Substantive check.** The criticism is right in part, and the reviewer states it too broadly.

1. Where the sentence overreaches. By the paper's own change of variables (App. C.1), Liu & Zuazua's dynamics λ∇log μ¹ + (1−λ)∇log μ² for two finite atomic laws is the exact empirical field combined from two priors. Their Theorem 2.5 therefore already says where a constant-weight two-field combination ends: every trajectory converges to a nearest-support equilibrium, and a tie is possible. Several things the paper itself treats as composition are two-field combinations:
- the equal-weight average of two conditional fields. This is (11) at w = 0 with K = 2, and also label averaging and a constant-weight OR/mixture.
- a negative prompt by substitution, (1+s)v_pos − s v_neg (Table 6, l. 1160: "none: two fields").
- guidance itself.
Liu & Zuazua leave open which equilibria are reached. So "we are not aware of an analysis of [where composition ends on the exact empirical field]" is too strong for two-field compositions. It also sits awkwardly next to the paragraph above it.

2. Where the reviewer overreaches. The finding says Liu & Zuazua "cover where two-condition compositions end", and the report says "A two-condition composition is such a mixture". That is not true of the composition this paragraph defines. For the Liu et al. (2022) conjunction of K = 2 conditions with w > 0, eq. (11) (l. 302-308) gives (1+w)(v_c1+v_c2)/2 − w v_unc. That combines three fields: two conditionals and the unconditional. Theorem 5.3 likewise uses (1+w)v_φ − w v_unc with v_φ an average of two conditional fields (App. C.6, l. 2504). An average of exact fields is not the field of one mixed prior (l. 86-87), so this cannot be reduced to two laws. It lies outside Liu & Zuazua's two-law Theorem 2.5.

If "composition" is read narrowly as the conjunction with w > 0, the sentence is accurate. If it is read as the paragraph's wider list (Skreta's AND/OR, Miglior's velocity composition, constant-weight mixtures), the two-field cases are covered by Liu & Zuazua and the sentence overclaims.

The reviewer's statement of what is new is correct and matches the paper's own l. 947: three-or-more-field signed combinations such as the w > 0 conjunction, and the decision of which ties carry positive mass (Thms. 5.3 and 5.4, Prop. 5.5, Cor. C.15).

This is a minor wording and precedence issue, not an error in the mathematics. ICML reviewers do flag an unqualified "not aware of an analysis" sentence placed right next to a cited closely related analysis, so qualifying it is worthwhile.

**Minimal fix.** Rewrite the last sentence of the App. A.2 "Composition" paragraph, in both main_conf.tex l. 669 and main.tex l. 688. Keep "These works ask whether composition samples the intended law. We ask where it ends on the exact empirical field." Replace the rest with: "For two fields with constant weights, such as a weighted average of two conditional fields, guidance or a negative prompt by substitution, Theorem 2.5 of Liu & Zuazua (2026) shows that every trajectory converges to a nearest-support equilibrium, possibly a tie, and leaves open which equilibria are reached. We are not aware of an analysis of combinations of three or more fields, such as the conjunction (11) with w > 0, or of which ties carry positive probability." Do not adopt the reviewer's wording that Liu & Zuazua cover "two-condition compositions": the two-condition conjunction with w > 0 uses three fields and is not covered.


## domain W3 (minor)

**Finding.** The introduction addresses the results to designers of guidance and composition rules and presents the conjunction threshold wc ≈ 4e−2B as a statement about guidance and composition. The sign rule holds only with strictly positive priors on a common support, which the paper says has no measured deployed instance. Under hard conditioning the conclusion inverts: a two-field average blends, and with shared labels the conjunction charges ties at every w ≥ 0 without a subtracted field (Thm. B.7). The facts are in the paper, but the framing sentences come before them and do not carry them, so a designer could misread the sign rule as a design principle.

**Verdict:** partly_confirmed (high).

**Textual check.** The quoted sentences are in the submission. The finding's claim that they come before the caveats holds for one of them only.

(a) The audience sentence, review lines 037-039: "The results are addressed to theorists of memorisation and to designers of guidance and composition rules." It carries no regime qualifier.

(b) The "What the answer changes" paragraph, lines 099-109 continuing at 135-141, matching main_conf.tex lines 456-466:
- Memorisation item: "as t → 1 the support of the regression target is fixed by the number and signs of the combined fields, so label noise, label averaging, guidance with w ∈ [−1, 0) and bounded nonnegative schedules leave it on the training set".
- Guidance item: "For guidance and composition: a conjunction of two conditions that favour different examples at a tie blends them above wc ≈ 4e−2B, exponentially small in each condition's confidence, and fixed-step samplers are not a reliable mitigation".
Neither item says "with positive priors" or "h > 0".

Where the finding's framing is wrong:
- The audience sentence is the only framing line that comes before the caveats. The abstract already states the regime and the hard-conditioning result, at lines 016-018 ("whose priors are strictly positive on a common finite support") and 043-046 ("Under hard conditioning, the training regime of classifier-free guidance, a two-field average already blends, and for labels shared by many examples only local results hold").
- The paragraph right after the audience sentence carries every caveat the finding asks for:
  - 041-045: "When every combined field has a positive prior..."
  - 078-081: "we know of no deployed pipeline ... so the log-odds B that set our thresholds have no measured deployed value".
  - 083-086: "It is not the regime of classifier-free guidance trained with condition dropout on shared class or text labels, and our results do not say that such guidance only reweights".
  - 088-092: "under hard conditioning (h = 0) a fixed average of two fields already blends, and with shared labels the conjunction charges a tie for every w ≥ 0 (Section 5.5). As h → 0 the positive-prior threshold tends to zero."
- The "What the answer changes" paragraph comes after the regime paragraph and the Contributions list, not before them.
- Contribution 1 (096-097) opens "With positive priors".
- The same points recur in Section 5.1 (lines 236-240: "under hard conditioning an average of two fields already blends without composition ... (Theorem B.5)"), Section 5.5 (312-317: "Under hard conditioning on class labels the threshold disappears ... (Theorem B.7(c))"), Table 1's hard columns (115-128), Limitations and the Conclusion (435-437).

What survives textually: the audience sentence and both items of the "What the answer changes" paragraph lack an inline regime qualifier.

**Substantive check.** Partly right on the merits.

What is correct:
- The sign rule fails under hard conditioning, i.e. blending without three fields and without a subtracted field. Eq. (5) has two hard fields sending every source to their weighted average. Theorem B.7(c) (lines 1621-1624) gives positive probability at a two-class tie "for every w ≥ 0", including w = 0, which has no subtracted field.
- B > 0 is defined only in the positive-prior regime, and the paper says it has no deployed value.
- The memorisation item lists "label averaging" as keeping the support on the training set. Taken unqualified, that contradicts eq. (5) and Table 1's hard identifying-label column ("label averaging: the weighted average of the atoms, every source"). This is the most concrete missing qualifier, although the finding does not single it out.

Where the reviewer overreaches:
1. The guidance item's claim does not invert under hard conditioning; it degenerates. As h → 0, B = u0ℓ/h² → ∞, so wc = 1/sinh²B → 0, and the paper says so (091-092, 312-313). Hard conditioning gives a blend at every w ≥ 0 (Thm. B.5 globally at identifying labels; Thm. B.7(c) locally for shared labels), which is the "blends above wc" statement with wc = 0. A designer who takes "a conjunction of conflicting conditions blends at small weight" from that item is not misled. The hard-regime results make it hold a fortiori.
2. The guidance item does not state the sign rule. Where the sign rule appears for that audience, in Contribution 1, it is qualified "With positive priors". So the scenario "a designer misreads the sign rule as a design principle" rests on the memorisation item and on context, not on the guidance item.
3. "Without a subtracted field" is loose. For w > 0 the conjunction does subtract v_unc. The accurate statement is that subtraction is not needed: w = 0 already charges the tie.
4. Theorem B.7 is explicitly local: "no global result", and lines 1633-1634 say it does not classify the endpoint law. Calling B.5 and B.7 together "the operative results" for hard-conditioned composition must keep the word "local" for B.7.

On venue norms, naming designers as an audience is not an overclaim in itself, because the paper gives designer-relevant hard-regime results and states plainly that it says nothing about trained samplers. The remaining issue is a few missing words of regime scoping, and minor at most.

**Minimal fix.** Scope the "What the answer changes" paragraph to the regime in a few words. No restructuring is needed.
(1) Memorisation item: begin with "With positive priors, as t → 1 the support ..." or change "label averaging" to "label averaging at h > 0". This removes the clash with eq. (5) and Table 1's hard column.
(2) Guidance item: append "; under hard conditioning the threshold is zero: the conjunction blends at every w ≥ 0 (Thm. B.5; locally for shared labels, Thm. B.7)".
Optionally, extend the audience sentence (037-039) with "..., with exact answers in the positive-prior regime and partial ones under hard conditioning". Do not write that the hard-conditioning results "invert" the threshold or that blending happens "without a subtracted field" for w > 0. Keep "local" attached to B.7.


## domain W4 (minor)

**Finding.** The main text says standard velocity networks 'miss' the blend. Appendix F.2, read here as the triangle runs, reports that the same standard network leaves 0.16, 0.70 and 0.79 of its sources farther than 0.1 from every atom and from the centre at 2, 5 and 10 wc, and the data predictor 0.16 ± 0.16 at 2wc. So the learned composites do leave the training set, just not at the exact blend. This is absent from the main text and Table 2, and the introduction's 'standard velocity networks miss it' lacks the MLP, d ≤ 2 scope given elsewhere. 'Miss the blend' reads as 'stay on the atoms', the opposite of what the appendix shows. The contrast in off-atom mass between composite and non-composite arms, which may be the part of Proposition 5.5 that transfers, is not reported. Confidence 3: the referent is inferred from context.

**Verdict:** partly_confirmed (high).

**Textual check.** I confirmed the omission. The off-atom figures appear in one place only, App. F.2 p. 76, lines 4197-4199: "Nor do their other endpoints all lie at training atoms: at ε = 10−5 the standard network leaves 0.16, 0.70 and 0.79 of its sources at 2, 5 and 10 wc farther than 0.1 from every atom and from the centre, and the data-predicting network 0.16 ± 0.16 at 2wc." The reviewer read this as the triangle runs, and that is right. Lines 4185-4187 say theory_basin_map.py counts "those farther than 0.1 from every atom and from the centre, in the stored final states of the standard, the data-predicting and the distillation networks on the triangle (Section 7)". Two things make the referent unclear. "their" follows sentences about the two-atom velocity and data networks (lines 4193-4196). And the cross-reference "(Section 7)" points to a section that never reports this count. I searched both text files for 0.70, 0.79, "farther than 0.1" and "off-atom" and found these numbers nowhere else. They are not in §7 (lines 434-438, 397-406), Table 2 (lines 385-395), Tables 18 and 19, App. A.4 (lines 1196-1207), or the extended version, which repeats the same F.2 sentence (suppl. line 4503). Table 2 counts only the targets: the centre is 0.000 ± 0.000 for velocity, and the edge midpoints are "≤ 3/2048". The sources' other endpoints are not reported. The scope point also holds. Intro lines 137-139 say "the exact blend needs a Lipschitz constant of order ε−2 and standard velocity networks miss it", with no MLP or d ≤ 2 qualifier, and so does §7 line 434. The scope is given elsewhere, though: contribution 4 on the same page (lines 95-97, "Standard velocity MLPs in d ≤ 2 miss the blend"), §8 (lines 424-425, "two MLP types, three to five seeds and d ≤ 2") and the abstract's "Our trained velocity networks". The main text also partly covers the substance. §6 lines 397-398 say a regular learned field has "an atomless endpoint law ... no mass at a training example or at a blend". Lines 137 and 402-403 say "the atom-versus-blend dichotomy does not transfer".

**Substantive check.** The reviewer reads the numbers correctly, and the core point stands. "Miss the blend" is literally true (Table 2 / Table 18 triangle velocity row: 0.000 at the centre at every w; edge midpoints ≤ 3/2048). But it leaves out that at 5wc and 10wc most of the standard network's sources end far from every atom and from the centre (0.70 and 0.79). These sources are also not within 0.05 of an edge midpoint. For comparison, the exact field sends 0.673+0.306 ≈ 0.98 of sources to blends at 5wc. So the learned composite leaves the training set (δ = 0.1, at ε = 1e-5) at a rate similar to the exact field's blend mass, just at the wrong points. That bears directly on the paper's question and on contribution 4, so leaving it in an appendix paragraph is a fair minor criticism. Three parts of the finding are overstated. (i) "the opposite of what the appendix shows" holds only at 5wc and 10wc. At 2wc about 0.84 of the standard network's sources do end within 0.1 of an atom (the centre gets 0). The paper never says the learned composites stay on the atoms: §6 says the learned law is atomless, and the intro says the dichotomy does not transfer. So this is an omission, not a contradiction. (ii) The idea that the composite vs. non-composite contrast "may be the part of Proposition 5.5 that transfers" is unsupported. Prop 5.5 is about exact-field blends at a two-atom tie. The paper's own data point against a clean contrast. The bottleneck network's single-label guidance, a non-composite arm, leaves only 0.14-0.64 within 0.05 of an atom at 2wc(B_Q), and at 10wc(B_Q) two seeds end at neither atoms nor midpoint (lines 4229-4233). Label-noise networks without composition leave 0.168/0.276 of CIFAR-10 samples off the training images (lines 399-402). The paper attributes such mass to learning error amplified by guidance, which is plausible. (iii) The non-composite triangle off-atom fractions the reviewer asks for (e.g. the w = 0 label-average column) are not in the paper and would need new counts from the stored states. That is a reasonable request, but not required for the main fix. One minor caveat: points 0.05-0.1 from an edge midpoint count as "off-atom", so a little of the 0.70/0.79 may sit near edge midpoints.

**Minimal fix.** (1) In §7 after "Standard velocity networks miss the blend at every guidance strength (Table 2)", add one clause: "nor do they stay on the atoms: on the triangle the standard network ends 0.16, 0.70 and 0.79 of its sources farther than 0.1 from every atom and from the centre at 2, 5 and 10 wc (Appendix F.2), points that are neither training examples nor the exact blends." If space allows, add a triangle row "off atoms and centre (δ = 0.1)" to Table 2 for the velocity and data/oracle columns, since the counts already exist. (2) Scope intro line 138-139 to "our standard velocity MLPs in d ≤ 2 miss it", matching contribution 4. (3) In App. F.2 line 4197, fix the referent: "On the triangle, the endpoints of the standard and data-predicting networks do not all lie at training atoms either: ...". Give the standard network's figures as mean ± s.d. like the data predictor's, and drop or retarget the "(Section 7)" cross-reference at line 4187. (4) Optional: report the off-atom fraction of the w = 0 label-average arm on the triangle for comparison. Do not present the composite vs. non-composite contrast as a transfer of Proposition 5.5 unless those numbers show one.


## domain W5 (minor)

**Finding.** The introduction cites Gu et al. 2025, Biroli & Mézard 2023, Gao & Li 2024 and Bertrand et al. 2025 for the statement that the exact flow returns training examples almost surely. Those works establish or argue memorisation by the empirical optimum, partly empirically or in a high-dimensional limit. The almost-sure statement for the flow from a Gaussian source is a theorem of Wan et al. (2025, Thm. 5.3), and for the score flow of Liu & Zuazua (2025, Thm. 3.7). The paper cites both elsewhere but not here.

**Verdict:** confirmed (high).

**Textual check.** The passage reads as the finding says. Manuscript §1, review lines 019-022: "For the empirical law of a fixed training set, the exact field is explicit and its flow returns training examples almost surely (Gu et al., 2025; Biroli & Mézard, 2023; Gao & Li, 2024; Bertrand et al., 2025)." The LaTeX is main_conf.tex l.270-271, cite keys {gu2023memorization, biroli2023diffusion, gao2024flow, bertrand2025closed}. The non-ICML branch at l.337-338 and main.tex have the same sentence, and the supplement's intro (line 020-022) is identical.

Wan et al. (2025, Thm. 5.3) is cited elsewhere but never at this sentence:
- main text §4, review lines 214-215: "(Theorem 4.2, cf. Wan et al., 2025, Theorem 5.3)";
- App. A.2, lines 937-939: "Wan et al. (2025, Theorem 5.3) prove for flow-matching ODEs from a Gaussian source, finite data included, that almost every trajectory converges and that the endpoint law is the data law";
- line 1034: the single-field null set "also follows from the known marginals of the flow (cf. Wan et al., 2025, Theorem 5.3)";
- Table 8 (App. C.1, lines 1832-1840).

Liu & Zuazua (2025, Thm. 3.7) appears only in the appendix (line 937 and Table 8, line 1839: "Almost every initial point gives a limit on the support"). The main-text "Convergence of the flow" paragraph (§2, lines 155-162) names neither. The paper's own Table 8, "Prior results and endpoint claims on finite data", lists Wan et al. and Liu & Zuazua (2025) for the almost-sure endpoint claim and does not list any of the four works cited in §1. App. A.2 (lines 900-901) places those four, correctly, under "That the empirical minimiser memorises is well established". So the paper itself attributes the almost-sure statement to Wan et al., but not where it sets its baseline in §1. The finding's statement that the paper "cites both elsewhere but not here" is accurate.

**Substantive check.** The criticism is correct on the merits.

The intro sentence makes two claims:
1. The exact field is explicit (closed form).
2. Its flow returns training examples almost surely.

The four cited works support claim 1 and the general fact that the empirical optimum memorises:
- Gu et al. give the closed-form empirical optimum for diffusion; their memorisation argument is largely empirical.
- Biroli & Mézard work in a large-d statistical-physics limit.
- Bertrand et al. use the closed-form FM field and study it empirically.
- Gao & Li derive the optimal FM velocity for discrete data under a Gaussian prior and argue that samples memorise. Of the four, they come closest to an analytic statement. I could not check (no web) whether they handle the exceptional null set rigorously, so "do not prove it" may be slightly strong for this one paper.

"Almost surely" is a precise measure-theoretic claim, and it is not trivial. The paper's own Example A.1 shows the exceptional set can be a hyperplane: on the bisector of two symmetric atoms the single-field flow ends at the midpoint. So "every initial point ends on an atom" is false, and the claim also needs a pathwise convergence step at the singular endpoint t→1, beyond marginal matching. That combination (a.e. convergence plus endpoint law equal to the data law, finite data included) is what Wan et al. Thm. 5.3 proves, as the paper itself records in App. A.2 and Table 8. Liu & Zuazua (2025, Thm. 3.7) is the score-flow analogue.

Attributing a theorem-level claim to the result that proves it is the norm at ICML, and Wan et al. is itself an ICML 2025 paper. The finding's hedged description ("establish or argue memorisation ..., partly empirically or in a high-dimensional limit") is fair, and the proposed fix only adds a citation, so it is correct whatever Gao & Li's exact level of rigour. Severity is minor: this is precision of attribution, and no result depends on it.

**Minimal fix.** In main_conf.tex l.270-271 (ICML branch), and the same sentence at l.337-338 and in main.tex, split the citation so the almost-sure claim goes to the theorem that proves it. For example: "For the empirical law of a fixed training set, the exact field is explicit and memorises \citep{gu2023memorization,biroli2023diffusion,gao2024flow,bertrand2025closed}: from a Gaussian source its flow returns training examples almost surely \citep[Theorem~5.3]{wan2025elucidating}." Optionally add "; for the score flow, \citealp[Theorem~3.7]{liu2025pde}" if the line budget allows. This costs about half a line and needs no other change, since both works are already in refs.bib and cited elsewhere.


## domain W6 (minor)

**Finding.** The paper calls guidance with w ∈ [−1, 0) 'negative guidance'. The negative-prompt literature it cites, such as the dynamic negative guidance of Koulischer et al. 2025, uses the term for steering away from a negative prompt. That is a different intervention, treated in §5.5 and Table 6, and unlike w ∈ [−1, 0) it can blend within an interval of scales. The clash invites readers to conflate the two.

**Verdict:** confirmed (high).

**Textual check.** The submission does call w ∈ [−1,0) "negative guidance" in three places. All three are in the appendix:
(i) Theorem 5.1(e) as restated in App. A.3, p. 20, review line 1057: "(e) (Negative guidance.) Let h > 0 and −1 ≤ w < 0, and merge coincident atoms. Then the guided field vw = (1 + w)vh⋆ − wvunc⋆ equals vΠ with Π = (1 + w)δp(h)(y) + |w|δpunc". The header appears again at review line 2067 (main_conf.tex l.1008; main.tex l.1027).
(ii) Figure 5(a), row label at review line 1217: "Negative guidance, w ∈ [−1,0) ... 0 (Thm 5.1(e))". This label comes from scripts/figures/make_signed_combinations_figure.py l.91. In the same panel it sits next to the rows "Negative prompt by substitution" (1221), "Prompt a, negative prompt b" (1223) and "Prompt a, milder negative a ... 0.316" (1227).
(iii) The glossary in Table 3, review line 758: "guidance with w ∈ [−1, 0) | guidance scale 1 + w below one, sometimes called weak or negative guidance: a convex combination of the conditional and the unconditional field" (main_conf.tex l.2222).
The paper also uses the same phrase in the negative-prompt sense. Table 6 caption, review lines 1156-1157: "Projected (Armandpour et al., 2023) and time- and state-dependent (Koulischer et al., 2025) negative guidance have no constant coefficients and are not covered". App. A.2, review line 933: "dynamic negative guidance (Koulischer et al., 2025)". So the clash exists inside the paper, not only against the literature. Table 6 (p. 21) and Figure 5 (p. 22) are on facing pages.
Two things soften the finding:
- The main text never uses the term for w ∈ [−1,0). It writes "guidance with w ∈ [−1, 0)" every time (review lines 102, 223, 459, 855, 859; Table 1 row at file line 146).
- Each use of the w-sense carries "w ∈ [−1,0)" or "−1 ≤ w < 0", and the glossary row at least defines the term.
Nothing, however, warns the reader that the negative-prompt methods are a different intervention. The finding's locations (p. 20, line 1057; Figure 5(a); Table 3 at line 758) are accurate.

**Substantive check.** The criticism is correct on the merits.
- In the paper's parametrisation v_w = (1+w)v_h − w v_unc, the range w ∈ [−1,0) gives coefficients (1+w) ≥ 0 and −w > 0 that sum to 1. That is a convex combination of the conditional and unconditional fields, which is exactly why Theorem 5.1 (positive mixtures) covers it. It moves toward the unconditional field. It does not push away from anything.
- In the cited literature, "negative guidance" means steering away from a negative prompt or concept: Koulischer et al. 2025, "Dynamic Negative Guidance", and Perp-Neg. In this parametrisation that is a guidance scale below zero (w < −1), or a subtracted negative-prompt field.
- The paper shows the two interventions behave differently. Per Table 6 (review line 1167) and Prop. C.8, a negative prompt on an unconditional base that favours a less than the positive prompt blends "for one bounded interval of sneg at each s, possibly empty". Thm 5.1(e) gives probability 0 for every w ∈ [−1,0). So reading the Figure 5(a) row "Negative guidance ... 0" as a result about negative prompting would be a substantive misreading. The risk of conflation is real.
- The finding has one small imprecision: Koulischer et al.'s dynamic guidance itself is explicitly not covered (Table 6 caption). What §5.5 and Table 6 treat is the constant-coefficient unconditional-base negative prompt, and it blends only when 0 < B(pneg) < B(ppos). This does not change the conclusion.
- On the proposed fix: "weak" already appears in the proofs ("weak limit", "weak solution", "converges weakly"), so "guidance scale below one" is the cleaner replacement. "Weak guidance" would still be acceptable.
Severity: minor (presentation and terminology). No mathematical result is affected.

**Minimal fix.** This is a renaming only. Apply it in both main_conf.tex and main.tex.
(1) Theorem 5.1(e) header: change "(Negative guidance.)" to "(Guidance scale below one.)". This is main_conf.tex l.1008 and main.tex l.1027, plus the proof-appendix restatement if it is generated separately.
(2) Figure 5(a) row label: in scripts/figures/make_signed_combinations_figure.py l.91, change r"Negative guidance, $w\in[-1,0)$" to r"Guidance, $w\in[-1,0)$". This matches the next row, "Guidance, $w\geq0$". Then regenerate fig_signed_combinations(.pdf/_iclr.pdf).
(3) Table 3 glossary row: change "sometimes called weak or negative guidance" to "sometimes called weak guidance; not the negative-prompt guidance of Section 5.5 and Table 6, which subtracts a third field". This is main_conf.tex l.2222 and main.tex l.2266.
Keep "negative guidance" only for the negative-prompt methods (Table 6 caption, App. A.2).


## perspective W1 (major)

**Finding.** The paper says that label noise, label averaging, guidance with w between -1 and 0, and bounded nonnegative schedules 'only reweight' the training atoms. It concludes that any reduction of copying seen in trained samplers comes from the fit, the finite cutoff or the discretisation, not from the limiting target. That holds only for an aggregate copy rate (the share of outputs that copy some record, which is 1 in the limit for every intervention in the class). It does not hold for the per-record exposure that membership-inference and extraction audits measure. By Theorem 4.2, at a record's own label the label-noise field returns that record with probability p_i^(h)(y_i) < 1, against 1 under hard conditioning, and it spreads exposure to neighbouring records. Appendix A.1 itself identifies p_i^(h)(y) as the one-query true-positive rate at zero false-positive rate of an exact-match membership test. The paper also treats guidance that concentrates the endpoint law on fewer records as risk-relevant (dual-use paragraph), so reweighting counts as risk-relevant when it concentrates and as risk-neutral when it spreads.

**Verdict:** confirmed (high).

**Textual check.** The quotes and locations are accurate. (a) Section 1, p.2, l.099-106 (main_conf.tex l.456-460, \ificlr branch): label noise, label averaging, guidance with w in [-1,0) and bounded nonnegative schedules "leave it on the training set, and a reduction of copying they bring in a trained sampler comes from the fit, the finite cutoff or the discretisation, which we do not separate." No metric is named. (b) Impact Statement, p.9, l.467-471 (tex l.2069-2072): "Randomising the conditioning reduces copying in trained models (Somepalli et al., 2023a), and so does withholding guidance early (Jain et al., 2025) ... our result says only that such a reduction does not come from the limiting regression target the network is fitted to." (c) A.1, p.16, l.856-860 says the same thing ("The exact-field result says that such a reduction does not come from the limiting regression target"). The next bullet, l.864-868, says that "p_i^(h)(y) is the true-positive rate, at zero false-positive rate, of a one-query membership test by an adversary who holds a_i and tests for an exact match". The paper therefore defines per-record exposure as the label weight but never ties it to the reduction claim. (d) The dual-use passage, l.478-484, reads: "stronger guidance concentrates the endpoint law on fewer records (Figure 1(a,b)) ... consistent with reports that guidance raises memorisation". Figure 1(a,b) shows 79%/11%/11% becoming 99.6%/0.2%/0.2%, which is a pure reweighting. That only fits "raises memorisation" if memorisation is read per record. (e) The n_eff values the seat cites are in the paper: Table 10 (3.5-101.5) and Table 11 (2.6 at h=4, 16.4, 74.9), l.3816-3832. Not handled elsewhere: I checked Section 8 ("'Only reweight' concerns the limit t↑1", which is about the cutoff, not the metric), Section 9, A.2 l.958-962, A.4 l.1179-1182 and the supplementary build; none names the metric. One thing to note: main_conf.tex l.349-361 already has the exact distinction ("An intervention can reduce the probability of returning a particular training record even if the sampler still returns some training record with probability one"). But it sits in the \else branch of \ificlr (l.266/333/419), which the ICML build leaves out. The sentence is absent from manuscript.txt and from supplementary_extended_version.txt.

**Substantive check.** I worked the step. Theorem 4.2(a) gives p_1(.|y) = sum_i p_i(y) δ_{a_i}, and the proof of 4.2(b) (l.1701-1703) gives the Gaussian weights p_i(y) = exp(-|y-y_i|^2/2h^2) / sum_j exp(-|y-y_j|^2/2h^2). At a record's own label, p_i(y_i) = 1/(1 + sum_{j≠i} exp(-|y_i-y_j|^2/2h^2)), which is strictly below 1 for any h>0 and N≥2, and p_j(y_i) > 0 for every j≠i. Under hard conditioning, Fact 4.1(b) sends every source to a_i at y_i. So the share of outputs that copy some training record is 1 under both targets, and the paper's attribution is valid for that aggregate metric. That is also what the cited study (Somepalli et al.) uses: SSCD similarity to the nearest training image. But the own-record exact-match rate, which A.1 itself calls the membership TPR at zero FPR, falls from 1 to p_i(y_i) at the level of the target, and neighbouring records gain exposure they did not have at that query. A per-record reduction in a trained sampler can therefore come partly from the limiting target, so the unqualified sentences in Section 1, A.1 and the Impact Statement are too strong. The same holds, with weights that are not identified, for label averaging, guidance with w in [-1,0) and schedules (Thm 5.1/5.2 fix the support, not the weights; A.1 l.869-870 says the weights have no closed form). The dual-use asymmetry is real. Concentration under guidance is offered as "consistent with" more memorisation, which only makes sense per record, while spreading is ruled out as a target effect, which only makes sense in aggregate. The paper does hedge the concentration side ("they do not single out the exact field"), but the two sentences still use different metrics. One refinement the seat misses: p_i(y_i) < 1 holds at the record's own label, not for the worst query. For y = y_i + t·n with n·(y_j - y_i) < 0 for all j≠i, log(p_j/p_i) = (2t n·(y_j - y_i) - |y_i - y_j|^2)/2h^2 → -∞. So for a record whose label is an extreme point of the label hull, sup_y p_i(y) = 1, and an adversary who can choose arbitrary queries is not limited by label noise. The revision should state per-record exposure at the record's own label (or at the queries actually used), not as a bound that holds for every query. This narrows the seat's phrase "label noise lowers per-record membership exposure" but does not overturn the finding. Severity: the defect is real, but the fix is a few sentences, and "no guarantee against replication" stays correct. I would call it moderate rather than major, but it stands.

**Minimal fix.** Text only, in four places in main_conf.tex. (1) Section 1, l.456-460: replace "a reduction of copying they bring in a trained sampler comes from the fit, the finite cutoff or the discretisation" with "the share of outputs that copy some training record stays one, so a reduction of that share in a trained sampler comes from the fit, the finite cutoff or the discretisation; which record is returned, and how often, is set by the endpoint weights, which these interventions do change (under label noise p_i^(h)(y_i) < 1 at a record's own label, against 1 under hard conditioning)". This is the ICML version of the sentence already in the \else branch at l.360-361; port that sentence. (2) Impact Statement, l.2071-2072, and A.1, l.497-498: change "such a reduction does not come from the limiting regression target" to "a reduction in the share of outputs that copy some training record does not come from the limiting regression target; a reduction in how often a given record is returned can, through the weights p_i^(h)(y) (not identified for the other interventions)". (3) In the A.1 membership bullet, add one clause: "n_eff = 1/sum_i (p_i^(h))^2 in Tables 10-11 (2.6 at h=4 on CIFAR-10) summarises how concentrated this exposure is at a query; it is stated at the query used, and need not hold when an adversary chooses the query freely". (4) Dual-use, l.2076: after "concentrates the endpoint law on fewer records", add "which raises the per-record exposure of the favoured record, just as label noise and w in [-1,0) spread it; neither changes the share of outputs that copy some record". No new theorem or experiment is needed.


## perspective W2 (minor)

**Finding.** The Impact Statement says a data holder needs the query, the bandwidth and the training labels to rank the records, 'and so would an adversary'. Appendix A.1 adds that the data holder 'alone has them' and that a black-box auditor cannot use the ranking. Read with security conventions this is an obscurity argument, and it does not hold inside the paper's own model. (i) In the identifying-label regime the label is record content (the top half of the image on CIFAR-10), so an adversary targeting a record holds its label. (ii) The exact-match membership test of A.1 needs only the candidate record and sampling access. (iii) Endpoint frequencies can be estimated by repeated sampling (generate-and-filter), with no closed form. (iv) The one-query rate p becomes 1-(1-p)^Q after Q queries.

**Verdict:** partly_confirmed (high).

**Textual check.** The quotes are accurate. Impact Statement, review lines 472-476 (main_conf.tex 2072-2074): "Under label noise, which record the exact field returns, and with which probability p_i^(h)(y), follow from the query, the bandwidth and the training labels; a data holder needs all three to rank the records, and so would an adversary. We have not shown that this holds for trained image models". The statement says nothing else about what an adversary can do. Appendix A.1, lines 864-871 (main_conf.tex 503-513): "so the data holder, who alone has them, can rank the records the exact field returns for any label. In privacy terms, p_i^(h)(y) is the true-positive rate, at zero false-positive rate, of a one-query membership test by an adversary who holds a_i and tests for an exact match ... neither ranking transfers to our trained image networks; an external auditor with black-box access cannot use it."

What the paper already covers:
- Point (ii) comes from the paper itself. A.1 already sets the data holder's closed-form ranking beside a test that needs only a_i and a query, so A.1 partly separates the two. The Impact Statement does not.
- Repeated queries appear only for endpoint noise ("averaged away by repeated queries", Impact Statement; "M repeated queries recover ... rho sqrt(d/M)", A.1 line 862). No sentence gives the Q-query membership or extraction rate.
- No sentence says that endpoint frequencies can be estimated by sampling.
- The Section 1 passage "A data holder, who alone can evaluate the exact field ..." (main_conf.tex 356) sits in the non-ICML \else branch and is not in the submission.

Point (i) is accurate as fact: the CIFAR-10 label "is its top half (k = 1536)" (line 3771, also line 052).

**Substantive check.** I worked the model through myself. By Theorem 4.2 the endpoint law at query y is sum_i p_i^(h)(y) delta_{a_i}, with p_i^(h)(y) = K_h(y - y^i) / sum_j K_h(y - y^j).

What holds:
- Computing p_i^(h)(y) in closed form for every i needs y, h and all the labels. Read literally about the closed form, the sentences are true.
- Exposure needs none of h or the other labels. Take an adversary with sampling access to the exact field, which A.1's own membership-test reading assumes, who holds a_i. One query detects a_i with probability p_i(y) at zero false-positive rate. With Q independent sources at the same y the rate is 1 - (1 - p_i(y))^Q; across varied queries it is 1 - prod_q (1 - p_i(y_q)). Point (iv) is correct.
- Under the exact field every sample is a training record, so repeated sampling at y gives an empirical ranking, and the records themselves, with no closed form. Point (iii) is correct.
- So "would need all three to rank ... and so would an adversary" holds only for computing the ranking in closed form. Read in the Impact Statement without that qualifier, it implies a knowledge barrier that does not exist within the paper's own idealised model. This core of the finding stands.

Where the finding overreaches:
- Point (i): holding y_i does not give the ranking, which needs all the labels. So "who alone has them" stays literally true of the full label set. What y_i does give is a targeted extraction: query at y_i and get a_i with probability p_i(y_i), close to 1 for small h. That is a real point, but it is about extraction, not ranking (it overlaps the seat's W3).
- The black-box auditor sentence is literally about the closed-form ranking and is correct as written.
- The proposed fix says auditors "can estimate the same frequencies empirically". That is right only if the deployed sampler is the exact field. For a trained network, sampling estimates that network's own endpoint law, which the paper says does not follow the reference.

Overall: correct and worth fixing in the Impact Statement, weaker for A.1, and minor.

**Minimal fix.** Three text edits:

1. Impact Statement (main_conf.tex 2073-2074). Replace "a data holder needs all three to rank the records, and so would an adversary" with: "computing this ranking in closed form needs all three, but exploiting it does not: with sampling access to the exact field, an adversary who holds a record (with identifying labels, even only its label) obtains it with probability p_i^(h)(y) per query and 1-(1-p_i^(h)(y))^Q after Q independent queries, and repeated sampling estimates the endpoint frequencies without h or the other labels."

2. Appendix A.1 (main_conf.tex 505-507):
   - Change "who alone has them" to "who holds all of them". Add that with identifying labels each record's label is part of the record.
   - After "one-query membership test", add "(1-(1-p_i^(h)(y))^Q after Q independent queries)".

3. Appendix A.1 (main_conf.tex 512-513). End the auditor sentence: "an external auditor with black-box access cannot compute it, but can estimate the sampler's own endpoint frequencies by repeated sampling; for a trained network these are not the p_i^(h)(y)."

No new result is needed.


## perspective W3 (minor)

**Finding.** The main text states no threat model: the access, knowledge and goal of the data holder, adversary and auditor are never specified. The Impact Statement counts blends among the outcomes that give no guarantee against replication, and calls fixed-step sampling 'not a reliable mitigation', which presupposes that a blend is a harm. Only Appendix A.1 says that whether a blend leaks depends on the criterion. The natural threat model for the identifying-label regime is not named: an adversary who knows part of a record (its label, here half an image) and lets the sampler complete it, as in inpainting-based reconstruction.

**Verdict:** partly_confirmed (high).

**Textual check.** The core omission is real, but the finding understates what the submission already says.

CONFIRMED.
(1) Sections 1–9 contain no adversary, data holder, auditor or membership language. A grep for adversar/threat/auditor/data holder/membership/reconstruct finds nothing in the main text outside the Impact Statement. The paper frames itself as a question "about the regression target, not about a trained model" (l. 029–032), "addressed to theorists of memorisation and to designers of guidance and composition rules" (l. 037–039). The membership-test paragraph in the main_conf.tex intro ("Two groups need the answer ... A data holder ... adversary who holds the record") sits in the \else branch (main_conf.tex l. 333–419) and is not in the ICML build.
(2) The Impact Statement treats blends as a harm without the qualifier. It puts them inside "the answer they give for sensitive data is negative": "the blends reached by signed combinations of three or more fields ... are combinations of training records" (l. 457, 463–466). It also calls the composition thresholds "This risk" (l. 485–489) and says "Fixed-step sampling is not a reliable mitigation" (l. 490–491). The qualifier "Whether a blend leaks depends on the criterion" appears only in App. A.1 (l. 885–891): the Carlini ratio test flags a midpoint "as a copy of both records or of neither", and aj = 2z − ai is recovered by "an adversary who holds ai and knows the pairing".
(3) The partial-record (inpainting) reconstruction reading appears nowhere. The only privacy reading of p_i^(h)(y) is in A.1 (l. 864–871): a one-query membership test by an adversary who already holds the whole record ai.

OVERSTATED.
(a) The Impact Statement does state a leak criterion: "a record leaks when a sampler returns it, a copy, or a point from which it can be reconstructed" (l. 454–456). So fix (b) is half present. What is missing is the sentence saying how a blend fares under that criterion.
(b) The adversary's knowledge is partly specified: "follow from the query, the bandwidth and the training labels; a data holder needs all three to rank the records, and so would an adversary" (l. 472–476).
(c) A.1 names the black-box auditor (l. 871) and two idealised adversaries (l. 867, 890).
So the claim that access, knowledge and goal are "never specified" is too strong. Access (white-box field vs. sampling, control over conditions and w) is indeed never stated. The supplementary extended version adds nothing here: same passages at l. 719–721, 1207–1219, 1238–1242.

**Substantive check.** Venue norms. ICML requires an Impact Statement, not a threat model. The paper says it is "neither an attack nor a defence" (l. 456), so a security-style threat model in Sections 1–8 is not expected, and that part of the finding reflects the reviewer's field. However, the Impact Statement makes privacy claims of its own ("answer ... for sensitive data is negative", "risk", "mitigation"). An undefined harm status then makes those claims under-specified, so the coherence point stands. It is minor rather than a gap in rigour, because under the stated leak criterion's reconstruction clause a midpoint does leak to an adversary holding one record (A.1 l. 890). The Impact Statement is therefore consistent with its own definition, but it does not say for whom.

Point (c) checked on the merits. Theorem 4.2 / l. 212–216 give p1^(h)(·|y) = Σ_i p_i^(h)(y) δ_{ai}, with p_i^(h)(y) = K_h(y − y^i)/Σ_j K_h(y − y^j). In the CIFAR-10 setup the record is ai ∈ R^3072 and its label y^i is the top half, k = 1536 (App. F.1, l. 3770–3771). An adversary holding y^i who queries the exact field at y = y^i receives the full ai, and so its unseen bottom half, with probability p_i^(h)(y^i). So p_i^(h)(y^i) is exactly the one-query success probability of an idealised inpainting reconstruction. This reading is correct and absent from the submission. It is also relevant because, under this reading, the attacker needs only the label and sampling access, not h or the other labels, which weakens the "and so would an adversary" sentence (l. 474–476).

One caveat on the reviewer's wording. "The identifying-label regime is the partial-record reconstruction setting" overgeneralises. Assumption 1(iii) only requires y^i ≠ y^j, and identifying labels need not be record content (an ID, for example). The reading holds when the label is part of the record, as in the inpainting experiment.

**Minimal fix.** Add two sentences to the Impact Statement and revise one clause. Nothing needs to change in Sections 1–8.

(i) After the leak definition (l. 454–456), add: "We consider an idealised party with sampling access to the exact field at queries (and, for compositions, conditions and guidance weights) of its choice, who may hold the label of a record or a whole record."

(ii) Change the blend clause (l. 463–466) to: "... are combinations of training records; whether such a blend leaks depends on the criterion: an exact midpoint is a copy of both records or of neither under the ratio test of Carlini et al. (2023), and gives aj = 2z − ai to a party holding ai (Appendix A.1)." Read "This risk" (l. 487) and "mitigation" (l. 491) against that qualifier.

(iii) Add: "When the label is part of the record, as in our CIFAR-10 inpainting (top half), p_i^(h)(y^i) is the one-query success probability of an idealised reconstruction of the rest of record i from its label." Optionally qualify "and so would an adversary" (l. 474–476): computing the ranking needs h and all the labels, but this reconstruction needs only the label and sampling access. Do not describe the general identifying-label regime as the partial-record setting.


## perspective W4 (minor)

**Finding.** 'Trained label-noise networks leave the CIFAR-10 training images' (0.168 at h=4, 0.276 at h=6) names the complement of the relative Yoon et al. (2023) memorisation test: a sample counts as off-support unless its nearest training image is at most a third as far as the second nearest. That test depends on the second-nearest distance, so a near copy in a dense neighbourhood can fail it. The paper's own SSCD check finds 0.715 and 0.752 of these samples are perceptual copies (0.560 and 0.571 at the 99% null quantile). By my arithmetic from the reported shares, only about 5-7% of all samples (7-12% at the stricter threshold) are both off-support and not copies. No control runs the same pipeline on the exact field or on held-out non-member images.

**Verdict:** partly_confirmed (high).

**Textual check.** The finding quotes the submission correctly, but it leaves out that the submission already discloses the copy shares.

What the submission says, without qualification:
- Section 1, lines 139-141: "trained label-noise networks leave the CIFAR-10 training images where the exact field does not (Section 7)". Same sentence in main_conf.tex line 465.
- Appendix A.1, lines 850-852: "Our trained image networks do not reach it: their samples do not follow the label-noise reference, and a sizeable fraction ends off the training images (Section 7)".
- Neither passage mentions the copy check.

The test behind the numbers: F.1, lines 3778-3779, "A sample is off-support unless its nearest training image is at most 1/3 as far as the second nearest, the criterion of Yoon et al. (2023)." The reviewer describes this correctly.

Where the submission already qualifies the claim:
- Section 7, lines 400-404: "they leave 0.168 (h = 4) and 0.276 (h = 6) of the samples off the training images, where the exact field ends on an image. Most are still SSCD copies of one image (0.715 and 0.752 at cosine 0.5)".
- Table 9 caption, lines 3803-3804: "the copy-detection check in the text finds that most off-support samples are still feature-space copies of one training image".
- F.1, line 3795: "Pixel distance can call a sample new that a perceptual test would call a copy." Line 3800 gives copy shares of 0.560 and 0.571 at the 99% quantile (0.608).
- A.4, lines 1179-1180: "These fractions and the copy shares of Section 7 combine learned-field, truncation and discretisation effects and do not identify a limiting support".

So the copy finding is the paper's own and appears in Section 7. The finding is right only that the summary sentences in Section 1 and A.1 omit it.

Also missing from the submission, as the finding says:
- the joint share (off-support and not a copy);
- any interval on the copy shares (F.1, lines 3800-3801 defers them: "The supplementary material gives the intervals and the threshold sweep");
- any run of the exact field through the same RK4 and 1e-4 cutoff;
- any test-image control for the pixel-ratio test. The held-out null exists only for the SSCD threshold.

**Substantive check.** Each part of the criticism, checked on the merits:

1. The Yoon test is relative: correct. The 1/3 test depends on the distance to the second-nearest image. For a perturbed copy at distance δ from its image a1, with a second image at distance D, the ratio is roughly δ/(D±δ). If a1 has a close neighbour (small D), even a slightly perturbed copy fails the test and is called off-support.

2. Arithmetic: correct.
- At cosine 0.5: 0.168 × (1−0.715) = 0.048 and 0.276 × (1−0.752) = 0.068, so about 5-7%.
- At 0.608: 0.168 × 0.440 = 0.074 and 0.276 × 0.429 = 0.118, so 7-12%.
- The supplement's Wilson intervals imply about 387 and 630 off-support samples out of 2304 per bandwidth. That gives rough joint intervals of [0.040, 0.057] at h=4 and [0.059, 0.080] at h=6.

3. The overstatement is softer than the finding suggests. The paper means "on the training images" literally: the exact field ends exactly on an image. A trained regular network has no atom at all (Prop. D.1), so every trained sample is literally off the images, and the 1/3 test only counts the clear departures. The Section 1 contrast with the exact field is therefore true in the paper's own sense. The fault is that "leave the training images" invites a novelty reading, and the paper's own SSCD data contradict that reading for most of these samples. This matters most in A.1, which is the part written for practitioners and includes the replication bullet. Section 7 does qualify it, but a reader who stops at the summary does not see that.

4. The two proposed controls are of limited value.
- Exact field through the same pipeline: at ε=1e-4 the exact field lands within about 1e-4·|x0−a| of an image, far below typical CIFAR nearest-neighbour gaps, so its false-novelty rate is near zero by Theorem 4.2(c). The exact-field fixed-step checks in A.4 / Table 13 point the same way. Its only use is to separate truncation and discretisation from learned-field error, which A.4 says the paper does not do. That is optional.
- Test images under the 1/3 test: this measures how the test treats non-members (whether truly new images get flagged as copies). The worry is the opposite case, near-copies called new. A perturbed-member control would address that, and the reviewer did not propose one. The supplement's SSCD calibration on 10000 test images already provides a non-member null for the copy check.

5. Venue norms: a summary sentence qualified only in a later section is common. Here, though, "leave the training images" against "most are still copies" is a real contrast, and the fix is a few words.

**Minimal fix.** 1. Reword the two summary sentences.
   - Section 1, lines 139-141, for example: "while trained label-noise networks put 0.17-0.28 of their CIFAR-10 samples outside the nearest-neighbour memorisation test of Yoon et al. (2023), where the exact field ends on an image; most of these are still perceptual copies (Section 7)".
   - Appendix A.1, lines 850-852, for example: "a sizeable fraction fails a nearest-neighbour memorisation test, although most of those remain SSCD copies of one training image (Section 7)".
2. In Section 7, lines 400-404, add the joint share with an interval, computed from the stored per-sample data. By the reported shares this is about 0.048 [~0.040, 0.057] at h=4 and 0.068 [~0.059, 0.080] at h=6 at cosine 0.5, and about 0.074 and 0.118 at the 99% quantile.
3. Move the Wilson intervals for the copy shares from the supplement into the submission's F.1.
4. In F.1, add one clause saying the 1/3 test is relative, so a lightly perturbed copy of an image with a close neighbour can count as off-support.
5. Optional: run the exact field through the same RK4 and 1e-4 cutoff, to separate truncation and discretisation from learned-field error. The test-image control for the pixel test is not needed.


## perspective W5 (minor)

**Finding.** Section 7 reports that 0.170 of the off-support samples are nearer in SSCD space to a pair average than to either image, 'falling to 0.082 and 0.077 at the 99% quantile of a held-out null (Appendix F.1)'. The submission's Appendix F.1 omits the cosine floor, the 0.082 and 0.077 values and the intervals, and defers them to the supplementary material. The held-out null calibrates the copy threshold, not the nearer-to-average comparison, so the phrasing implies a calibration the statistic does not have. The pixel analysis (Table 9) finds almost no sample near a pair midpoint. The text neither reconciles the two instruments nor says what the 0.170 implies, and privacy readers will read it as two-record composites.

**Verdict:** confirmed (high).

**Textual check.** The finding holds. In Section 7 (right column, manuscript.txt 611-616, review lines 403-406; main_conf.tex 1779-1781) the text reads: "Most are still SSCD copies of one image (0.715 and 0.752 at cosine 0.5), and 0.170 are nearer in feature space to a pair average than to either image, falling to 0.082 and 0.077 at the 99% quantile of a held-out null (Appendix F.1)." The submission's Appendix F.1 copy-detection paragraph (lines 3795-3801; main_conf.tex 5561-5568) says only: "about one in six (0.170) is nearer in feature space to a pair's pixel average than to either image. At the 99% quantile, 0.608, the copy shares are 0.560 and 0.571. The supplementary material gives the intervals and the threshold sweep." Five problems follow.
(a) The cosine floor is never stated. Without it, a plain nearer-than comparison cannot "fall" when a threshold rises, so the statistic as written in the submission is ill-defined.
(b) The pair is not identified. It is "a pair's", while the supplement means the pair whose pixel segment is nearest.
(c) The numbers 0.082 and 0.077 do not appear anywhere in the submission's F.1, so the Section 7 pointer to "Appendix F.1" leads nowhere inside the submission.
(d) The submission gives no interval and no on-support contrast for this statistic.
(e) The submission never says what the 0.170 implies, and never squares it with Table 9 (lines 3803-3809: "not near equal-weight pair midpoints"; pair midpoint 0.000 at ratio 1/3, 0.007-0.029 at 1/2) or with the A.4 summary (lines 1179-1182: "at most 0.005 of the off-support samples lie near a pair midpoint").
The statistic appears nowhere else in the conference build: a grep for SSCD and "feature space" finds only these passages, and the Section 1 sentence that mentions it sits in an \if...\fi block that the build leaves out. The supplement (lines 3923-3936) confirms the definition: "nearer in feature space to the pair's pixel average than to either endpoint, with cosine to it above 0.5". It also confirms that the held-out null is "their largest cosine to a network's 2000 training images" (3931-3933), which is the copy statistic, not the pair-average comparison.

**Substantive check.** The criticism is correct on the merits.
1. Wrong null. The null quantile 0.608 is the 99% quantile of a non-member's largest cosine to any of 2000 training images. Using it as a floor on the cosine to one constructed target (a pixel average) gives no false-positive rate for the event "nearer to the average than to either endpoint and above the floor". Pixel averages are not training images, and nothing shows that non-members rarely meet this event. So "at the 99% quantile of a held-out null" states the threshold value correctly but suggests a 1% calibration that this statistic does not have.
2. A non-member baseline is the right control. In pixel space, |s-m|^2 = (|s-a|^2+|s-b|^2)/2 - |a-b|^2/4. A point s is therefore nearer the midpoint m than the endpoint a whenever |s-b|^2 - |s-a|^2 < |a-b|^2/2. Any sample roughly equidistant from two distinct images meets this, member or not, and picking the nearest-segment pair out of 32 neighbours makes it more likely still. SSCD is nonlinear, so the identity does not carry over exactly, but the concern does. The supplement itself notes that a pixel average embeds as a copy of its nearer endpoint for 97% of pairs, so "blurred sample near blurred average" is a live alternative explanation. The on-support contrast in the supplement (at most 0.001) is trivial, because exact copies are nearest to themselves, and it is not a non-member null.
3. One overstatement in the seat report. Its claim that the two instruments "point in different directions" goes too far. Table 9 tests a strict pixel ratio (midpoint within 1/3 or 1/2 of the nearest-image distance). The feature statistic only requires the average to be nearer than either endpoint, which corresponds to a ratio below 1, plus an absolute floor. The two results are compatible. The real defect is that the text does not explain this, and the summary in minors.json words it correctly as a lack of reconciliation.
4. The concern about how readers will take it is reasonable. The paper's subject is two-image blends, and an unexplained "0.170 nearer to a pair average" next to "not near pair midpoints" invites the composite reading.
5. Venue norms. Reviewers need not read the supplement, so numbers that the main text cites to an appendix should be in that appendix of the submission.

**Minimal fix.** 1. Appendix F.1 (submission). Replace "about one in six (0.170) is nearer ... At the 99% quantile, 0.608, the copy shares are 0.560 and 0.571." with the supplement's definition and numbers, for example: "for the pair whose pixel segment is nearest the sample, 0.170 of the off-support samples at both bandwidths (95% Wilson [0.136, 0.210] and [0.143, 0.202]; at most 0.001 of on-support ones) have cosine above 0.5 to the pair's pixel average and higher than to either endpoint. At 0.608 the copy shares are 0.560 and 0.571 and this share is 0.082 and 0.077."
2. Add a sentence in F.1 on the null: "The held-out null calibrates the copy threshold (a test image's largest cosine to the training images), not this comparison, which has no non-member baseline."
3. Add one interpretive sentence. It should say this is proximity in descriptor space, which cannot by itself tell two-record composites from blurred samples lying near blurred averages. It should also say it is compatible with Table 9, whose pixel criterion asks for the midpoint to be within 1/3 or 1/2 of the nearest-image distance, not merely nearer than the endpoints.
4. Section 7. Change "falling to 0.082 and 0.077 at the 99% quantile of a held-out null (Appendix F.1)" to "(0.082 and 0.077 with the cosine floor at the 99% held-out copy quantile; no non-member baseline, Appendix F.1)", or drop the clause to save space.
5. Optional, and stronger: compute the same statistic for the 10000 CIFAR-10 test images against their nearest pixel-segment pair in each training draw. This reuses the SSCD embeddings from paperA_sscd_threshold.py and gives the non-member baseline. With it, step 3 can make a positive claim rather than only stating the limitation.


## perspective W6 (minor)

**Finding.** Duplication drives replication in deployed systems, and deduplication is the standard mitigation, but neither is connected to the sign rule. In the exact-field model, record multiplicity shifts the restricted log-odds of every field at a tie, including the unconditional one (half of log(k_a/k_b)). By Proposition 5.5(a), a tie can blend only if the subtracted unconditional field stays strictly intermediate. So duplication can remove a blend, while deduplication puts the unconditional field at 0, which is intermediate whenever the conditions favour different records. The CIFAR-10 composition pairs are similar but distinct images, so the case where a blend is plainly a copy (near-duplicates) is not examined. The near-duplicate control appears only in the exact-field stress test, which has no composition arm.

**Verdict:** partly_confirmed (high).

**Textual check.** The finding describes the text correctly. Line numbers below are the review line numbers in manuscript.txt.
- The evidence quote is verbatim at A.1, lines 890-891: "Duplicated records add their weights to one atom, and a blend of two near-duplicates is a copy of both."
- Section 5, lines 167-168: "Assume the atoms a1,...,aN are distinct (atoms at one location can be merged by adding their weights)". Line 179 then says "The unconditional field is v_unc = v_{p^unc} with p^unc uniform". No passage connects multiplicity to B(p), to Prop. 5.5 or to w_c. The extended version (supplementary lines 1242-1243) has the same single sentence and nothing more.
- The CIFAR-10 pairs are "similar but distinct images" (F.2, lines 4240-4242, the 81 mutual-nearest-neighbour pairs).
- The near-duplicate control appears only in the exact-field stress test (lines 3836-3838). Its arms are "single field, guidance (w = 3, 12), label average, prior average" (Table 13, lines 3933-3935). None of these is a three-field signed composition, and line 3845 says "none of its arms has an attracting off-support candidate".
So the stated omission is real.
There is also a loose end the reviewer did not name. Several sentences assume B(p^unc) = 0, which holds only when every record has the same multiplicity:
- line 179 (p^unc uniform);
- Prop. 5.5(c) (B(p2) = 0);
- Table 6, conjunction row, lines 1162-1164 ("B(p) = B, 0, -B ... in every dataset");
- the negative-prompt condition "0 < B(pneg) < B(ppos)" (line 369);
- the sentence "conjunctions of conditions that conflict at a tie, favouring different examples: if both favour the same example, the subtracted unconditional field is not intermediate" (lines 322-326; also A.1, lines 876-877).
Once atoms are merged by adding weights, these do not hold in that form.

**Substantive check.** The reviewer's central mechanism is wrong in the paper's own model.

1. With label noise, the conditional prior is p^(h)(y)_i ∝ sum over the records r at atom i of K_h(y - y_r). Exact duplicates share both x and y. In the inpainting setup y is the top half of x, so they share it necessarily. A record with multiplicity k_a therefore enters every conditional prior and p^unc with the same factor k_a. At the tie of a and b, every restricted log-odds B(p_k) (eq. 12) shifts by the same δ = ½ log(k_a/k_b). The reviewer's own premise says this ("shifts every field's restricted log-odds ... including the unconditional"). The unconditional value δ is also right.

2. Under a common shift, F in (13) becomes F_δ(ζ) = Σ c_k tanh(ζ + B_k + δ) = F(ζ + δ). It is a translate of F. The profiles move from ζ* to ζ* - δ, and F'_δ(ζ* - δ) = F'(ζ*). Γ = F' νν^T (App. C.8, Step 1, line 3265) has the same sign as before.
   - The ordering of the B_k is preserved, so the unconditional field is intermediate after duplication exactly when it was before.
   - Prop. 5.5(a)/(b), Thm. 5.4(a)/(c) and Thm. 5.3(c) (which allows any B_u) give the same verdict.
   - For the conjunction (B+δ, δ, -B+δ), F_δ(ζ) = F_w(ζ + δ), so w_c = 1/sinh²B is unchanged.
   So "duplication can remove a blend" and "deduplication puts the unconditional field at 0, which is intermediate" are both false for exact duplicates. Deduplication neither removes nor creates blends in the exact field. It changes only the weights, that is, which record is returned and with what probability (the basin probability may change, but not whether it is positive).

3. The reviewer's mechanism can operate only when duplicates carry different labels, for example one image with several captions. Then p^unc shifts by ½ log k but the conditionals shift by different amounts, and a heavily duplicated record can push B(p^unc) outside the conditions' range. The paper does not consider that case, and the reviewer did not state it.

4. Duplication does falsify the paper's "favouring different examples" sentence when read in absolute terms. Example: k_a = 10, k_b = 1, B = 1, so δ ≈ 1.15. The conditions sit at log-odds 2.15 and 0.15, so both favour a, yet the unconditional (1.15) is intermediate and the conjunction blends for w > w_c. "Favour" has to be read relative to B(p^unc).

5. The proposed near-duplicate composition run adds little. Corollary C.15 already gives positive midpoint probability at any two-atom tie with nn(z) = {a, b}, "in any training set and dimension" (lines 361-365), and that includes near-duplicates. A.1 already says such a blend is a copy of both.

Net:
- The omission is real.
- The paper's "favouring" and B = 0 specialisations are a genuine minor imprecision.
- The reviewer's causal claim (duplication/deduplication toggles blends) and the motivation built on it do not survive.

**Minimal fix.** Do not add the paragraph the reviewer proposes, because its conclusion is reversed. Instead:

(1) After A.1, line 891 (or one sentence in Sec. 5.5), add the correct consequence, for example: "Exact duplicates multiply a record's weight in every prior built from the records, p^unc included. At a tie of a and b they therefore shift every B(p_k) by the same ½ log(k_a/k_b). This translates F in (13) and leaves F' at its profiles unchanged, so by Prop. 5.5 and Thm. 5.4(c) whether a tie blends, and w_c, do not change: in the exact field, deduplication changes which record is returned, not whether a blend exists. Only duplicates with different labels (one image, several captions) shift p^unc differently from the conditions, and then can make it non-intermediate."

(2) Fix the B(p^unc) = 0 loose end:
- At line 179, say that p^unc is uniform over records, which means proportional to multiplicity after merging.
- In Sec. 5.5 (lines 322-326), A.1 (lines 876-877), line 369 and Table 6, state "favouring" relative to B(p^unc), or restate the conditions as B(p^unc) < B(pneg) < B(ppos) and "B(p±) on opposite sides of B(p^unc)", noting that B(p^unc) = 0 for distinct records.

(3) The near-duplicate composition run is optional. At most add a clause citing Cor. C.15 to say that it already covers near-duplicate ties.


## perspective W7 (minor)

**Finding.** Table 3 maps the theory terms (intervention, blend, profile, label averaging, weak guidance) to standard usage. It omits the terms a privacy reader needs: leak, copy (SSCD cosine rule), off-support (Yoon ratio rule), replication, memorisation and membership. These are defined in four different places with different instruments. The A.2 paragraph on replication, membership and privacy runs to five lines. The true-positive-rate-at-zero-false-positive-rate framing follows the low-false-positive-rate membership-inference convention without saying so. The exact-support versus approximate-replication distinction is not tied to the literature showing that verbatim-only memorisation notions give a false sense of privacy.

**Verdict:** partly_confirmed (high).

**Textual check.** Every omission the finding lists is real. The useful core is narrower than the finding says.

(a) Table 3 (Appendix front matter, manuscript.txt lines 726–759; main_conf.tex 2217–2222). The "Terms and their usual names" block has exactly five rows: intervention, blend, profile, label averaging / guided label averaging, and guidance with w ∈ [−1,0). It has no row for leak, copy, off-support, replication, memorisation or membership. The main text points readers to it at line 275–277: "Appendix Table 3 relates our terms to standard usage."

(b) Where the privacy terms are defined:
- **Leak** is defined twice, in identical words: Impact Statement 454–455, "a record leaks when a sampler returns it, a copy, or a point from which it can be reconstructed", and A.1 886.
- **Copy** has two instruments. A.1 887–888 uses the Carlini et al. (2023, §5.1) ratio, "the ℓ2 distance to a record over 0.5 times the mean distance to the 50 nearest training images", with no flagging threshold stated. F.1 3795–3797 uses SSCD at "cosine threshold 0.5"; Section 7 (≈403–406) uses it too.
- **Off-support** has a measured meaning only in F.1 3778–3779: "A sample is off-support unless its nearest training image is at most 1/3 as far as the second nearest, the criterion of Yoon et al. (2023)." Table 3 itself uses "off-support" in the theoretical sense ("blend: an off-support point that the endpoint law charges…"), as do (S2) and Lemma C.3. Section 7 reports "0.168 (h = 4) and 0.276 (h = 6) of the samples off the training images, where the exact field ends on an image" without stating the criterion. Table 9's caption uses the measured sense. So the overloading the seat describes (off the atoms vs failing a ratio test) is real.
- **Membership** appears only in A.1 (866–868) and the A.2 heading.
- **Replication and memorisation** are used in their standard sense throughout.

(c) A.2 "Replication, membership and privacy" (958–962) is indeed five lines. It cites Carlini 2023, Somepalli 2023b, Duan 2023, Matsumoto 2023, Sesmat 2026 and Dockhorn 2023.

(d) A.1 866–868 reads: "In privacy terms, p_i^(h)(y) is the true-positive rate, at zero false-positive rate, of a one-query membership test…". It cites no membership-inference evaluation work. refs.bib has no Carlini et al. 2022 "first principles" entry and no Ippolito et al. entry.

(e) The verbatim-versus-approximate distinction is already handled, but only against the image-replication literature. Section 6 at 403–406 says: "Nor is an atomless law evidence against replication: it can put almost all its mass within any distance δ of the atoms, which replication criteria measure". A.1 885–891 says "Whether a blend leaks depends on the criterion", citing the Carlini ratio and Pizzi SSCD. There is no link to the language-model "false sense of privacy" work.

**Substantive check.** **The finding holds in part.**

1. **What survives.**
   - The two meanings of "off-support" are a real hazard for readers. Read literally, "off the training images" (Section 7) contrasted with "where the exact field ends on an image" implies an exact sense. In that sense essentially every trained-network sample at a finite cutoff ε would be off-support, so 0.168 and 0.276 make sense only under the Yoon 1/3-ratio rule. That rule appears only in F.1.
   - "Copy" depends on the instrument: the Carlini ratio in A.1, with no threshold given, and SSCD cosine 0.5 in F.1 and Section 7.
   - "Leak" is a definition specific to this paper.

   A privacy reader really does have to piece these together from the Impact Statement, A.1, Section 7 and F.1. A.1 does warn that leaking "depends on the criterion", but it never names one shared mapping.

2. **What is overstated.**
   - Table 3 is a list of the paper's own terms, as the line 275 pointer makes clear. Replication, memorisation and membership are used in their standard senses, and membership only appears twice, so rows for them, each with "instrument and threshold", add little.
   - The membership claim in A.1 866–868 is mathematically correct. With a_i in the training set, the exact endpoint law gives P(X = a_i) = p_i^(h)(y). Without a_i, the exact field never returns it unless it duplicates a member, so the false-positive rate is 0.
   - FPR = 0 is a property of this idealised test. The paper is not adopting an evaluation convention there, so leaving out Carlini et al. 2022 is not an error and not a precedence issue. A citation would only help orient privacy readers.
   - The verbatim-versus-approximate point is already tied to the relevant image-domain literature: the Carlini 2023 and Somepalli 2023 replication criteria and Pizzi SSCD (Section 6, A.1). The Ippolito et al. paper is about language models, so citing it is optional.
   - A five-line A.2 paragraph is proportionate for a theory paper whose privacy content is secondary. One or two extra sentences would be nice but are not required.

**Net:** the problem with the definitions is real and minor (presentation only). The literature-bridge parts are optional nice-to-haves, not defects.

**Minimal fix.** 1. **Section 7.** After "off the training images", add a short parenthetical: "(nearest training image more than 1/3 as far as the second nearest; Yoon et al., 2023; App. F.1)". This removes the clash between the exact and the measured meaning of "off".

2. **Table 3, three new rows.**
   - **leak**: the sampler returns the record, a copy, or a point from which it can be reconstructed; whether it applies depends on the criterion (A.1).
   - **copy**: depends on the instrument. Either the pixel ratio of Carlini et al. (2023, §5.1), or SSCD cosine ≥ 0.5, which is near the 95% quantile of held-out images (F.1).
   - **off-support**: in the theorems, a point outside the atom set A; in the measurements, failing the Yoon et al. 1/3 nearest-to-second-nearest ratio (F.1).

   Rows for replication, memorisation and membership are not needed, since those words keep their standard meaning.

3. **Optional, one sentence in A.1 or A.2.** Note that the exact-match test sits at the FPR = 0 end of the low-false-positive-rate evaluation used in membership inference (search lead: Carlini et al., S&P 2022). Optionally, also note that atomless is not non-replicating, which parallels work on verbatim-only memorisation filters (search lead: Ippolito et al., 2023). Verify both citations before adding them.


## da M1 (major)

**Finding.** The Impact Statement and Appendix A.1 apply Theorem 5.2 to copying reductions reported for trained text-to-image samplers: randomised captions (Somepalli et al.) and early guidance withholding (Jain et al.). They call the latter a schedule 'in the class of Theorem 5.2' and conclude that 'such a reduction does not come from the limiting regression target'. But Theorem 5.2(c) requires strictly positive priors (p, q in P_N^+), and the introduction says the results do not speak to classifier-free guidance trained with condition dropout on shared class or text labels. Only the schedule's shape is in the class; the conditioning regime of the cited systems is not shown to be. The main-text 'What the answer changes' paragraph makes the same inference in general form, so a regime the introduction excludes is silently re-admitted in the paper's main practical implication.

**Verdict:** confirmed (high).

**Textual check.** Every quote the seat relies on is in the submission and accurate.
(i) Impact Statement, p. 9, lines 466-471: "Randomising the conditioning reduces copying in trained models (Somepalli et al., 2023a), and so does withholding guidance early (Jain et al., 2025), which with a fixed onset is a schedule in the class of Theorem 5.2; our result says only that such a reduction does not come from the limiting regression target the network is fitted to." (main_conf.tex 2066-2072.)
(ii) Appendix A.1, lines 856-860, says the same for "trained text-to-image models": "a schedule that is zero up to a fixed time and nonnegative after it lies in the class of Theorem 5.2 ... The exact-field result says that such a reduction does not come from the limiting regression target" (main_conf.tex 490-498).
(iii) §1, lines 083-086: "It is not the regime of classifier-free guidance trained with condition dropout on shared class or text labels, and our results do not say that such guidance only reweights." The abstract (line 044) also calls hard conditioning "the training regime of classifier-free guidance".
(iv) Table 1 marks "Guidance w≥0, fixed or a bounded nonnegative schedule" as "–" (not covered) under "Hard, shared labels".
(v) Theorem 5.2's setting: "In (a) and (c), p,q ∈ P_N^+". Part (b) covers only hard conditioning at an identifying label, with fixed w. App. C.5 (line 2484) extends it to time-dependent w(s) ≤ W0(1−s)^{−γ}, still only at identifying labels.
(vi) The 'What the answer changes' paragraph (p. 2, right column, about lines 097-108) gives no regime: "label noise, label averaging, guidance with w∈[−1,0) and bounded nonnegative schedules leave it on the training set, and a reduction of copying they bring in a trained sampler comes from the fit, the finite cutoff or the discretisation".

Is the point handled elsewhere? Only by general scope statements, none of which is tied to these passages:
- Limitations (§8): "Hard conditioning beyond the conjunction ..., different supports, and schedules that are unbounded, change sign or depend on the state are not covered"; "text-conditioned samplers are untested".
- The A.1 header: "Every statement below concerns the exact field, not a trained model".
Neither qualifies the inference where it is drawn. The supplement (main.tex 486-500 and 2100-2118) has identical text.

Side issue (not part of M1): A.1, line 848, refers to the paragraph "What transfers to trained samplers" of Section 1. That paragraph sits in the \ificlr\else branch and is absent from the ICML build, whose §1 paragraph is "What the answer changes". The cross-reference dangles.

**Substantive check.** The criticism is correct on the merits. The theorem cited for the step, Theorem 5.2(c), needs p,q ∈ P_N^+. The schedule shape of Jain et al. (zero, then a constant w̄, at a fixed onset) is bounded, measurable and of bounded variation near t=1, so the shape is in the class. The priors are not. Jain et al. apply classifier-free guidance (CFG) to Stable Diffusion text prompts, trained with condition dropout. That is hard conditioning, the regime that the paper's own abstract calls "the training regime of classifier-free guidance", so 5.2(c) does not apply. Only two routes would make the conclusion hold:
(a) Identifying prompts under hard conditioning. Theorem 5.2(b) plus App. C.5 give collapse to a_i from every source, even with schedules, so the conclusion holds there, via (b)/C.5 and not via the cited "class of Theorem 5.2".
(b) Prompts shared by several distinct images. From my own knowledge (not checked here, since web access was not allowed), the memorised-prompt benchmarks used in this literature include template-style captions shared across different images. Guidance here is the K=1 case of eq. (hard-conjunction) with p supported on S ⊊ [N]. The paper explicitly does not cover it (Table 1 "–"; Limitations "different supports"; intro "our results do not say that such guidance only reweights"). So the paper asserts for the cited setting exactly what its introduction says it cannot assert.

My working on (b): the algebraic identity behind the paper's (S2), Θ = r² − |m_w − z|² + w(1+w)|m_p − m_q|², does not use positivity. The conclusion may therefore well be true for hard shared labels too. But (S1)/Lemma C.4 is stated for P_N^+, and the paper proves nothing here. The finding's claim ("not shown") stands either way.

For Somepalli et al. the mapping is never made:
- Gaussian noise on text embeddings at training gives positive priors (a Gaussian kernel is positive on every atom, shared captions included), so the inference holds for that variant.
- Random caption or token replacement, multiple captions, and inference-time perturbation of a hard-trained model are not label noise. At an unseen query the hard-conditioned exact target is not even defined by the paper's framework.
So the blanket "such a reduction does not come from the limiting regression target" is unsupported for part of the cited evidence.

The general-form paragraph has the same gap, in stronger form. Without a positive-prior qualifier, "label averaging ... leave[s] it on the training set" contradicts the paper's own Table 1: under hard identifying labels, label averaging sends every source to the weighted average of the atoms, a blend. The seat's "re-admitted" charge is therefore accurate. Severity is debatable, since the fix is purely textual. The finding itself is factually and logically correct.

**Minimal fix.** The fix is a scope qualifier at the three places, with no new mathematics.
(1) Impact Statement, lines 466-471. Replace "which with a fixed onset is a schedule in the class of Theorem 5.2; our result says only that such a reduction does not come from the limiting regression target the network is fitted to" with: "If the network is trained with label noise (positive priors, Thm. 5.2(c)) or the prompt identifies one training image (Thm. 5.2(b), App. C.5), withholding guidance with a fixed onset does not move the limiting regression target off the training set, so such a reduction comes from elsewhere. For CFG on prompts shared by several images, the regime of these text-to-image studies, our results do not say this (Table 1)."
(2) Appendix A.1, lines 856-860. Make the same change. Replace "lies in the class of Theorem 5.2" with "has the schedule shape of Theorem 5.2(c)". Make "The exact-field result says ..." conditional on positive priors or identifying labels. Add that randomised captions other than Gaussian embedding noise, and CFG on shared captions, are not covered.
(3) 'What the answer changes', p. 2. Insert "with positive priors (a network trained with label noise)" before "label noise, label averaging, ...". Without it, the claim about label averaging contradicts Table 1's hard identifying-label column.
Optionally, fix the A.1 line 848 cross-reference to name "What the answer changes".


## da M2 (major)

**Finding.** The 'only reweight' versus 'leaves the training set' dichotomy is a property of t → 1 at fixed h > 0. It is non-uniform in h and discontinuous in w at wc. Table 15 shows label averaging at w = 0 (h = 0.05, B = 400, epsilon = 1e-3) leaving 0.3235 of the sources within 0.05 of the midpoint. At that B, wc = 1/sinh^2(400) is numerically zero, so an imperceptibly small w flips the limit classification while the finite-time flow, which is continuous in w, cannot tell the two apart. Conversely, at fixed w/wc the limiting blend probability falls with B (0.406, 0.182 and 0.069 at B = 1, 2, 3 for w = 2wc; the formal law scales as 1/cosh B). So the rule's labels do not order mass near a non-training point at a practical cutoff. Yet the title, the abstract, the Figure 1 caption and the Impact Statement use the dichotomy to rank interventions by replication relevance. The Limitations admit the mass is bounded 'neither uniformly in h nor for learned fields', but the interpretive claims are not adjusted.

**Verdict:** partly_confirmed (high).

**Textual check.** The locations and numbers the seat cites are correct. Table 15 (lines 4035-4043) gives h=0.05, B=400, eps=1e-3, fraction 0.3235. Table 17 (lines 4152-4156) gives 0.406, 0.182 and 0.069 at w=2wc for B=1, 2, 3. The formal law (2/pi)(w/wc-1)/cosh B is at line 347 and line 1190. The Limitations passage is quoted correctly (lines 414-419): '"Only reweight" concerns the limit t↑1: at w = 0 ... 0.32 of the sources lie within 0.05 of the midpoint at ε = 10−3 for h = 0.05 ... we bound it neither uniformly in h nor for learned fields.'

The claim that the interpretive claims are not adjusted and that the paper ranks interventions by replication risk is mostly wrong on the text:
(i) The abstract (lines 016-022) and the Conclusion (lines 429-431) both say "only reweight ... as t → 1". The abstract does not mention replication at all.
(ii) "What the answer changes" (lines 100-106) says a reduction of copying "comes from the fit, the finite cutoff or the discretisation, which we do not separate", so it names the finite cutoff as a channel the paper does not analyse.
(iii) Section 6 (lines 403-406): "Nor is an atomless law evidence against replication: it can put almost all its mass within any distance δ of the atoms, which replication criteria measure".
(iv) The Impact Statement (lines 456-465) says that both classes give "no guarantee against replication, because they only reweight the training examples as t → 1, with some mass near a blend at a positive cutoff (Section 8), and the blends ... are combinations of training records". That is the finite-cutoff caveat, with a pointer to Section 8, and it puts the two classes side by side with no ordering. Line 470 says "limiting regression target".
(v) Appendix A.1 (lines 854-860) says "only reweights the training examples in the limit t ↑ 1" and "limiting regression target".

The word "risk" appears in the main text only in the Impact Statement sentence quoted next. I found no explicit replication-risk ranking of interventions anywhere.

What remains unqualified:
- Impact Statement lines 485-487: "Under the exact field, the composition thresholds indicate which pairs of conditions blend which pairs of records. This risk is not shown for deployed samplers". It reads the limit threshold as a risk marker with no t → 1 qualifier.
- Figure 1 caption, line 071: "A single field and guidance send almost every source to a training atom", with no limit qualifier.
- The designer-facing line 106-108: "blends them above wc ≈ 4e−2B".
- The title is a question about the exact flow's endpoints and does not overclaim.

**Substantive check.** The core mathematics is right:
- For t ≤ 1-ε the field (1+w)v̄ - w·v_unc is smooth in (x, t, w, h) and Lipschitz in x. The position at t = 1-ε, and hence the mass within δ of the midpoint, is therefore continuous in w and h.
- The dichotomy is about ε → 0 at fixed h, and that limit is not uniform in B = 1/h².

I checked this with the 1D ODE dx/dτ = F_w(tx/ε²) - x, where F_w = (1+w)·½[tanh(ζ+B)+tanh(ζ−B)] - w·tanh ζ (Radau, rtol 1e-11, bisection):
- B=25, ε=1e-3, w=0 gives 0.016509, which reproduces Table 15's h=0.2 entry of 0.01651. At w=2wc and 10wc the value is identical to six digits, although the limit classification flips and the limiting blend probability is about (2/π)/cosh 25 ≈ 1e-11.
- B=10: 0.00323 at w=0 and 0.00324 at w=2wc. The limit at 2wc is about 6e-5.
- B=3: 0 at w=0 and 0.0694 at w=2wc, matching Table 17's 0.069. Only at small B does the finite cutoff separate the two labels.

So across h, an "only reweight" setting (B=25, w=0: 0.0165) can put more mass near the blend at ε=1e-3 than a "leaves" setting (B=10, w=2wc: 0.0032). The seat is right that the labels do not order near-blend mass at a cutoff.

Two corrections to the seat:
(1) "Discontinuous in w at wc" holds only for the binary label. The limiting probability itself is continuous at wc: it is 0 below wc and grows linearly above (1.1wc gives 0.050, 0.021 and 0.008). The accurate statement is that the ε → 0 and h → 0 limits do not commute, i.e. non-uniform convergence.
(2) The seat's first fix, a finite-cutoff bound uniform in h, cannot be nontrivial. As h → 0 at fixed ε, label averaging tends to the hard average v = (z−x)/ε, whose flow gives x(1−ε) − z = ε(x0 − z). The fraction within 0.05 of the midpoint then tends to Pr(|x0| < 0.05/ε) ≈ 1. The sup over h is 1, consistent with 2Φ(Bε)−1 → 1 and with Table 1's hard regime, where a two-field average blends.

The paper already reports this hard-limit fact (Table 1; lines 088-092: "under hard conditioning (h = 0) a fixed average of two fields already blends ... As h → 0 the positive-prior threshold tends to zero"). The non-uniformity is therefore expected and partly conveyed. The residual is a wording gap in three sentences, not a flaw in the significance argument. MINOR is a better grade than MAJOR.

**Minimal fix.** Do not try to prove a uniform-in-h bound: it is necessarily trivial, since the sup over h of the near-midpoint mass at fixed ε is 1. There is also no replication-risk ranking to drop. Make four wording changes:

(1) §8 Limitations, after "...nor for learned fields" (line 419), add: "Up to t = 1−ε the flow is continuous in w and h, so at a fixed cutoff this mass does not jump at wc (for h = 0.2 it is 0.0165 at w = 0, 2wc and 10wc), and as h → 0 it tends to that of the hard average, which ends at the midpoint (Table 1); no bound uniform in h can be small, and the sign rule classifies limits, not near-blend mass at a cutoff."

(2) Impact Statement, lines 485-486: change "Under the exact field, the composition thresholds indicate which pairs of conditions blend which pairs of records" to "Under the exact field and as t → 1, ...; at a positive cutoff they do not separate the mass near a blend (Section 8)".

(3) Figure 1 caption, line 071: "send almost every source to a training atom as t → 1".

(4) Optionally, line 107: "blends them as t → 1 above wc". Add the B=10/25 continuity numbers to Appendix F.2 next to Table 15.


## da M3 (major)

**Finding.** 'So what?' test. The paper says it is addressed to theorists of memorisation and to designers of guidance and composition rules, but its own results remove every channel through which a designer could act on the answer: (i) regular velocity networks have atomless endpoint laws (Proposition D.1); (ii) the blend needs a Lipschitz constant of order epsilon^-2, so regression loss does not control it (§6); (iii) the thresholds' log-odds 'have no measured deployed value'; (iv) trained networks contradict the exact field in both directions, missing the blends and leaving the CIFAR-10 images where the exact field does not (§7). The sign rule also holds only in the positive-prior regime, which no deployed pipeline is known to use, and fails in both hard regimes, where a two-field average already blends. The designer-facing statements ('wc ≈ 4e^-2B', fixed-step samplers are not a mitigation) therefore concern an object designers never sample from. The core mathematics survives; the significance argument, as written, does not.

**Verdict:** partly_confirmed (high).

**Textual check.** Every premise the seat cites is in the submission (manuscript.txt), and each one is something the paper concedes about itself.
- Audience, l.034-043: "it does not say what a trained sampler produces, and a network with integrable Lipschitz bounds has no endpoint atoms at all (Proposition D.1). The results are addressed to theorists of memorisation and to designers of guidance and composition rules."
- Deployment, l.076-081: "we know of no deployed pipeline that then averages, guides or composes such labels across records, so the log-odds B that set our thresholds have no measured deployed value."
- Regime, l.083-090: "It is not the regime of classifier-free guidance trained with condition dropout on shared class or text labels..."; "under hard conditioning (h = 0) a fixed average of two fields already blends, and with shared labels the conjunction charges a tie for every w ≥ 0." Theorem B.7(c) at w=0 is the two-class average, so the seat's claim that the rule fails in both hard regimes holds.
- "What the answer changes", l.106-108 and l.135-141: "For guidance and composition: ... blends them above wc ≈ 4e^-2B ... and fixed-step samplers are not a reliable mitigation (Appendix F.2). The atom-versus-blend dichotomy does not transfer: the exact blend needs a Lipschitz constant of order ε^-2 and standard velocity networks miss it, while trained label-noise networks leave the CIFAR-10 training images where the exact field does not."
- §6, l.379-406, says the same. §7, l.434-435, says "Standard velocity networks miss the blend at every guidance strength".
- Appendix A.1, l.880-882: B "has no direct analogue for class or text conditioning" and "we do not estimate" it for a deployed sampler.

So the paper names designers as an audience, and its own text says the designer-facing threshold has no deployable input and does not transfer to trained networks. No passage anywhere states an action a designer could take from the sign rule or from wc.

What the submission already handles, which narrows the finding:
(a) It scopes its claims repeatedly:
- l.034-036 (above);
- Conclusion, right column l.437-438: "These statements concern the regression target, not what a trained sampler returns";
- Impact Statement, l.486-489: "This risk is not shown for deployed samplers";
- A.1, l.850: "Every statement below concerns the exact field, not a trained model."
(b) The memorisation-theory half of the significance claim is stated and is backed by the theorems (l.115-125): "a reduction of copying they bring in a trained sampler comes from the fit, the finite cutoff or the discretisation". A.1 (l.854-863) draws one designer-relevant negative from it: these knobs give no guarantee against replication, so a guarantee needs endpoint noise or private training.
(c) §6, l.403-406, already says that δ-mass, not atoms, is what replication criteria measure: "Nor is an atomless law evidence against replication: it can put almost all its mass within any distance δ of the atoms".
(d) Prop. D.1(b), l.3569-3580, together with contribution 4 (l.104-112), shows that bounded data predictors do have endpoint atoms: "a predictor with bounded derivative can reproduce the threshold wc". In Table 2 the oracle-input data predictors match the exact blend probability (0.401 vs 0.406).

Where the finding overstates:
- "Removes every channel" ignores (c) and (d). Those channels are weak, though: the oracle input needs the tie's location in advance, and without it the data predictor gets 0.083 ± 0.166 at 2wc and 0 at 5wc.
- "Positive-prior regime, which no deployed pipeline is known to use" misreads l.076-081. The paper says noise augmentation is deployed; what no known pipeline does is compose such labels across records.

**Substantive check.** I worked through the mathematical premises; they are correct, and on one point stronger than the seat says.

(1) Prop. D.1(a): integrable L(t) makes the endpoint map bi-Lipschitz, so an absolutely continuous source gives an atomless endpoint law. The proof (Steps 1-4, l.3591-3628) is standard and correct.

(2) Regression loss does not control the dichotomy. This follows directly. The exact field is the minimiser of (2), so it lies in L²(ρ_t dt). Smooth fields with integrable Lipschitz bounds are dense in L², so there are regular fields with arbitrarily small excess loss, and by D.1(a) every one of them is atomless. Small loss therefore cannot separate atom from blend. The appendix shows the same empirically (l.4195-4196): the velocity net has the lower held-out risk (1.4e-7 against 9.4e-7) but misses the boundary layer, and "Small loss does not decide the endpoint without control of the field's regularity". This also bears on the seat's second fix. A Benton-type Grönwall transfer at a finite cutoff ε0 carries the factor exp(∫Lip v*). At a tie, Lip v* ≈ t·Cov/ε³ in t-time, so the factor is about exp(c/ε0²), which is vacuous at any useful cutoff. On top of that, the sign rule does not order finite-cutoff mass: the Limitations (l.632ff) report 0.32 of sources within 0.05 of the midpoint at w=0, h=0.05, ε=1e-3, where the rule says "only reweights". A transfer result linking fitting to the sign rule is therefore a research problem, not a small revision.

(3) wc = 1/sinh²B = 4e^{-2B}/(1-e^{-2B})² ≈ 4e^{-2B}. Correct, but it rests on a B that the paper says has no deployed value or analogue.

(4) The two-direction contradiction is shown in §7 and in F.2. At B=3 the velocity nets put mass at the midpoint at w=0, where the exact field puts none, and CIFAR label-noise nets leave 0.168 and 0.276 of samples off the training images.

The seat is therefore right on the merits that no result serves designers of guidance and composition rules. The paper itself names the sampled object (a trained, finite-cutoff, discretised network) as one its results do not describe.

The seat goes too far in concluding that "the significance argument, as written, does not survive". The memorisation-theory half does survive and is scoped correctly: the attribution of target versus fit, cutoff and discretisation, and the "no guarantee from the target" negative. Only the designer half fails, and that half amounts to one audience sentence plus the "For guidance and composition" sentence. For an ICML theory paper, a correct characterisation of the regression target is acceptable significance on its own. The fix is a matter of wording, and "major" is the upper end of fair; moderate is more accurate.

**Minimal fix.** Do this through text, not a new theorem. A Benton-type transfer would carry a constant of about exp(c/ε0²), and the sign rule does not order finite-cutoff mass anyway.
(1) §1, l.041-043 (main_conf.tex l.281-282): replace "The results are addressed to theorists of memorisation and to designers of guidance and composition rules." with: "The results characterise the regression target. For memorisation theory, they separate what an intervention does to the target from what fitting, the finite cutoff and discretisation do. For designers of guidance and composition rules, they mark which recipes can move the target's support at all; they do not predict what a trained sampler returns."
(2) "What the answer changes" (main_conf.tex l.461): change "For guidance and composition:" to "For the target of guidance and composition:". After the wc and fixed-step sentence, add: "We give no result that carries the sign rule or wc to a fitted network or to a finite cutoff (Section 6, Section 8); the one consequence for practice is negative: these knobs cannot be credited with a structural effect on replication, and a guarantee needs endpoint noise or private training (Appendix A.1)."
(3) Limitations (§8): add one clause: "no result links regression loss or a Lipschitz budget to finite-cutoff mass near a blend."
Optional: in the same paragraph, cite Prop. D.1(b) and the Table 2 oracle data predictors as the one learned channel to atoms. Say plainly that it needs the location of the tie.


## da M4 (major)

**Finding.** Cherry-picking in the main-text learned-field evidence. Table 2 shows only B = 1 (2wc, 5wc) and the triangle centre at 2wc. §7 claims agreement within 0.012 'in every seed shown' and contribution 4 says networks find the basin 'reliably' with the tie-centred input. Tables 18 and 19 show: at B = 3, seed 0 leaves the midpoint empty up to 5wc and seeds 1 and 4 leave it empty just above wc, so the 'fifth seed' is a total miss; one triangle seed at 5wc is 112 sources (0.055) over and still rising; B = 2 deviations reach 0.029; the velocity-oracle network returns 0 in one seed at B = 1, 2wc and 3 of 2048 sources in one triangle seed; and at B = 3 standard velocity networks put 0.048 ± 0.083 of their sources at the midpoint at w = 0, where the exact field puts none. That last point contradicts the clean main-text statement that velocity networks 'miss the blend at every guidance strength'. Everything is disclosed in the appendix, but the main text, which is what the venue judges, overstates reliability and hides spurious learned blends.

**Verdict:** partly_confirmed (high).

**Textual check.** What the main text says. Table 2 (review lines 385-395) has five rows: B = 1 midpoint at 2wc and 5wc, triangle centre at 2wc, and triangle edge midpoints at 2wc and 5wc. The seat left out the edge-midpoint rows, but that does not matter. The caption reads: "At the two-atom midpoint and the triangle centre, 'data, oracle' is within 0.012 of the exact field's fraction of the same sources in every seed." §7, lines 434-438, continuing at line 397 in column 2: "Standard velocity networks miss the blend at every guidance strength (Table 2); with the oracle input asinh(tx/ε²) centred at the known tie, data predictors end within 0.012 of the exact field's fraction of the same sources in every seed shown and within 0.036 in four of five seeds at B = 3 (Table 19), but only at that tie." Contribution 4 (p. 2, column 2): "Standard velocity MLPs in d ≤ 2 miss the blend; networks find its basin reliably only with an oracle input centred at a known tie (Sec. 7)."

What the main text leaves out. Nowhere in the 8-page body (checked by grep up to line 700) does it say: (a) the fifth seed at B = 3 leaves the midpoint empty up to 5wc; (b) the triangle-centre overshoot at 5wc; (c) the midpoint mass that velocity networks put at B = 3, including at w = 0. The main text does show two things. "Every seed shown" signals that the table is a subset, and "four of five seeds at B = 3" points to the caveat.

Where the submission covers it. Everything is in the submission's appendix:
- The full §7 at lines 1201-1203: "within 0.029 ... at B ∈ {1, 2}, within 0.036 in four of five seeds at B = 3, and within 0.018 on the triangle except in one seed at 5wc (Table 19); velocity networks given it come this close only in some seeds".
- The Fig. 6 caption, line 1285: "At B = 3, outside the figure, one seed of (d) misses the midpoint at 2wc and 5wc".
- F.2, lines 4187-4189, on the B = 3 velocity networks: "place mass at the midpoint at every w, including w = 0 ... an error of the learned field".
- F.2, lines 4211-4212: "reliable across seeds at B = 1, 2 and on the triangle; at B = 3 one of five seeds places no source at the midpoint at 2 and 5 wc".
- The Table 19 caption, lines 4386-4389, which states every exception.

So this is a gap between the main text and the appendix, not concealment.

**Substantive check.** I checked the numbers against Table 19, Table 18 and results/paperA_rev_20261209/table2_per_seed.md.

Confirmed:
- In the cells Table 2 shows, the data-oracle network deviates by at most 24 sources (0.012).
- At B = 3, seed 0 puts 0 sources at the midpoint at 2wc (exact 136) and at 5wc (exact 443, a gap of 0.216). This is a total miss up to 5wc. At 10wc it recovers to within 32 sources.
- On the triangle at 5wc, seed 0 has 1506 against an exact 1394: 112 over (0.055), and the count is still rising as ε falls.
- The velocity network with the oracle input gets 0 at B = 1, 2wc and 3 on the triangle centre at 2wc (seed 1 in both).
- At B = 3 the velocity CFM network puts 0.048 ± 0.083 at the midpoint at w = 0, where the exact field puts 0.
- Table 2 prints the triangle edge midpoints at 5wc but leaves out the triangle centre at 5wc. That missing row is where the only large triangle deviation sits. So the selection does lean toward favourable cells, and the main text quotes the tightest bound (0.012).

Wrong or overstated in the finding:
1. "B = 2 deviations reach 0.029" is wrong. The 59-source deviation (0.029) is at B = 1, w = wc (seed 3, exact 0). The largest deviation at B = 2 is 47 sources (0.023), at 1.1wc.
2. Seeds 1 and 4 at B = 3 fall within the stated 0.036, because the exact count there is at most 72. They are not failures beyond what the main text already says.
3. "Contradicts 'miss the blend at every guidance strength'" goes too far. At B = 3 the velocity mass barely changes with w (0.048 at w = 0, 0.056 at 10wc), against an exact probability that runs from 0 to 0.396. So the networks still miss the blend. The real problem is that the main-text sentence drops the "B ∈ {1, 2}" scope that the appendix version has (line 1198), and so it implies zero mass. That makes it incomplete, not contradicted.
4. The velocity-oracle failures are visible in the main text. Table 2 gives 0.294 ± 0.152 against an exact 0.406, and 0.146 ± 0.077. The 0.012 claim is made only for "data, oracle".
5. The proposed fix "drop 'reliably'" would make contribution 4 false. Without the oracle input, the data predictor still reaches the basin in one seed: 849 of 2048 sources at B = 1, 2wc (Table 19 "data" column: 0, 0, 0, 849, 0). "Reliably" is the word that makes the "only with" claim true.
6. Adding about eight rows to a two-column float inside an 8-page body is not a minimal fix.

What survives: a moderate framing issue. The main text should say, on its own, that the fifth B = 3 seed is empty up to 5wc, that the triangle overshoots at 5wc, and that velocity networks put spurious midpoint mass at B = 3. Disclosure in the appendix meets the honesty norm, but the main-text claims are selectively framed. None of this touches any theorem.

**Minimal fix.** 1. §7, lines 437-438 and column-2 line 397: change "...in every seed shown and within 0.036 in four of five seeds at B = 3 (Table 19)" to "...in every seed shown, within 0.029 over the full grid at B ∈ {1, 2}, and within 0.036 in four of five seeds at B = 3, where the fifth leaves the midpoint empty up to 5wc; on the triangle one seed is 0.055 over at 5wc (Tables 18, 19)".
2. §7, lines 434-435: after "miss the blend at every guidance strength (Table 2)", add "; at B = 3 they instead put a w-independent 0.05 ± 0.08 of their sources at the midpoint, even at w = 0, where the exact field puts none (Table 18)". Alternatively, scope the sentence to "at B ∈ {1, 2} and on the triangle", as the appendix version at line 1198 does.
3. Contribution 4: keep "reliably", because one data seed without the oracle input reaches the basin. Append "and even then not in every seed" after "an oracle input centred at a known tie".
4. Optional, smallest table change: add one Table 2 row for the triangle centre at 5wc, to match the 5wc edge-midpoint row already there.
5. Correct the seat's claim when replying: the 0.029 deviation is at B = 1, w = wc, not at B = 2.


## da MN1 (minor)

**Finding.** B is called both the log-odds and half the log-odds. The abstract says the conditions have 'log-odds ±2B'. Contribution 2 and the text after Proposition 5.5 say 'log-odds B, 0, −B' and 'restricted log-odds ±B, 0'. Table 3 defines B as half the log-odds. A reader who takes contribution 2 literally computes the headline threshold wc = 1/sinh^2 with the wrong argument, off by a factor of two.

**Verdict:** confirmed (high).

**Textual check.** The finding quotes the manuscript correctly. The ICML build sets \iclrtrue (main_conf.tex l.36), so the ICLR-branch text is what gets printed. The submission (manuscript.txt) uses B in two ways that differ by a factor of two:

(1) B taken as half the log-odds:
- Abstract, review lines 030-033: "if its two conditions have log-odds ±2B, it sends positive probability to the midpoint ... exactly when the guidance weight exceeds wc = 1/sinh2 B".
- Thm 5.3(c), lines 248-251: "conditional priors with log-odds 2Bk ... unconditional prior have log-odds 2Bu".
- Paragraph after Thm 5.4, lines 318-319: "symmetric two-atom conjunction with log-odds ±2B, the threshold (7) satisfies wc ≈ 4e−2B".
- Notation Table 3, line 747: "B, B(p): half the prior log-odds of the two tied atoms: B(p) = ½ log(p(a)/p(b))".
- The appendix also writes "half log-odds Bn" (main_conf.tex l.4107).

(2) B taken as the log-odds:
- Line 080: "so the log-odds B that set our thresholds".
- Contribution 2, lines 105-107: "For two training examples nearest to their midpoint, with log-odds B, 0, −B, the conjunction gives the midpoint positive probability exactly above wc = 1/sinh2 B" (main_conf.tex l.314-315). It says "log-odds", not "restricted log-odds", and it comes before definition (12). So the only definition the reader has seen at that point is the abstract's ±2B, and the two contradict each other.
- Eq. (12), lines 356-360: "define its log-odds restricted to the tie, B(p) = ½ log p(a)/p(b)". This names half of the log ratio "log-odds". As a result, §5.5 line 361 "(restricted log-odds ±B, 0)", the Table 6 caption (l.1155), and the Figure 2(b) caption ("restricted log-odds B(p) = B, 0, −B") are consistent with (12) but carry its misnomer.

Nothing else in the submission fixes the wording of contribution 2 or line 080. The extended version main.tex has the same text (l.295, 314, 1566, 1607, 1642, 1681).

One small qualification: the §5.5 use is not inconsistent inside §5.5, because (12) defines the term that way. The underlying problem is that (12) gives half the log-odds the name "log-odds". That supports the finding rather than weakening it.

**Substantive check.** I worked through the math. For two atoms ±1 with prior odds p(1)/p(−1) = e^{2b}, the tilted posterior mean is (e^{b+ζ} − e^{−b−ζ})/(e^{b+ζ} + e^{−b−ζ}) = tanh(ζ+b). So the B in tanh(ζ+B) (eq. 13) is half the log-odds. This matches the proof (Step 1 of the Thm 5.3 proof: "a prior with log-odds 2b has posterior mean tanh(ζ+b)"; "p+, p− have log-odds +2B and −2B").

The conjunction gives F(ζ) = ((1+w)/2)[tanh(ζ+B) + tanh(ζ−B)] − w tanh ζ, so F'(0) = (1+w)sech²B − w. This is negative iff cosh²B > 1 + 1/w, i.e. iff w > 1/sinh²B. So wc = 1/sinh²B is correct with B = half the log-odds.

A reader who takes contribution 2 literally (log-odds L = B) would compute 1/sinh²(L), but the correct value is 1/sinh²(L/2). The argument is off by a factor of two. The numbers differ a lot: for L = 2, the correct wc is 1/sinh²1 ≈ 0.724, while the misread gives 1/sinh²2 ≈ 0.076. The same misreading would apply to "wc ≈ 4e−2B" (line 108).

The finding is right on the merits. It is a notation and wording defect, not a mathematical error in the results. Severity "minor" is appropriate, but the error sits in the headline contribution.

**Minimal fix.** Make the same edits in main_conf.tex and main.tex:

1. Contribution 2 (main_conf.tex l.314-315): change "with log-odds $B,0,-B$" to "with log-odds $2B,0,-2B$". This matches the abstract and Thm 5.3(c).
2. Line 080 (main_conf.tex l.295): change "the log-odds $B$ that set our thresholds" to "the confidence $B$ (half the log-odds) that sets our thresholds".
3. Eq. (12) lead-in (l.1547): change "define its log-odds restricted to the tie" to "define half its log-odds restricted to the tie (its restricted half log-odds)". Then use "restricted half log-odds" at l.1588 ("±B, 0"), in the Table 6 caption (l.1623), in the Figure 2 captions (l.1654, l.1662) and at l.5850. Alternatively, keep "restricted log-odds" as a named term but add "(half the log-odds of p restricted to {a,b})" at (12).

In main.tex the matching lines are 295, 314, 1566, 1607, 1642, 1673, 1681 and 6065.


## da MN2 (minor)

**Finding.** Overgeneralisation. The paragraph says the support of the regression target 'is fixed by the number and signs of the combined fields', but number and signs are only necessary for leaving: Proposition 5.5 is 'necessary, not sufficient', Figure 5(b) shows a bounded region, and Appendix A.3 shows opposing preferences can leave the midpoint repelling for every w ≥ 0.

**Verdict:** confirmed (high).

**Textual check.** The passage is in manuscript.txt, right column, review lines 099-103: "What the answer changes. For memorisation theory: as t → 1 the support of the regression target is fixed by the number and signs of the combined fields, so label noise, label averaging, guidance with w ∈ [−1, 0) and bounded nonnegative schedules leave it on the training set ...". The LaTeX is main_conf.tex l.456-458, and the same sentence appears in the extended version (supplementary_extended_version.txt l.116). The submission states the claim correctly in three other places, so this one sentence contradicts the rest of the paper:
(i) Contribution 1, l.096-099: "leaving the training set needs three or more fields, one of them subtracted". This states a necessary condition.
(ii) §5.5, l.358-359: "A blend of two examples thus needs a subtracted intermediate field (appendix Table 6); this is necessary, not sufficient (appendix Figure 5)".
(iii) Appendix F.2, l.1253: "Proposition 5.5 holds in every sampled combination, and it is not sufficient."
The reviewer's evidence checks out:
- Appendix A.3, l.1131-1136: "Opposing preferences alone can leave the midpoint repelling for every w ≥ 0 ... Hence Theorem 5.4(c) gives the midpoint probability zero for every strength."
- Figure 5(b), l.1236-1240: the region where blending occurs is a strict subset of the required sign pattern. The dashed equal conjunction "enters the region at w = wc".
- Negative prompts blend "only for a bounded interval of negative scales" (l.102-103, Prop. C.8).
One correction to the reviewer: the Fig. 5(b) region is not bounded. It contains the whole conjunction ray w > wc; only the plotted grid is finite. This does not affect the point.

**Substantive check.** I worked the counterexample myself. Take the conjunction c+ = c− = (1+w)/2 with the unconditional field at coefficient −w, and restricted log-odds B, 0, −B. Every w > 0 gives the same number of fields (3) and the same signs (+, −, +). The profile function is F(ζ) = ((1+w)/2)[tanh(ζ+B) + tanh(ζ−B)] − w tanh ζ, so F′(0) = (1+w) sech²B − w. This is negative exactly when w > 1/sinh²B = wc. So for 0 < w ≤ wc the midpoint has probability 0 and the endpoint law stays on the atoms (Cor. C.15). Above wc the midpoint has positive mass. The same number and signs therefore give different supports, so the support is not "fixed by" number and signs.
The A.3 example is stronger: conditional odds 3 and 4/5 with unconditional odds 1 meet the subtracted-intermediate pattern, yet the midpoint has zero mass at every w ≥ 0.
What number and signs do give is a sufficient condition for staying on the atoms, with positive priors:
- all nonnegative coefficients: Thm 5.1;
- any two fields: Thm 5.2;
- at a two-atom tie, no subtracted intermediate prior: Prop 5.5(a).
That is the only direction the sentence's "so ..." clause uses, so the clause itself is correct.
The sentence also drops two qualifiers the paper states elsewhere:
(a) Positive priors. Under h = 0, label averaging blends (Table 1, row 2, hard column; l.088-089 "under hard conditioning (h = 0) a fixed average of two fields already blends").
(b) Bounded variation. Thm 5.2(c) needs the schedule to be of bounded variation (l.1074), and Table 1 says "bounded nonnegative schedule of bounded variation".
The reviewer's own fix ("number and signs determine when the support stays") still reads as an if-and-only-if, so it should say "suffice for" instead. This is a wording problem: no theorem is affected.

**Minimal fix.** In main_conf.tex l.456-458 (and main.tex l.456), replace "as $t\to1$ the support of the regression target is fixed by the number and signs of the combined fields, so label noise, label averaging, guidance with $w\in[-1,0)$ and bounded nonnegative schedules leave it on the training set" with "with positive priors, the endpoint law as $t\to1$ can leave the training set only if three or more fields are combined and one is subtracted (Thms.~\ref{thm:posmix}, \ref{thm:twofields}, Prop.~\ref{prop:twoatom}), so label noise, label averaging, guidance with $w\in[-1,0)$ and bounded nonnegative schedules of bounded variation leave it on the training set". Optionally add "whether such a combination leaves depends on its priors and coefficients (Sec.~\ref{sec:conjunction})". This turns the condition into a necessary one, as in Contribution 1 and §5.5. It also restores the positive-prior and bounded-variation qualifiers.


## da MN3 (minor)

**Finding.** 'Elsewhere it is sufficient' has no referent. Theorem 5.4(d) assumes the common equilibrium Mav = Mu = z at xi*. Wherever that holds, Gamma(xi*) is negative definite exactly when w > wc (by congruence), so the threshold is exact for that profile in any such configuration, symmetric or not; where the equilibrium fails, (d) does not apply at all. The sentence conflates 'exact for this profile' with 'exact for the blend'. The latter fails because other profiles, such as simplex face centroids at 0.97 to 1.14 wc, can attract below wc.

**Verdict:** confirmed (high).

**Textual check.** The submission says what the finding reports, in both places.
(i) §1, contribution 2, review lines 078-080 (manuscript.txt l.91-93; main_conf.tex l.317-319): "In symmetric configurations its matrix threshold is exact for the central profile ξ = 0, which need not be the only one; elsewhere it is sufficient."
(ii) §5.4, review lines 289-292 (manuscript.txt l.430-432; main_conf.tex l.1441-1442): "The common equilibrium of (d) holds in symmetric configurations, such as a regular simplex; elsewhere the wc of (d) is sufficient, not exact."
In (ii), "elsewhere" can only mean configurations that are not symmetric, because it follows "holds in symmetric configurations".
Theorem 5.4(d) (review l.321-328; App. C.7 l.2828-2833) assumes "Mav(ξ⋆) = Mu(ξ⋆) = z for some ξ⋆ ∈ L" and D = Cu − Cav ≻ 0. So where the common equilibrium fails, there is no wc of (d) at all.
The proof of (d), App. C.7 Step 2 (review l.3163-3167), says: "D^{-1/2}Γw(ξ⋆)D^{-1/2} = D^{-1/2}Cav D^{-1/2} − wI_L. So Γw(ξ⋆) ≺ 0 on L exactly when w > wc." Symmetry is never used.
Nothing else in the submission corrects the contrast:
- Table 1 says only "elsewhere a matrix test".
- §7 (l.1249-1251) says only "they classify only ξ = 0 ... Other blends take further mass".
- The face-centroid thresholds appear only in App. F.2 (review l.3982-3984): "for w > 1.407 wc at an edge and for w above 0.97 to 1.14 wc when 3 ≤ k ≤ 8".
The extended version repeats both sentences unchanged (supplement l.93 and l.432; main.tex l.318, 405, 1461).

**Substantive check.** I redid the step myself. With M_w = (1+w)Mav − wMu, the common equilibrium makes ξ⋆ a root for every w, and Γw(ξ⋆) = Cav − wD. Congruence by D^{-1/2} gives:
- Γw(ξ⋆) ≺ 0 if and only if w > λmax(D^{-1/2}CavD^{-1/2}) = wc.
- For w < wc, Γw(ξ⋆) has a positive eigenvalue, so part (b) makes the basin of ξ⋆ null.
- At w = wc, ξ⋆ is nonhyperbolic and not covered.
So under the hypotheses of (d), wc is the exact threshold for the sink status of ξ⋆ in every configuration, symmetric or not.
Non-symmetric configurations with a common equilibrium do exist. For example, two atoms with λ1 tanh B1 + λ2 tanh B2 = 0 and B1 ≠ −B2, the setting of Thm 5.3(c), satisfy Mav(0) = Mu(0) = 0.
Where the common equilibrium fails, (d) gives no threshold. App. A.3 (review l.1131-1136) shows such a case: odds 3 and 4/5 give Mav(0) ≈ 0.19 ≠ 0, and the midpoint repels for every w ≥ 0. So "elsewhere sufficient, not exact" is either void or wrong. The real distinction is the one the reviewer draws: exact for ξ⋆, and only sufficient for a blend, at every configuration including symmetric ones.
One correction to the reviewer's example. Simplex face centroids are other candidate points z′, not "other profiles" (roots of M(ξ) = z for the same z), so they do not bear on Pr(X1 = z) at the centre. I recomputed the thresholds with N = 9, B = 2, wc = 4.802: the ratio 9/(k m_k²) − 1 over wc is 1.407, 1.141, 1.031, 0.983, 0.966, 0.968, 0.980 for k = 2..8. Only k = 5..8 attract below wc, not the whole "0.97 to 1.14" range.
So the example shows that wc is not necessary for leaving the training set. For Pr(X1 = z) at the same z, necessity is not disproved, only unproved: the paper shows profile uniqueness only for two atoms, and there is no other root for w < wc. The reviewer's "may attract" is therefore the right modality for profiles of z. The main criticism holds.

**Minimal fix.** Rewrite §5.4 l.289-292 as: "The common equilibrium of (d) holds in symmetric configurations, such as a regular simplex, and in some asymmetric ones (Theorem 5.3(c)). Wherever it holds, wc is exact for the sink status of ξ⋆ (Step 2, App. C.7). It is sufficient, but not shown to be necessary, for Pr(X1 = z) > 0, since other profiles of z are not excluded. Other blends can occur below wc: simplex face centroids with 5 ≤ k ≤ 8 attract from about 0.97 wc (App. F.2). Where the common equilibrium fails, (d) does not apply."
Rewrite contribution 2 (l.078-080) as: "Where the averaged and unconditional means share an equilibrium, as in symmetric configurations, its matrix threshold is exact for that profile, which need not be the only one; it is thus sufficient for a blend at z."
Make the same edits in main.tex (l.318, 405, 1461). Do not call face centroids "profiles".


## da MN4 (minor)

**Finding.** Selective example. The main text reports that equal negative scales 'never blend there', at the one pair (B_pos, B_neg) = (2, 1/4) where that is true. Appendix F.2 shows equal scales do blend at (2, 1) for s in [0.97, 1.06] and at (3, 2) for s in (1.07, 5.70).

**Verdict:** partly_confirmed (high).

**Textual check.** The quote is accurate. The Section 5.5 "Negative prompts" paragraph (manuscript.txt lines 367-376, right column; main_conf.tex line 1602, \ificlr branch) reads: "at B(ppos) = 2, B(pneg) = 1/4 it is (3.41, 6.06) at s = 0.91, which contains a recipe with midpoint probability 0.316, and equal scales sneg = s ≤ 10 never blend there." The main text says nothing about equal scales blending at other pairs. The abstract (lines 034-037), contribution 1 (lines 099-103) and Table 6 (lines 1167-1168) do not mention equal scales at all. The opposite fact appears only in the appendices. App. F.2, lines 4003-4004: "Equal scales sneg = s, on a grid of step 0.01 in [0.05, 10], blend only at B(ppos), B(pneg) = 2, 1 and s ∈ [0.97, 1.06]; they do blend for other pairs, for instance for s ∈ (1.07, 5.70) at 3, 2." App. C.8, lines 3369-3376, gives the cubic and the necessary condition "(r+ − 2)(r− − 2) > 3" for an equal-scale blend, and concludes "At B(pneg) = 1/4, r− < 2, so equal scales never blend there, at any s > 0."

Two parts of the finding are wrong. (i) The (2, 1/4) pair was not picked to support the equal-scale remark. It is the running example that holds the 0.316 recipe (F.2 lines 3996-3998, Table 6). (ii) "The one pair where that is true" is false. F.2 says that among the three Table 14 pairs, equal scales blend only at (2, 1), so they also never blend at (3, 1/2). The word "there" does limit the claim to that pair. Separately, the main text says "s ≤ 10" while C.8 proves the result for every s > 0, so the main text understates its own result.

**Substantive check.** I derived the equal-scale profile cubic myself. With x = e^{2ζ}, F = tanh ζ + s tanh(ζ+B+) − s tanh(ζ+B−). Multiplying by (1+x)(1+r+x)(1+r−x) gives r−r+x³ + (r+ + r− − r+r− + 2s(r+−r−))x² + (1 − r+ − r− + 2s(r+−r−))x − 1. This matches C.8. A sink needs three positive roots, so the sign pattern must be + − + −. That is possible exactly when (r+−2)(r−−2) > 3, which confirms C.8's criterion. When r− ≤ 2, that is B(pneg) ≤ ½ ln 2 ≈ 0.347, the product is below 1, so equal scales never blend at any s > 0.

I then counted the cubic's roots on the s grid from 0.05 to 10 in steps of 0.01:
- (2, 1/4): never blends
- (3, 1/2): never blends
- (2, 1): blends for s in [0.97, 1.06]
- (3, 2): blends for s in [1.07, 5.69]
- (2, 1.5): blends for s in [1.92, 3.21]
- (3, 1): blends for s in [0.64, 0.88]
- (2, 0.5), (2, 0.75), (1, 0.5), (4, 1/4), (10, 1/4): never blend

So every figure the appendix gives is correct, and the main-text sentence is literally true. The substantive point that survives is about what is left out. Equal scales are the natural default for this recipe, since v_unc + s(v_pos − v_neg). The main text reports only the case where they are safe, and a reader will likely take that as general reassurance. The appendix shows the opposite whenever B(pneg) is large enough, sometimes over a wide range of s. The overstated parts are the "selective example" and "the one pair" framing, and the proposed fix's "broad ranges of s": at (2, 1) the range is only about 0.09 wide. The reviewer also misses the clean dividing line C.8 already proves, B(pneg) ≤ ½ ln 2, which is the more useful statement for the main text.

**Minimal fix.** In Section 5.5 (main_conf.tex line 1602; also the non-ICLR branch at lines 1616-1617, and main.tex lines 1621/1635-1636), replace "and equal scales $s_{\mathrm{neg}}=s\le10$ never blend there." with something like: "equal scales $s_{\mathrm{neg}}=s$ never blend there, at any $s$, nor whenever $B(p_{\mathrm{neg}})\le\tfrac12\log2$, but they can when $B(p_{\mathrm{neg}})$ is larger, e.g. for $s\in(1.07,5.70)$ at $B=3,2$ (Appendix C.8, F.2)." This states both sides, drops the "s ≤ 10" understatement, and adds no new results. Everything in it is already proved in C.8 or computed in F.2.


## da MN5 (minor)

**Finding.** Overgeneralisation. 'The atom-versus-blend dichotomy does not transfer' rests on two MLP types in d ≤ 2 with three to five seeds. The paper's own data-predictor parametrisation reproduces the blend with the tie-centred input and reaches it in one seed without it (B = 1, 2wc). Non-transfer may be an artefact of parametrisation or input encoding rather than an intrinsic regularity barrier.

**Verdict:** partly_confirmed (high).

**Textual check.** The headline is stated without scope, as the finding says. Section 1, lines 135-141 (main_conf.tex l.463-466, \ificlr block): "fixed-step samplers are not a reliable mitigation (Appendix F.2). The atom-versus-blend dichotomy does not transfer: the exact blend needs a Lipschitz constant of order ε−2 and standard velocity networks miss it, while trained label-noise networks leave the CIFAR-10 training images where the exact field does not (Section 7)." The bare clause "does not transfer" has no scope. Only the supporting clause narrows it to "standard velocity networks".

Most of the finding's other points are already handled elsewhere in the submission:
(i) Contribution 4, lines 090-097, is properly scoped and already discusses data predictors: "A regular network has no endpoint atom ...; in one dimension a data predictor ends at the fixed points of its prediction, and the attracting ones carry mass (Prop. D.1) ... Standard velocity MLPs in d ≤ 2 miss the blend; networks find its basin reliably only with an oracle input centred at a known tie (Sec. 7)."
(ii) The Section 6 sentence, lines 400-403, is precise: "the atom-versus-blend dichotomy does not survive regular approximation". "Regular" carries the meaning set two lines earlier by Prop. D.1(a): spatial Lipschitz bound L(t) integrable. A data predictor has velocity (x̂−x)/ε, so L(t)~1/ε, which is not integrable. That part of the finding's location (lines 400-403) needs no change.
(iii) Limitations, lines 424-425: "Learned runs use two MLP types, three to five seeds and d ≤ 2".
(iv) Table 2 (lines 390-393) shows the "data" and "velocity, oracle" columns. Section 7 (lines 434-438) reports data predictors with the oracle input.

The finding's data points are accurate. Table 19 (manuscript l.4394) gives data/plain-input counts at B=1, 2wc of 0,0,0,849,0: one seed of five. The data/oracle counts are 812-843 against an exact count of 834.

The finding misstates what the claim rests on. It does not rest only on "two MLP types in d ≤ 2":
- The atomless part is a theorem for every regular velocity field in any d (Prop. D.1(a), l.3564-3568).
- The label-noise half rests on a 35.75M-parameter U-Net on CIFAR-10, d=3072 (A.4, l.1150-1153). That U-Net run also makes the Limitations wording "d ≤ 2" inaccurate as written.

**Substantive check.** The finding is partly right on the merits.

Where it is right, the support comes more from the paper's own Appendix D than from the reviewer's empirical point. Prop. D.1(b) (l.3569-3572) shows that a 1-D data predictor ends at fixed points of g = x̂1(·,1), and the attracting ones carry open intervals of mass. So the atom side of the dichotomy can survive in the data parametrisation. Appendix D (l.3580 and l.3685-3687) states: "a predictor with bounded derivative can reproduce the threshold wc". Its example is g_w = H + (a − wb)tanh, so g_w'(0) = 1 + a − bw, which is below 1 exactly when w > a/b = wc. I checked this step: the midpoint attracts above wc and repels below it. The qualitative dichotomy (zero midpoint probability below wc, positive above) therefore needs no ε^-2 Lipschitz constant in a data predictor. Only matching the exact O(ε²) layer and its basin probability does (l.3688-3690). The unscoped Section 1 clause, justified by "the exact blend needs a Lipschitz constant of order ε−2", runs together "matching the exact blend" and "the dichotomy transferring". As a general statement it is stronger than the paper's own appendix supports.

Where the finding is wrong or weak:
(a) The "parametrisation artefact" hypothesis has little support in the data.
- Without the oracle input, the data predictor places 0.000 at 5wc for every B and on the triangle, and only 1 of 5 seeds at B=1, 2wc (Table 18, l.4357, 4364, 4371, 4377; F.2, l.4207-4209).
- With the tie-centred input, the velocity network also recovers the blend at B=1: 0.881±0.003 at 5wc. The operative factor is therefore the oracle input, which needs a known tie. The data parametrisation only makes the recovery reliable across seeds (l.4211-4212).
(b) "Input encoding rather than an intrinsic regularity barrier" is a false contrast. The paper's account is that the asinh(tx/ε²) input supplies exactly the ε^-2 spatial scale (l.3681-3682, 3690), and centring it elsewhere fails (l.4216-4218). The input is how the barrier is overcome, not evidence against it.

Net: the Section 1 headline should be scoped. The Section 6 wording, the Limitations scoping and the main-text treatment of data predictors already largely cover the substance.

**Minimal fix.** 1. Scope the Section 1 sentence (main_conf.tex l.463-466). Replace it with: "The atom-versus-blend dichotomy does not transfer to regular velocity fields, which have no endpoint atom (Prop. D.1), and our trained networks reproduce it only with an input centred at the known tie: the exact blend needs a Lipschitz constant of order ε−2 and standard velocity networks miss it, while trained label-noise networks leave the CIFAR-10 training images where the exact field does not (Section 7)." This costs about one line.
2. Add one clause to the Section 6 sentence (l.1731-1733): "although a bounded data predictor, which is not regular in this sense, can carry atoms and reproduce the threshold wc (Appendix D)". This brings the counterexample the paper already proves into the main text.
3. Fix the Limitations scope (l.1936-1937), which the CIFAR-10 U-Net runs contradict. Write: "Blend runs use two MLP types in d ≤ 2 with three to five seeds; the label-noise runs add one U-Net on CIFAR-10."
No new experiments are needed. Section 6's "regular approximation" otherwise stays as is.


## da MN6 (minor)

**Finding.** Table 1 marks positive field mixtures under hard shared labels as not covered, yet the conjunction row's 'every w ≥ 0' includes w = 0. There the conjunction is an equal two-field positive mixture that charges a two-class tie (Theorem B.7(c)). So in the regime closest to deployment, a positive two-field mixture already leaves the training set. That bears directly on where the sign rule fails, and the table understates it.

**Verdict:** confirmed (high).

**Textual check.** The finding quotes the submission accurately. In Table 1 (manuscript.txt review lines 115-130; main_conf.tex l.439), the row "Positive field mixtures, e.g. label averaging, guidance w ∈ [−1, 0)" has "–" under "Hard, shared labels", and the caption defines "–: not covered" (l.110-111). In the same column, the Conjunction row (l.125-128) reads "a two-class tie has positive probability for every w ≥ 0; no global result (Thm. B.7)". Eq. (11) in Sec. 5.5 (l.302-308) defines the conjunction as (1+w)(1/K)Σ_k v_{c_k} − w v_unc. At w = 0 this is the plain equal-weight average of the class fields, which is a positive field mixture. Theorem B.7 (appendix l.1611-1624) is stated for "w ≥ 0", and part (c) concludes that a two-class conjunction at a tie z = (a+b)/2 with nn(z) = {a, b} "has Pr(X1 = z) > 0 for every w ≥ 0". The submission never connects these two cells. Sec. 5.5 (l.312-317) restates B.7(c) "for every w ≥ 0" without saying that w = 0 is class-label averaging. The intro (l.088-090) says "under hard conditioning (h = 0) a fixed average of two fields already blends, and with shared labels the conjunction charges a tie for every w ≥ 0". That covers the point only by implication, and the table cell still says "not covered". The table is identical in the extended version (supplementary l.143), and the only "class label" mentions are the caption, l.1610 and l.1612. So the point is not handled anywhere explicitly.

**Substantive check.** I worked the w = 0 case myself, and it holds. At w = 0, the field in τ time is ẋ = Σ_k λ_k m_{p_k} − x, where p_k is the class prior on S_k. Near z, each class posterior mean m_{p_k} is within e_S(t) ∝ exp(−t²Δ_S/4ε²) of a_{j_k}, the unique nearest atom of S_k to z. So (1/2) d/dτ |x−z|² ≤ −|x−z|² + |x−z| e(t). After some t1, a ball around z is forward invariant and its points converge to z. The flow map up to t1 is a diffeomorphism, so the set of sources converging to z is open and nonempty, and a Gaussian source gives it positive mass. The full proof in the supplement (l.1722-1750, Step 3) treats general w ≥ 0. With w = 0 the w·η(t) term vanishes and the argument goes through unchanged. Because nn(z) = {a, b} with a ≠ b, z is at distance |a−b|/2 > 0 from every atom, so it is an off-atom blend. The finding's main claim is therefore correct: under hard shared labels, a positive average of two class fields charges an off-atom point. That is not "not covered": B.7 covers it locally. In fact B.7(b) at w = 0 goes further and charges virtual atoms Σλ_k a_{j_k} in their cells for any weights λ. One caveat on the framing. The phrase "bears directly on where the sign rule fails" overstates the stakes. Contribution 1 scopes the sign rule to positive priors (l.096-097). The same table row already shows that hard identifying-label averaging blends (the weighted average of the atoms, every source), and l.088-089 says h = 0 averages blend. So no stated claim is contradicted. The issue is an inaccurate table cell and an under-reported consequence in the regime the paper itself calls closest to deployed CFG (l.083-086). It is not a broken theorem.

**Minimal fix.** In Table 1 (main_conf.tex l.439), replace the "–" in the mixtures row, Hard-shared-labels cell, with something like "class-label averaging (the conjunction at w = 0): a two-class tie has positive probability; no global result (Thm. B.7(c))". Optionally, add one clause after B.7(c) in Sec. 5.5 (l.312-317): "at w = 0 this is the plain average of the class fields, so under shared labels averaging alone already charges the tie". The same change belongs in the extended main.tex table.


## da MN7 (minor)

**Finding.** The CIFAR-10 contrast compares trained label-noise networks integrated to epsilon = 1e-4 with RK4 against the exact field's t → 1 limit ('where the exact field ends on an image'). The exact field is not evaluated at the same cutoff and integrator, so the contrast confounds learned-field error with truncation. Appendix A.4 concedes the confound; the main text does not.

**Verdict:** partly_confirmed (high).

**Textual check.** The omission the finding describes is real, but the claim that the main text never concedes the confound is overstated.

What the submission says:
- §7, right column, lines 399-403: "Networks trained with label noise match the second moment of the label-noise reference in d = 2, not on CIFAR-10. Sampling with label noise and no composition, they leave 0.168 (h = 4) and 0.276 (h = 6) of the samples off the training images, where the exact field ends on an image."
- Intro, lines 139-141: "trained label-noise networks leave the CIFAR-10 training images where the exact field does not (Section 7)."
- Neither passage gives the cutoff ε = 10^-4, the integrator (RK4) or the off-support criterion. Those appear only in Appendix F.1 (lines 3776-3779: "integrated with RK4 to ε = 10−4 ... off-support unless its nearest training image is at most 1/3 as far as the second nearest").
- Appendix A.4 (lines 1179-1182) carries the caveat: "These fractions and the copy shares of Section 7 combine learned-field, truncation and discretisation effects and do not identify a limiting support."

Where the finding goes too far: the main text does concede this confound, in general form. The intro paragraph "What the answer changes" (p. 2, lines 100-106) says that label noise "leave[s] it on the training set, and a reduction of copying they bring in a trained sampler comes from the fit, the finite cutoff or the discretisation, which we do not separate." That sentence covers exactly the CIFAR label-noise result. The DA report itself notes this paragraph (da.phase2.md line 117). What is missing is a link from the §7 sentence to that caveat, and the cutoff at which the 0.168 and 0.276 fractions were measured. §8 Limitations discusses finite-cutoff mass only for the w = 0 label average.

**Substantive check.** The finding says the contrast confuses learned-field error with truncation. Worked through, that confound is essentially zero, so the criticism fails on the merits.

1. The exact field at ε = 10^-4 needs no simulation. The setup fixes X0 ~ N(0, I_d) and X_t = (1−t)X0 + tX1, with ε = 1−t (lines 168-173). The exact label-noise field at condition y is v_{p^(h)(y)} of eq. (3). It is the marginal field of the coupling I ~ p^(h)(y), X1 = a_I, so its flow from π0 has the time-t law Σ_i q_i N(t·a_i, ε² I_d).
   - At ε = 10^-4, a sample is x = t·a_i + εZ, so |x − a_i| ≤ ε(|Z| + |a_i|).
   - With d = 3072 and pixels in [−1, 1]: |Z| ≈ 55, |a_i| ≤ 55, so |x − a_i| ≈ 0.01.
   - The second-nearest image is at the inter-image distance, which is of order 10 on this scale.
   - The distance ratio is therefore about 10^-3, far below 1/3. Reaching the off-support region would take a Gaussian deviation of about 10^4 standard deviations, probability around exp(−10^8).
   - So by the paper's own criterion, the exact field's off-support fraction at the same cutoff is 0 to any meaningful precision. "Where the exact field ends on an image" is equally true at ε = 10^-4. The comparison is not confounded by truncation on the exact side.
   - The only exception would be exact duplicates among the 2000 training images, and they would affect both fields equally.

2. Truncation on the learned side is also negligible. The U-Net regresses U = X1 − X0, so its outputs are bounded, of order |a − x0| ≤ about 110. Integrating further from 1−ε to 1 moves a sample by at most ε·sup|v_θ| ≈ 0.01. That cannot cross the 1/3-ratio boundary, which lies several units away. The appendix's word "truncation" is therefore overly cautious for this network.

3. What does remain unseparated is learned-field error versus RK4 discretisation of the network. Both belong to the trained sampler, and §7 contrasts the trained sampler ("Sampling ..., they leave") with the exact field. That is a legitimate contrast, and the p. 2 sentence already says the fit, cutoff and discretisation shares are not separated.

What survives is a presentation point: the main text reports 0.168 and 0.276 without the cutoff they were measured at, and does not say that the exact field at that same cutoff gives zero. That is a minor clarity issue, not a confound.

**Minimal fix.** In §7, change the sentence to read: "...they leave 0.168 (h = 4) and 0.276 (h = 6) of the samples off the training images at ε = 10^-4 (RK4; criterion of Yoon et al.), where the exact field, whose law at that cutoff is Σ_i q_i N(t a_i, ε² I_d), puts all but a negligible fraction within ε√d ≈ 0.006 of an image." Optionally add a pointer to the p. 2 caveat ("the share due to fit versus discretisation is not separated"). The intro needs no change, because its p. 2 paragraph already carries the fit/cutoff/discretisation caveat.

Optionally, in Appendix A.4, replace "learned-field, truncation and discretisation effects" with "learned-field and discretisation effects (truncation at ε = 10^-4 moves a bounded-velocity sample by at most ε·sup|v|, and the exact field at that cutoff is on-support)".
