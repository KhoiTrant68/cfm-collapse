contract_role: perspective

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: warn
trigger: "Cross-disciplinary framing that is broadly supportable but imprecise"

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

Perspective Review Report (Peer Reviewer 3). I read the paper as a privacy and security researcher: for what it lets a data holder, an external auditor or an adversary conclude, and for whether the replication measurements answer the questions the text attaches to them. I do not assess the proofs or the convergence literature. Page and line references are to the venue page numbers and review line numbers in manuscript.txt; where the main text is two-column, the line number labels the row.

### Reviewer Identity
Privacy and security researcher on training-data memorisation in generative models: training-data extraction and membership-inference attacks on diffusion models, copy-detection-based replication audits, and differentially private generative training. I bring the threat-model and measurement standards of the security literature rather than those of ML theory.

### Overall Recommendation
Minor Revision, judged from the privacy and measurement perspective only. W1 is the item I most want addressed: it changes how the paper's message on memorisation reads to a privacy audience, and it needs rewriting in several places (Section 1, the Impact Statement, Appendix A.1), but no new theorem.

### Confidence Score
3. Leakage semantics, threat models and replication measurement are my core expertise. The ODE analysis that carries the formal results is outside it, and I take the theorems as stated.

### Calibration Status
`NOT_CALIBRATED`

### Criterion-Bound Judgements

| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D4: leakage semantics (do blends count as harm; neither guarantee nor attack recipe) | Contract D4; Configuration Card #4, focus 1 | PARTLY_MEETS | see S1, S3, W1, W3 | Leakage is defined operationally, and the text reads as neither a guarantee nor an attack recipe. But "only reweight" is read against an aggregate copy rate rather than per-record exposure, and in the main text the harm status of a blend is implicit. | My reading of per-record exposure rests on Theorem 4.2 as stated | yes: drives the D4 warn |
| D4: replication measurement (criteria, thresholds, calibration, intervals) | Contract D4; Configuration Card #4, focus 2 | PARTLY_MEETS | see S4, W4, W5 | A copy-descriptor cross-check is calibrated on held-out images. But "off the training images" names the complement of a relative-distance test, and the pair-average statistic has no non-member null. | The supplementary material has intervals and a threshold sweep that the submission does not show | yes: wording and two cheap controls |
| D4: claims for data holders, auditors and mitigations; deployment assumptions | Contract D4; Configuration Card #4, focus 3 | PARTLY_MEETS | see S2, S5, W2, W6 | Deployment gaps (unmeasured B, shared labels, trained networks not following the reference) are stated plainly, and the endpoint-noise and private-training remarks are correct. But the adversary-knowledge sentence implies a barrier, and duplication is not connected to the thresholds. | Deployed-system behaviour is untested by design | partly: W2 and W6 are fixable in text |
| D4: accessibility of definitions to adjacent-field readers | Contract D4 | PARTLY_MEETS | see W7 | The terms table maps the theory terms but omits leak, copy, replication, memorisation and off-support, which are defined in scattered places. | none identified | no: presentation only |

### Summary Assessment
The paper characterises where the exact conditional flow-matching field ends under label noise, mixtures, guidance, schedules and compositions. It proves that, with strictly positive priors, these only reweight the training atoms unless three or more fields are combined with a subtracted intermediate one, as in the compositional conjunction above an explicit threshold. Learned networks and CIFAR-10 experiments show that the dichotomy does not transfer to trained samplers.

From a privacy standpoint the manuscript is unusually careful. It defines leakage, disclaims both attack and defence, says that the log-odds that set its thresholds have no measured deployed value, warns that an atomless learned law is no evidence against replication, notes that endpoint noise is averaged away by repeated queries, and points to private training for guarantees. It reads as neither a privacy guarantee nor an attack recipe.

The main weakness is the leakage semantics of "only reweight". The claim that copy reductions in trained models do not come from the target holds for an aggregate copy rate. It does not hold for the per-record exposure that membership and extraction audits measure, and which the paper's own exact-match membership test equates with the label weights. Smaller issues: an adversary-knowledge sentence that reads as an obscurity barrier; no explicit threat model; and replication wording ("off the training images", the pair-average statistic) that outruns its instruments. All are fixable in text with two inexpensive controls, hence Minor Revision from my seat.

