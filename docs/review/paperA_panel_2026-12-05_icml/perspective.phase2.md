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
trigger: "Practical or interdisciplinary implications are stated with scope caveats that exist but are placed mainly in appendices or are vague"

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

### Reviewer Identity
Peer Reviewer 3 (perspective seat): an ML privacy and security researcher who works on training-data extraction, replication and membership inference in deployed diffusion and flow models, reading from the data holder's side. I did not verify the dynamical-systems proofs. I may undervalue a purely theoretical characterisation that has no immediate deployment consequence.

### Overall Recommendation
Minor Revision (perspective seat only; I score D4 alone).

### Confidence Score
4. Confidence is an uncertainty and scope disclosure only.

### Calibration Status
`NOT_CALIBRATED`

### Criterion-Bound Judgements
| Dimension / criterion | Criterion source | Judgement | Evidence anchors | Rationale | Uncertainty or scope limit | Decision bearing? |
|---|---|---|---|---|---|---|
| D4 cross_disciplinary_relevance | sprint contract D4 plus my Phase 1 scoring plan (criteria_binding_unavailable) | PARTLY_MEETS | W1, W2, W3, W4 below | Most caveats are in the main text and are clear. The "worst-case reference" framing and the fixed-step reassurance go further than the paper's own evidence, and the most privacy-relevant empirical result (SSCD) appears only in an appendix | I did not rerun any experiment | yes: it sets my D4 warn |

### Summary Assessment
The paper characterises where the exact conditional flow-matching field ends under label noise, mixtures, guidance and three-field conjunction. It shows that only the conjunction can send positive mass to a blend of two training records. Read from the privacy side, the paper is unusually careful. The main text says early and often that its results concern the regression target and not a trained sampler. It says that B has no analogue for class or text conditioning and is not estimated. It also gives a dual-use paragraph. These caveats are well placed for an outside reader.

Three practical messages go further than the evidence. First, the exact field is offered to a data holder as a "worst-case reference". Yet Section 6 gives no bound that links a trained field to it. The paper's own CIFAR-10 runs also show trained label-noise networks producing off-support, blend-like samples that the exact field excludes under label noise. So the exact field is not a worst case for that leakage mode. That result, the most relevant one for this community, appears only in Appendix F.1. Second, the Impact Statement draws comfort from fixed-step samplers missing the blend basins. Appendix F.2 shows that whether they miss them depends on the floating-point coding. Third, the leakage reading of a blend and the endpoint-noise remarks are correct in outline but loose in detail. All of these can be fixed by rewriting text; none requires new theory.

### S1: Scope caveats are placed where a privacy reader will see them
The introduction, the Limitations section and the Impact Statement all separate exact-field statements from statements about trained samplers. They say plainly that trained image networks do not follow the reference. This is the main defence against the misreading I was asked to check for, and it is mostly in place.
**Evidence Anchor**: text: §1 "What this means in practice. Everything here concerns"

### S2: A real dual-use and data-holder discussion
The Impact Statement names the dual use: stronger guidance concentrates on fewer records, and composition thresholds say which pairs of conditions blend which records. It also says that ranking records needs the query, the bandwidth and the labels, for an adversary as well as for a data holder. This is the kind of threat-model statement privacy readers look for.
**Evidence Anchor**: text: Impact Statement "results also have a dual use"

### S3: A perceptual copy-detection check, not only pixel ratios
The authors recognise that a pixel-ratio criterion can call a sample new when a perceptual test would call it a copy. They add an SSCD check with Wilson intervals, and they show that a pair's pixel average is itself flagged as a copy of its nearer endpoint. This is an honest and useful negative result about the evaluation criteria.
**Evidence Anchor**: text: App. F.1 "Most off-support samples are thus copies of one training image under a perceptual criterion"

### S4: The sign rule is easy to interpret for auditors
Proposition 5.5 can be read as follows: a two-record blend needs composed conditions that conflict at a tie, together with a subtracted intermediate field. This kind of condition-level rule can guide red-teaming of compositional prompts, even though it is proved only for the exact field.
**Evidence Anchor**: equation: Prop. 5.5, Eq. (13)