### S1: The privacy framing is explicitly neither a guarantee nor an attack
The Impact Statement defines leakage operationally (a sampler returns a record, a copy, or a point from which it can be reconstructed), states that the results are neither an attack nor a defence, and frames the answer for sensitive data as a negative one: these interventions give no guarantee. It does not suggest that anything here protects data. The dual-use remark about composition thresholds is immediately qualified by the observation that trained networks miss the blends. This is the calibration I would ask for, and it is rarely this explicit in theory papers.
**Evidence Anchor**: text: Impact Statement, p. 9, line 456, "The results are neither an attack nor a defence"

### S2: Deployment gaps are stated, not hidden
The paper says it knows of no deployed pipeline that averages, guides or composes per-record noised labels, so its thresholds have no measured deployed value. It says the regime is not classifier-free guidance on shared labels, and (Appendix A.1) that B has no direct analogue for class or text conditioning. For a data holder or auditor, this marks clearly where the results stop.
**Evidence Anchor**: text: Section 1, p. 2, lines 078–081, "deployed pipeline that then averages, guides or composes" and "thresholds have no measured deployed value"

### S3: An atomless learned law is correctly not treated as evidence of privacy
Proposition D.1 (regular networks have no endpoint atoms) could easily be misread as "trained samplers cannot return exact copies, hence are safe". Section 6 blocks that reading: an atomless law can put almost all its mass within any distance of the atoms, which is what replication criteria measure.
**Evidence Anchor**: text: Section 6, p. 8, lines 403–404, "Nor is an atomless" and "law evidence against replication"

### S4: The pixel-distance criterion is cross-checked with a calibrated copy descriptor
Appendix F.1 recognises that a pixel criterion can call a perceptual copy new, and re-scores the off-support CIFAR-10 samples with SSCD. The cosine threshold is calibrated against a held-out null (the largest cosine of test images to each training draw), and the share is reported at the 95% and 99% null quantiles, with the on-support samples as a positive control (0.999 and 1.000 copies). This is the right instrument family, and the authors used it against their own headline.
**Evidence Anchor**: text: Appendix F.1, p. 70, line 3795, "Pixel distance can call a sample new that a perceptual test would call a copy"

### S5: The endpoint-noise remark gets the repeated-query argument right
Appendix A.1 quantifies why output perturbation without accounting does not hide a record: repeated queries recover the source record to error of order rho times the square root of d/M. It sends the reader to private training for formal guarantees rather than presenting noise as a defence. This matches the security view that per-query noise is undone by averaging.
**Evidence Anchor**: text: Appendix A.1, p. 16, line 862, "source record M repeated queries recover to Euclidean error of order"

### W1: "Only reweight" is read against an aggregate copy rate, not against per-record exposure
**Problem**: The paper's message for memorisation research is this. Label noise, label averaging, guidance with w between −1 and 0, and bounded nonnegative schedules leave the target on the training set. So a reduction of copying they bring in a trained sampler "comes from the fit, the finite cutoff or the discretisation" (Section 1, p. 2, lines 099–106), and the Impact Statement says such a reduction does not come from the limiting regression target.

That is correct if copying means the aggregate share of outputs that copy some training record: this share is 1 in the limit for every intervention in the class. It is not correct for the per-record quantities that privacy audits measure. By Theorem 4.2, at a record's own label y_i the label-noise field returns a_i with probability p_i^(h)(y_i) < 1, where hard conditioning returns it with probability 1. It also returns neighbouring records, which hard conditioning never returns there. Appendix A.1 itself identifies p_i^(h)(y) as the one-query true-positive rate, at zero false-positive rate, of an exact-match membership test. So within the paper's own model, label noise lowers per-record membership exposure at the level of the target and spreads it to neighbours.