### W1: "Worst-case reference" is not substantiated, and the paper's own CIFAR-10 evidence points the other way for blends
**Problem**: Section 1 addresses the results to "a data holder who evaluates the exact field as a worst-case reference", and Appendix A.1 repeats this. A worst-case claim needs some ordering: the trained sampler should leak no more than the reference. Section 6 says that no near-exact-field or finite-cutoff bound is given. Appendix F.1 also reports that trained label-noise U-Nets leave 0.155–0.281 of samples off-support. In SSCD space, 0.170 of those off-support samples are nearer a pair's pixel average than either endpoint. That is a blend-type output from an intervention that, for the exact field, "only reweights". For blend-type leakage, then, the trained model is outside what the exact field allows, not inside it. This result does not appear in the main text, whose Section 7 says only that CIFAR-10 networks do not match the second moment.
**Evidence Anchor**: text: App. A.1 "field returns for any label as a worst-case reference"
**Why it matters**: A privacy reader will take "worst case" in its usual sense, as an upper bound on risk. They may then use the exact-field ranking as a conservative audit and miss blend-type leakage, which the paper's own trained models show.
**Suggestion**: Replace "worst-case" with "idealised" or "memorising-limit" reference. State in Section 7 or Section 8 (one or two sentences) the off-support fraction and the SSCD blend-like share, and say that trained label-noise samplers produce blend-like outputs the exact field excludes.
**Severity**: Major
**Confidence**: 4 — core expertise: replication evaluation and threat-model framing

### W2: The Impact Statement's fixed-step reassurance depends on the numerical coding
**Problem**: The Impact Statement and Section 1 say the blend basins "needed stiff integration that fixed-step samplers do not provide". They add that fixed-step explicit samplers left the tie in the positive control. Appendix F.2 shows the opposite in another coding. With the field coded in logits, fixed-step RK4 lands sources at the midpoint at fractions 0.049, 0.410 and 0.988, which match the exact basin probabilities. The authors call this a rounding effect. The ejection appears only in the blow-up coordinate, and it also changes under translation of the atoms.
**Evidence Anchor**: text: App. F.2 "This agreement is a rounding effect."
**Why it matters**: From a data holder's view, an output at the midpoint is a blend whatever the reason it got there. Whether a deployed sampler with a given precision and parameterisation lands there is an implementation question the paper has not settled. Presenting it as a reason for lower risk reassures the reader in a direction the evidence does not support.
**Suggestion**: In the Impact Statement and Section 1, say that whether fixed-step samplers reach the blend depends on the parameterisation and floating-point representation, citing both outcomes in Appendix F.2. Drop the implication that fixed-step sampling mitigates the risk.
**Severity**: Minor
**Confidence**: 4 — direct reading of the reported positive control; numerical analysis is adjacent to my expertise

### W3: The positive-prior regime is not connected to any deployed conditioning setting
**Problem**: The paper says honestly that B comes from a Gaussian label kernel, has no direct analogue for class or text conditioning, and is not estimated for any deployed sampler. The only realised instance is the authors' CIFAR-10 inpainting with the top half of the image as the label. For a privacy reader, it is then unclear which deployed systems the regime describes. Candidates include image-conditioned restoration, inpainting or super-resolution with noise augmentation, and subject-specific personalisation.
**Evidence Anchor**: text: App. A.1 "which has no direct analogue for class or text conditioning"
**Why it matters**: The data-holder use case is actionable only where identifying, noised labels exist. Without named settings, the practical reach of both the positive message (blends need composition) and the negative one (these knobs carry no guarantee) is hard to judge.
**Suggestion**: Add one sentence naming deployed settings that do fit the regime (conditioning on per-record signals with noise augmentation), and one that does not (class or text CFG). If possible, give the B implied by the CIFAR-10 setting at the bandwidths used.
**Severity**: Minor
**Confidence**: 3 — adjacent field: knowledge of deployed conditioning pipelines

### W4: The leakage reading of a blend is underdeveloped in the main text
**Problem**: The main text says only that an exact blend copies neither record under (ℓ2, δ)-extraction "yet it may reveal both", and points to Appendix A.1. That a midpoint is not an extraction under a ratio criterion follows directly from how the criterion is built: an equidistant point always fails a nearest-to-second-nearest ratio test. It is a blind spot of the criterion, not evidence of safety. Appendix F.1 shows that SSCD at threshold 0.5 flags the pixel average of 97% of pairs as a copy of the nearer endpoint. The reconstruction aj = 2z − ai needs only one record and the pairing.
**Evidence Anchor**: text: App. A.1 "a blend is not a copy of either record"
**Why it matters**: A reader who checks only the main text may conclude that blends are benign under standard extraction metrics. The paper's own evidence says standard metrics either miss them by construction or count them as copies.
**Suggestion**: In Section 1 or Section 8, state in one sentence that ratio-based extraction criteria cannot flag exact midpoints by construction, and that perceptual descriptors flag them as copies of an endpoint.
**Severity**: Minor
**Confidence**: 4 — core expertise: extraction criteria

### W5: The endpoint-noise recovery rate is loosely stated
**Problem**: Appendix A.1 says repeated queries recover the source record "to error of order ρ/√M". That holds per coordinate. In Euclidean norm the error is of order ρ√(d/M), and under label noise successive queries return different records with probabilities pi(y), so recovery first needs a clustering step. The qualitative conclusion is correct: endpoint noise is not a privacy mechanism, and formal guarantees need DP training.
**Evidence Anchor**: text: App. A.1 "a smoothed bootstrap whose source record M repeated queries recover to"
**Why it matters**: Privacy readers will check the rate. The dimension factor and the mixture of records change how many queries an attacker needs.
**Suggestion**: State the norm and the dimension dependence, and note the clustering step.
**Severity**: Minor
**Confidence**: 3 — standard Gaussian averaging; I did not check Prop. E.1's proof

### W6: The SSCD threshold is used outside its calibrated regime
**Problem**: SSCD is applied to 32×32 CIFAR images upsampled to 224, with a cosine threshold of 0.5. The descriptor and the usual thresholds were calibrated on full-resolution natural images. That 97% of pair averages are flagged as copies suggests the threshold is permissive at this resolution, which also inflates the 0.715–0.752 copy shares.
**Evidence Anchor**: text: App. F.1 "count a sample as a feature-space copy when its cosine similarity to a"
**Why it matters**: The headline "most off-support samples are copies" depends on that threshold.
**Suggestion**: Report the shares over a range of thresholds, or calibrate the threshold on held-out CIFAR-10 images that are not in the training draw.
**Severity**: Minor
**Confidence**: 3 — hands-on SSCD use, though not at CIFAR resolution

### W7: The analysis script for the off-support pass was not kept
**Problem**: The pass that produced Table 9's near-target fractions was run with a script that was not kept. The replacement script reproduces the nearest-neighbour distances, but the manuscript does not say that it reproduces the Table 9 fractions themselves.
**Evidence Anchor**: text: App. F.1 "The analysis script of this pass was not kept"
**Why it matters**: Table 9 underpins the main-text claim that off-support samples are not near pair midpoints. Practitioners who reuse the protocol need the exact computation.
**Suggestion**: Regenerate Table 9 with the kept script and state whether the values match.
**Severity**: Minor
**Confidence**: 4 — direct reading

### Detailed Comments

#### Assumption Audit
- Explicit assumptions: identifying labels, priors positive on a common finite support, fixed N, the linear interpolant, constant composition weights. All are stated in the main text.
- Implicit assumptions: that the exact field brackets trained-sampler risk from above (W1); that deployed numerics resemble the stiff or fixed-step arms studied (W2); that a ratio-based extraction criterion is the right yardstick for blends (W4).
- Paradigmatic: the paper treats memorisation as endpoint support. Privacy practice also looks at near-copies within δ. Section 6 already notes that an atomless law can still sit within δ of the atoms; this is good.

#### Cross-Disciplinary Connections
- Leakage from blends is close to reconstruction attacks that use auxiliary knowledge of one record. Framing aj = 2z − ai as an attack with a stated adversary model (knowledge of ai and the pairing) would make it legible to the security community.
- Membership inference on flow matching is cited in Appendix A.2 only. One sentence in the main text on whether reweighting by pi(y) affects membership signals would help.

#### Practical Impact
- Real-world use: limited to identifying-label conditioning (W3). The negative message ("no guarantee") is sound as a statement about the target. Its practical weight depends on W1.
- Stakeholders: data holders and auditors. Appendix A.1 rightly says a black-box auditor cannot use the ranking.

#### Broader Implications
- The dual-use paragraph is adequate. With W2 fixed, it will not under-state risk.

### Cross-Disciplinary Reading Recommendations
- Carlini et al. (2023) and Somepalli et al. (2023) are already cited. Pizzi et al. (2022) SSCD is already cited. I add no new references.

~~~yaml suggested-references
[]
~~~

### Questions for Authors
1. What ordering, if any, justifies "worst-case": is there a sense in which a trained field leaks no more than the exact one?
2. For the CIFAR-10 setting, what B do the bandwidths h = 4, 6 imply for typical tied pairs?
3. Under which floating-point coding would a production sampler (fp16 or bf16 velocity in data coordinates) behave: the logit coding that lands at the midpoint, or the blow-up coding that ejects?

### Minor Issues
- The SSCD numbers and Table 9 concern label-noise sampling, not composed sampling. Saying so in the Section 7 sentence that cites Table 9 would prevent conflation with the composition blends.