The paper also uses the per-record reading elsewhere. The dual-use paragraph treats guidance that "concentrates the endpoint law on fewer records" as consistent with reports that guidance raises memorisation. Reweighting is thus risk-relevant when it concentrates and risk-neutral when it spreads.
**Evidence Anchor**: text: Impact Statement, p. 9, lines 469–471, "our result says only that such a reduction" and "does not come from the limiting regression target"
**Why it matters**: A privacy reader will take "only reweight" to mean these interventions are irrelevant to privacy at the level of the target, and will take the attribution to fit, cutoff or discretisation as established. Under the per-record metrics that dominate membership-inference and extraction evaluation (true-positive rate at low false-positive rate, per-record extraction rate), reweighting is exactly what changes. The attribution is established only for an aggregate metric of the kind used in the cited copy-reduction study, and the text never says which metric it means.
**Suggestion**: Name the metric in "What the answer changes", in the Impact Statement and in Appendix A.1. The target fixes the support, so the limiting aggregate copy rate is 1 for every intervention in the class. Per-record exposure is set by the endpoint weights: p_i^(h)(y) under label noise, and weights that are not identified under the other interventions (Theorem 5.1). Report a per-record exposure summary where the ingredients already exist: max over i of p_i^(h)(y), or the n_eff already given in Tables 10 and 11 (2.6 at h = 4 on CIFAR-10 means exposure at a query falls on effectively about 2.6 records). Reword the dual-use sentence so that concentration and spreading are treated symmetrically. No new theorem is needed.
**Severity**: Major
**Confidence**: 3 — core expertise in membership-inference and replication metrics; I rely on Theorem 4.2 as stated and do not assess the authors' intended scope beyond the text

### W2: The data-holder and adversary sentences imply a knowledge barrier that the paper's own membership test does not need
**Problem**: The Impact Statement says that which record the exact field returns, and with which probability, follow from the query, the bandwidth and the training labels. It then says a data holder needs all three to rank the records, "and so would an adversary". Appendix A.1 adds that the data holder "alone has them", and that "an external auditor with black-box access cannot use it" (p. 16, line 871).

Read with security conventions, this is an obscurity argument, and it does not hold inside the paper's own model:
- (i) In the identifying-label regime the label is record content; in the CIFAR-10 experiments it is the top half of the image. An adversary targeting record i therefore holds y_i.
- (ii) The exact-match membership test of Appendix A.1 needs only a_i and sampling access. It needs neither h nor the other training labels.
- (iii) Endpoint frequencies can be estimated by repeated sampling (the generate-and-filter approach of the cited extraction work), so ranking by observed frequency needs no closed form.
- (iv) The one-query rate p_i^(h)(y) becomes 1 − (1 − p_i^(h)(y))^Q after Q queries.
**Evidence Anchor**: text: Impact Statement, p. 9, lines 474–476, "a data holder needs all three to rank the records, and so" and "would an adversary"
**Why it matters**: The sentence can be read as a reason why outsiders cannot assess or exploit per-record risk. That is the kind of reassurance the paper otherwise takes care not to give, and auditors may cite it to that effect.
**Suggestion**: Separate two things. Computing the closed-form ranking needs the query, h and all training labels. Testing for or estimating exposure needs only a candidate record and query access. State the multi-query amplification. Qualify "who alone has them" and the black-box auditor sentence: black-box auditors cannot use the closed form, but they can estimate the same frequencies empirically.
**Severity**: Minor
**Confidence**: 4 — core expertise: membership-inference and extraction threat models

### W3: The main text states no threat model and leaves the harm status of a blend to the appendix
**Problem**: The Impact Statement names data holders, adversaries and mitigations without saying what any party can access (white-box exact field, black-box sampler, control over conditions and guidance weight), what it knows (h, labels, B) or what it wants (membership, extraction, reconstruction of a second record). It counts blends among the outcomes that give no guarantee against replication, and calls fixed-step sampling "not a reliable mitigation", which presupposes that a blend is a harm to be mitigated. Only Appendix A.1 says that whether a blend leaks depends on the criterion, and works through the ratio criterion, copy descriptors and the reconstruction of a second record from the midpoint and the first. The natural threat model for the identifying-label regime is not named: an adversary who knows part of a record (its label, here half an image) and lets the sampler complete it, as in inpainting-based reconstruction.
**Evidence Anchor**: absence: Impact Statement and Sections 1, 7, 8 — expected a stated adversary model (access, knowledge, goal) and a stated harm criterion for blends; checked Impact Statement, Sections 1–9, Appendix A.1, Appendix A.2, Table 3
**Why it matters**: Without a threat model, a security reader cannot place statements such as "the composition thresholds indicate which pairs of conditions blend which pairs of records" as risk or non-risk. The mitigation sentence also sits uneasily with the criterion-dependence that Appendix A.1 states.
**Suggestion**: Add two or three sentences to the Impact Statement:
- (a) an idealised adversary model: sampling access to the exact field at chosen queries, optionally holding one record;
- (b) the replication criteria under which a blend counts as leakage, in one sentence drawn from the A.1 bullet;
- (c) the note that the identifying-label regime is the partial-record reconstruction setting, so p_i^(h)(y) is the success probability of an idealised inpainting reconstruction.
**Severity**: Minor
**Confidence**: 4 — core expertise: threat modelling for generative-model privacy

### W4: "Off the training images" names the complement of a relative-distance memorisation test, and most of its hits are perceptual copies
**Problem**: Section 1 (p. 3, lines 138–141) and Appendix A.1 say that trained label-noise networks leave the CIFAR-10 training images where the exact field does not. Section 7 gives the shares as 0.168 (h = 4) and 0.276 (h = 6). The instrument (Appendix F.1) calls a sample off-support unless its nearest training image is at most a third as far as the second nearest, the Yoon et al. (2023) memorisation test. That test is relative: it depends on the second-nearest distance, so a slightly perturbed copy in a dense neighbourhood or near a near-duplicate can fail it.

The paper's own copy-descriptor check finds that 0.715 and 0.752 of these samples are feature-space copies (0.560 and 0.571 at the 99% null quantile). By my arithmetic from the reported shares, samples that are both off-support and not copies make up roughly 5–7% of all samples at threshold 0.5, and roughly 7–12% at 0.608. No control runs the same pipeline (RK4 to a 1e-4 cutoff, the same criterion) on the exact field, where the truth is on-support, or on held-out non-member images.
**Evidence Anchor**: text: Section 1, p. 3, lines 139–140, "trained label-noise networks leave the" and "CIFAR-10 training images where the exact field does not"
**Why it matters**: To a replication auditor, "leaves the training images" means novel outputs. The measurement supports a weaker statement: the networks do not follow the exact reference. That is all the paper needs, but the stronger reading is the one the wording invites.
**Suggestion**: In the main text, rename the quantity (for example, "fail the nearest/second-nearest memorisation test") and report the joint share (off-support and not a copy) with an interval. Add two inexpensive controls: the exact field through the same integrator and cutoff (the instrument's false-novelty rate), and the CIFAR-10 test images scored against each training draw (its behaviour on non-members).
**Severity**: Minor
**Confidence**: 4 — core expertise: replication audits and copy-detection measurement

### W5: The pair-average feature-space statistic has no non-member null and is under-specified in the submission
**Problem**: Section 7 reports that 0.170 of the off-support samples are nearer in feature space to a pair average than to either image, "falling to 0.082 and 0.077 at the 99% quantile of a held-out null (Appendix F.1)". The submission's Appendix F.1 gives the 0.170 without its cosine floor, and gives neither 0.082 and 0.077 nor any interval; it defers to the supplementary material. The held-out null calibrates the copy threshold (the largest cosine of test images to the training images), not the nearer-to-average comparison, so the phrasing suggests a calibration the statistic does not have. The pixel-space analysis (Table 9) finds almost no off-support sample near a pair midpoint. The two instruments therefore point in different directions, and the text neither reconciles them nor says what the 0.170 implies.
**Evidence Anchor**: text: Section 7, p. 8, lines 404–406, "0.170 are nearer in feature space to a pair average" and "than to either image, falling to 0.082 and 0.077 at the 99%"
**Why it matters**: Privacy readers will read this number as evidence that trained networks emit two-record composites even without composition, a known replication mode in image models. That would be a substantive claim, and it cuts against the paper's message that trained networks miss blends. As it stands, the statistic cannot be interpreted.
**Suggestion**: Compute the same statistic for held-out test images against the nearest pair in each training draw, so there is a non-member baseline for "nearer to a pair average". Put its definition, the cosine floor, the 0.082 and 0.077 values and the Wilson intervals into the submission's Appendix F.1. Add one sentence saying whether the result indicates two-record composites or only that blurred samples sit nearer to blurred averages in descriptor space.
**Severity**: Minor
**Confidence**: 4 — core expertise: copy-descriptor calibration

### W6: Duplication and deduplication, the main levers in deployed replication, are not connected to the thresholds
**Problem**: The paper merges coincident atoms by adding their weights, and Appendix A.1 notes that a blend of two near-duplicates is a copy of both. It does not draw the consequence for its own sign rule. In deployed systems, duplicated records are the ones most often replicated, and deduplication is the standard mitigation. In the exact-field model, record multiplicity shifts every field's restricted log-odds at a tie, including the unconditional field's: with multiplicities k_a and k_b, the unconditional log-odds is half of log(k_a/k_b).

By my reading of Proposition 5.5(a), the conjunction can still blend that tie only if the subtracted unconditional field stays strictly between the two conditions' log-odds. Duplication can therefore remove a blend. Deduplication makes the unconditional prior symmetric and puts that field at 0, which is intermediate whenever the two conditions favour different records. The CIFAR-10 pairs were chosen as similar but distinct mutual nearest neighbours, not as near-duplicates, so the case where a blend is plainly a copy was not examined. The near-duplicate control appears only in the exact-field stress test, which has no composition arm.
**Evidence Anchor**: text: Appendix A.1, p. 17, lines 890–891, "records add their weights to one atom, and a blend of two near-duplicates is a copy of both"
**Why it matters**: Deduplication is what data holders actually do. A remark on how it moves B, and with it the existence of blends, would turn the sign rule into something a data holder can reason with. It would also identify near-duplicate pairs as the data subjects for whom a two-record blend is unambiguously a copy.
**Suggestion**: Add a short paragraph, in Section 5.5 or Appendix A.1, on how multiplicity shifts the restricted log-odds and what Proposition 5.5 then says about which ties can blend. If feasible, run one composition example at a near-duplicate pair, where the blend can be scored directly as a copy.
**Severity**: Minor
**Confidence**: 3 — core expertise on the role of duplication in replication; my reading of Proposition 5.5 should be checked by the authors

### W7: Privacy terms are not mapped to the paper's instruments, and the bridge to the security literature is thin
**Problem**: Table 3 ("Terms and their usual names") maps intervention, blend, profile, label averaging and weak guidance to standard usage. It omits the terms a privacy reader needs: leak (defined only in the Impact Statement and A.1), copy (the SSCD cosine rule in F.1), off-support (the Yoon ratio rule in F.1), replication, memorisation and membership. These are defined in different places with different instruments. The related-work paragraph on replication, membership and privacy (Appendix A.2) runs to five lines. The true-positive-rate-at-zero-false-positive-rate framing in A.1 follows the low-false-positive-rate evaluation convention of the membership-inference literature without saying so. The distinction between exact support and approximate replication, which the paper handles correctly in Section 6, is not connected to the literature showing that verbatim-only notions of memorisation give a false sense of privacy.
**Evidence Anchor**: absence: Table 3 and Appendix A.2 — expected a mapping of leak, copy, off-support, replication, memorisation and membership to the instruments the paper uses, with their sources; checked Table 3, Appendix A.1, Appendix A.2, Section 2, Section 7, Appendix F.1, Impact Statement
**Why it matters**: D4 asks whether adjacent-field readers can read the definitions correctly. Here a privacy reader has to assemble them from four places, and the same word (off) carries a theoretical meaning (off the atoms) and a measured one (failing a ratio test).
**Suggestion**: Add rows to Table 3 for these six terms, each naming its instrument and threshold. Extend the A.2 paragraph by two or three sentences connecting to per-record membership evaluation and to the verbatim-versus-approximate memorisation distinction (search leads below).
**Severity**: Minor
**Confidence**: 4 — core expertise: privacy terminology and evaluation conventions

### Assumption Audit
- **Explicit assumptions**:
  - The regime is a fixed finite training set with distinct atoms, strictly positive priors on a common support (identifying labels with label noise), the exact field and the deterministic flow. The paper states these, and states that the regime has no measured deployed analogue.
  - From a security standpoint the important one is the limit t → 1. Security evaluates the output at the actual cutoff, and the paper's own Section 8 shows that at a 1e-3 cutoff and h = 0.05, 0.32 of sources lie within 0.05 of the midpoint at w = 0. It reports this honestly; it is a reminder that the limit statements are about the target, not the output.
- **Implicit assumptions**:
  - (1) Support is treated as the privacy-relevant object, so that changing weights without changing support is privacy-neutral (W1).
  - (2) An adversary must compute the weights in closed form (W2).
  - (3) Conditioning information is not itself sensitive. In the identifying-label regime the label is record content, here half an image (W3).
- **Paradigmatic assumptions**: ML theory's limit and almost-sure statements, as against security's per-record, worst-case, finite-query statements. The paper's negative message ("no guarantee") translates well across this gap. Its attributional message ("the reduction comes from elsewhere") translates only once the metric is named.

### Cross-Disciplinary Connections
- **Parallel research**:
  - Per-record membership evaluation at low false-positive rates is the standard yardstick against which the A.1 membership framing should be placed [UNVERIFIED: search lead, Carlini et al., "Membership Inference Attacks From First Principles", IEEE S&P 2022].
  - Work showing that verbatim-only memorisation filters give a false sense of privacy parallels Section 6's point that atomless is not private [UNVERIFIED: search lead, Ippolito et al., "Preventing Verbatim Memorization in Language Models Gives a False Sense of Privacy", 2023].
  - The endpoint-noise remark is an instance of reconstruction from many noisy answers [UNVERIFIED: search lead, Dinur and Nissim, "Revealing information while preserving privacy", PODS 2003].
  - Per-record, long-tail views of memorisation would sharpen W1 [UNVERIFIED: search lead, Feldman, "Does learning require memorization? A short tale about a long tail", STOC 2020].
  - To my recollection, the cited extraction study (Carlini et al., 2023) also reports inpainting-style reconstruction on CIFAR-10 models, which is the natural empirical counterpart of the paper's identifying-label regime. The authors should check this against the paper.
- **Borrowing opportunities**:
  - For data holders, the exact field supplies a white-box per-record exposure profile under label noise: the vector p^(h)(y), or n_eff. This is a useful idealised audit quantity, provided it is not presented as an upper bound for trained samplers, which the paper rightly says it is not.
  - For auditors, the composition result suggests a stress test: probe conjunctions of two conditions that favour different records at high guidance, and score the outputs for two-record composites.
- **Methodological borrowing**: Replication instruments should be calibrated with a member positive control and a non-member null, joint statistics should be reported with intervals, and several criteria should be scored on the same samples. Pixel ratio, copy descriptor and the normalised distance of the cited extraction study would together show where the instruments disagree (W4, W5).

### Practical Impact
- **Real-world application**:
  - Data holders get a correct negative result: label noise, averaging, weak guidance and bounded schedules carry no guarantee at the level of the target.
  - Mitigation designers get the right pointer: moving support needs noise, noise alone is averaged away, and formal protection needs private training.
  - Auditors get a warning not to read atomless samplers as non-replicating.
- **Implementation feasibility**: B is unmeasured in deployed systems, class and text conditioning have no direct analogue, and trained networks do not follow the reference. The direct operational use is therefore small, and the paper says so. The value is conceptual: which knobs could not, even in principle, change support.
- **Stakeholders**: The data subjects most exposed by the composition result are records at ties, that is, near-duplicates and close mutual neighbours. For near-duplicates a blend is a copy (W6). Naming them would make the dual-use paragraph concrete without making it a recipe.

### Broader Implications
- **Ethical dimensions**: Only synthetic data and public CIFAR-10 are used, and no personal data. The dual-use discussion is proportionate: it names the idealised risk and states that it is not shown for deployed samplers.
- **Social impact**: The main misreading risk runs in two directions: that these knobs are useless for privacy (W1), or that outsiders cannot assess per-record risk (W2). Both are fixable in text.
- **Future directions**:
  - Per-record exposure under composition, beyond the support question.
  - How deduplication moves B, and with it which ties can blend (W6).
  - The stochastic sampler, which the paper excludes and which is what most deployed systems and attacks use.

### Cross-Disciplinary Reading Recommendations
- The works marked [UNVERIFIED] above are search leads, not confirmed citations. I give titles as I recall them, and the authors should confirm the metadata before citing.
- Of the works this report names that the manuscript already cites, the replication criteria of Carlini et al. (2023) and Somepalli et al. (2023b), the copy descriptor of Pizzi et al. (2022) and the memorisation test of Yoon et al. (2023) are the relevant anchors for W4, W5 and W7.

~~~yaml suggested-references
- title: "Extracting training data from diffusion models"
  authors: ["Carlini, N.", "Hayes, J.", "Nasr, M.", "Jagielski, M.", "Sehwag, V.", "Tramèr, F.", "Balle, B.", "Ippolito, D.", "Wallace, E."]
  year: "2023"
  doi: null
  arxiv_id: "2301.13188"
- title: "Diffusion art or digital forgery? Investigating data replication in diffusion models"
  authors: ["Somepalli, G.", "Singla, V.", "Goldblum, M.", "Geiping, J.", "Goldstein, T."]
  year: "2023"
  doi: null
  arxiv_id: "2212.03860"
- title: "Understanding and mitigating copying in diffusion models"
  authors: ["Somepalli, G.", "Singla, V.", "Goldblum, M.", "Geiping, J.", "Goldstein, T."]
  year: "2023"
  doi: null
  arxiv_id: null
- title: "A self-supervised descriptor for image copy detection"
  authors: ["Pizzi, E.", "Roy, S. D.", "Ravindra, S. N.", "Goyal, P.", "Douze, M."]
  year: "2022"
  doi: null
  arxiv_id: "2202.10261"
- title: "Diffusion probabilistic models generalize when they fail to memorize"
  authors: ["Yoon, T.", "Choi, J. Y.", "Kwon, S.", "Ryu, E. K."]
  year: "2023"
  doi: null
  arxiv_id: null
~~~

### Questions for Authors
1. In "What the answer changes" and in the Impact Statement, which copying metric is meant: the aggregate share of outputs that copy some record, or per-record exposure? Would you state what Theorem 4.2 implies for per-record exposure at a record's own label?
2. What adversary model do the Impact Statement's data-holder and adversary sentences assume (access, knowledge, goal)? Under that model, does the exact-match membership test of Appendix A.1 require h or the other training labels?
3. Can you report the share of CIFAR-10 samples that are both off-support under the ratio test and not copy-descriptor copies, with intervals? Can you also apply the same ratio test to exact-field samples and to held-out test images?
4. What share of held-out non-member images is nearer in descriptor space to a training pair's pixel average than to either image of the pair?

### Minor Issues
- Section 7 points to "Appendix F.1" for the values 0.082 and 0.077, but the submission's Appendix F.1 does not contain them. Either add them or point to the supplementary material.
- Appendix A.1: state that the zero false-positive rate of the exact-match test assumes exact arithmetic and no duplicated non-member, and name the query used (the record's own label).
- Impact Statement: "the answer they give for sensitive data is negative" could say "for sensitive data, the answer is that these interventions give no guarantee", to avoid reading "negative" as "harmful".
- Section 7 and Appendix F.1: the off-support fractions use sample standard deviations while the rest of Appendix F uses population values. This is disclosed; one consistent convention would help.
