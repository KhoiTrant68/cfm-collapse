## Arithmetic Receipts

### AR1
procedure_id: grim
evidence_anchor: table: Table 10 (p. 76), column fail ratio test, row h = 4, lower end of the printed range 0.155–0.177
reported_inputs: Table 10 caption "Fail ratio test: fraction of the 768 samples per network" and "ranges over three seeds"; row h = 4, fail ratio test "0.155–0.177"; value transcribed 0.155 with N = 768
assumptions: per Table 9 each sample passes or fails the ratio test, so one network's fail-ratio-test fraction is an unweighted mean of 768 binary (0/1) items; the printed range runs over the three networks at h = 4 (three seeds each, Appendix F.1), so each end is one network's fraction; the paper states no rounding rule
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 119 gives 119/768 = 0.1549, which rounds to 0.155
comparison_rule: the reported mean 0.155 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1545 <= mean <= 0.1555 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 119; adjacent sums 119/768 = 0.1549; 120/768 = 0.1563

### AR2
procedure_id: grim
evidence_anchor: table: Table 10 (p. 76), column fail ratio test, row h = 4, upper end of the printed range 0.155–0.177
reported_inputs: Table 10 caption "Fail ratio test: fraction of the 768 samples per network" and "ranges over three seeds"; row h = 4, fail ratio test "0.155–0.177"; value transcribed 0.177 with N = 768
assumptions: per Table 9 each sample passes or fails the ratio test, so one network's fail-ratio-test fraction is an unweighted mean of 768 binary (0/1) items; the printed range runs over the three networks at h = 4 (three seeds each, Appendix F.1), so each end is one network's fraction; the paper states no rounding rule
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 136 gives 136/768 = 0.1771, which rounds to 0.177
comparison_rule: the reported mean 0.177 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1765 <= mean <= 0.1775 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 136; adjacent sums 135/768 = 0.1758; 136/768 = 0.1771

### AR3
procedure_id: grim
evidence_anchor: table: Table 10 (p. 76), column fail ratio test, row h = 6, lower end of the printed range 0.260–0.281
reported_inputs: Table 10 caption "Fail ratio test: fraction of the 768 samples per network" and "ranges over three seeds"; row h = 6, fail ratio test "0.260–0.281"; value transcribed 0.260 with N = 768
assumptions: per Table 9 each sample passes or fails the ratio test, so one network's fail-ratio-test fraction is an unweighted mean of 768 binary (0/1) items; the printed range runs over the three networks at h = 6 (three seeds each, Appendix F.1), so each end is one network's fraction; the paper states no rounding rule
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 200 gives 200/768 = 0.2604, which rounds to 0.260
comparison_rule: the reported mean 0.260 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.2595 <= mean <= 0.2605 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 200; adjacent sums 199/768 = 0.2591; 200/768 = 0.2604

### AR4
procedure_id: grim
evidence_anchor: table: Table 10 (p. 76), column fail ratio test, row h = 6, upper end of the printed range 0.260–0.281
reported_inputs: Table 10 caption "Fail ratio test: fraction of the 768 samples per network" and "ranges over three seeds"; row h = 6, fail ratio test "0.260–0.281"; value transcribed 0.281 with N = 768
assumptions: per Table 9 each sample passes or fails the ratio test, so one network's fail-ratio-test fraction is an unweighted mean of 768 binary (0/1) items; the printed range runs over the three networks at h = 6 (three seeds each, Appendix F.1), so each end is one network's fraction; the paper states no rounding rule
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 216 gives 216/768 = 0.2813, which rounds to 0.281
comparison_rule: the reported mean 0.281 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.2805 <= mean <= 0.2815 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 216; adjacent sums 215/768 = 0.2799; 216/768 = 0.2813

### AR5
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "0.715 (95% Wilson interval [0.668, 0.757]) and 0.752 ([0.717, 0.785]) of the ratio-test failures of the second pass"
reported_inputs: "0.715 (95% Wilson interval [0.668, 0.757]) and 0.752 ([0.717, 0.785]) of the ratio-test failures of the second pass (389 and 622 of 2304, fractions 0.169 and 0.270 against 0.168 and 0.276 in the first) at h = 4 and h = 6 are feature-space copies of a training image"; value transcribed 0.715 (h = 4) with N = 389
assumptions: per Table 9 the SSCD copy share at c is the share of samples above c, so each second-pass ratio-test failure is a feature-space copy at cosine 0.5 or not and the share is an unweighted mean of N binary items; the sentence pairs 0.715 with h = 4, where it states 389 failures; the paper states no rounding rule
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 278 gives 278/389 = 0.7147, which rounds to 0.715
comparison_rule: the reported mean 0.715 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.7145 <= mean <= 0.7155 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 278; adjacent sums 278/389 = 0.7147; 279/389 = 0.7172

### AR6
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "0.715 (95% Wilson interval [0.668, 0.757]) and 0.752 ([0.717, 0.785]) of the ratio-test failures of the second pass"
reported_inputs: "0.715 (95% Wilson interval [0.668, 0.757]) and 0.752 ([0.717, 0.785]) of the ratio-test failures of the second pass (389 and 622 of 2304, fractions 0.169 and 0.270 against 0.168 and 0.276 in the first) at h = 4 and h = 6 are feature-space copies of a training image"; value transcribed 0.752 (h = 6) with N = 622
assumptions: per Table 9 the SSCD copy share at c is the share of samples above c, so each second-pass ratio-test failure is a feature-space copy at cosine 0.5 or not and the share is an unweighted mean of N binary items; the sentence pairs 0.752 with h = 6, where it states 622 failures; the paper states no rounding rule
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 468 gives 468/622 = 0.7524, which rounds to 0.752
comparison_rule: the reported mean 0.752 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.7515 <= mean <= 0.7525 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 468; adjacent sums 467/622 = 0.7508; 468/622 = 0.7524

### AR7
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "it is 0.170 at both bandwidths ([0.136, 0.210] and [0.143, 0.202]) for ratio-test failures"
reported_inputs: "The share of samples that are nearer in feature space to the pair’s pixel average than to either endpoint, with cosine to it above 0.5, does: it is 0.170 at both bandwidths ([0.136, 0.210] and [0.143, 0.202]) for ratio-test failures"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.170 (h = 4) with N = 389
assumptions: the pair-average statistic of Table 9 holds or not for each second-pass ratio-test failure, so the share is an unweighted mean of N binary items; "at both bandwidths" makes 0.170 the h = 4 value, where the paragraph states 389 failures; the paper states no rounding rule
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 66 gives 66/389 = 0.1697, which rounds to 0.170
comparison_rule: the reported mean 0.170 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1695 <= mean <= 0.1705 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 66; adjacent sums 66/389 = 0.1697; 67/389 = 0.1722

### AR8
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "it is 0.170 at both bandwidths ([0.136, 0.210] and [0.143, 0.202]) for ratio-test failures"
reported_inputs: "The share of samples that are nearer in feature space to the pair’s pixel average than to either endpoint, with cosine to it above 0.5, does: it is 0.170 at both bandwidths ([0.136, 0.210] and [0.143, 0.202]) for ratio-test failures"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.170 (h = 6) with N = 622
assumptions: the pair-average statistic of Table 9 holds or not for each second-pass ratio-test failure, so the share is an unweighted mean of N binary items; "at both bandwidths" makes 0.170 also the h = 6 value, where the paragraph states 622 failures; the paper states no rounding rule
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 106 gives 106/622 = 0.1704, which rounds to 0.170
comparison_rule: the reported mean 0.170 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1695 <= mean <= 0.1705 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 106; adjacent sums 105/622 = 0.1688; 106/622 = 0.1704

### AR9
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609])"
reported_inputs: "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609])"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304" and "at h = 4 and h = 6"; value transcribed 0.560 (h = 4) with N = 389
assumptions: per Table 9 the SSCD copy share at c is the share of samples above c, so each second-pass ratio-test failure is above 0.608 or not and the share is an unweighted mean of N binary items; the pair is read in the h = 4, h = 6 order the paragraph uses, so 0.560 goes with the 389 failures at h = 4; the paper states no rounding rule
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 218 gives 218/389 = 0.5604, which rounds to 0.560
comparison_rule: the reported mean 0.560 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.5595 <= mean <= 0.5605 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 218; adjacent sums 217/389 = 0.5578; 218/389 = 0.5604

### AR10
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609])"
reported_inputs: "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609])"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304" and "at h = 4 and h = 6"; value transcribed 0.571 (h = 6) with N = 622
assumptions: per Table 9 the SSCD copy share at c is the share of samples above c, so each second-pass ratio-test failure is above 0.608 or not and the share is an unweighted mean of N binary items; the pair is read in the h = 4, h = 6 order the paragraph uses, so 0.571 goes with the 622 failures at h = 6; the paper states no rounding rule
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 355 gives 355/622 = 0.5707, which rounds to 0.571
comparison_rule: the reported mean 0.571 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.5705 <= mean <= 0.5715 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 355; adjacent sums 355/622 = 0.5707; 356/622 = 0.5723

### AR11
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (pp. 74–75), "At the 99% quantile, 0.608" and "this share is 0.082 and 0.077"
reported_inputs: "The share of samples that are nearer in feature space to the pair’s pixel average than to either endpoint, with cosine to it above 0.5"; "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609]), and this share is 0.082 and 0.077"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.082 (h = 4) with N = 389
assumptions: the pair-average statistic of Table 9 at the 0.608 threshold holds or not for each second-pass ratio-test failure, so the share is an unweighted mean of N binary items; the pair is read in the h = 4, h = 6 order the paragraph uses, so 0.082 goes with the 389 failures at h = 4; the paper states no rounding rule
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 32 gives 32/389 = 0.0823, which rounds to 0.082
comparison_rule: the reported mean 0.082 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0815 <= mean <= 0.0825 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 32; adjacent sums 31/389 = 0.0797; 32/389 = 0.0823

### AR12
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (pp. 74–75), "At the 99% quantile, 0.608" and "this share is 0.082 and 0.077"
reported_inputs: "The share of samples that are nearer in feature space to the pair’s pixel average than to either endpoint, with cosine to it above 0.5"; "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609]), and this share is 0.082 and 0.077"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.077 (h = 6) with N = 622
assumptions: the pair-average statistic of Table 9 at the 0.608 threshold holds or not for each second-pass ratio-test failure, so the share is an unweighted mean of N binary items; the pair is read in the h = 4, h = 6 order the paragraph uses, so 0.077 goes with the 622 failures at h = 6; the paper states no rounding rule
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 48 gives 48/622 = 0.0772, which rounds to 0.077
comparison_rule: the reported mean 0.077 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0765 <= mean <= 0.0775 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 48; adjacent sums 47/622 = 0.0756; 48/622 = 0.0772

### AR13
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph on the extraction criterion of Carlini et al. (p. 75), "of all 2304 samples are extractions, including 0.841 and 0.862 of the ratio-test failures"
reported_inputs: "At δ = 1.273, 0.973 (95% Wilson interval [0.966, 0.979]; h = 4) and 0.963 ([0.954, 0.970]; h = 6) of all 2304 samples are extractions, including 0.841 and 0.862 of the ratio-test failures"; value transcribed 0.841 (h = 4)
assumptions: each ratio-test failure is or is not an extraction at δ = 1.273, so the share is an unweighted mean of binary items; this paragraph states neither how many ratio-test failures it scores nor from which integration pass (the preceding paragraph prints a count, 389 and 622, only for the second pass), so N is unavailable; the pair is read in the sentence's h = 4, h = 6 order; the paper states no rounding rule
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR14
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph on the extraction criterion of Carlini et al. (p. 75), "of all 2304 samples are extractions, including 0.841 and 0.862 of the ratio-test failures"
reported_inputs: "At δ = 1.273, 0.973 (95% Wilson interval [0.966, 0.979]; h = 4) and 0.963 ([0.954, 0.970]; h = 6) of all 2304 samples are extractions, including 0.841 and 0.862 of the ratio-test failures"; value transcribed 0.862 (h = 6)
assumptions: each ratio-test failure is or is not an extraction at δ = 1.273, so the share is an unweighted mean of binary items; this paragraph states neither how many ratio-test failures it scores nor from which integration pass (the preceding paragraph prints a count, 389 and 622, only for the second pass), so N is unavailable; the pair is read in the sentence's h = 4, h = 6 order; the paper states no rounding rule
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR15
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph on the extraction criterion of Carlini et al. (p. 75), "At δ = 0.899 the shares are 0.930 and 0.883 of all samples and 0.584 and 0.566 of the failures"
reported_inputs: "At δ = 0.899 the shares are 0.930 and 0.883 of all samples and 0.584 and 0.566 of the failures"; value transcribed 0.584 (h = 4)
assumptions: each ratio-test failure is or is not an extraction at δ = 0.899, so the share is an unweighted mean of binary items; this paragraph states neither how many ratio-test failures it scores nor from which integration pass (the preceding paragraph prints a count, 389 and 622, only for the second pass), so N is unavailable; the pair is read in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR16
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph on the extraction criterion of Carlini et al. (p. 75), "At δ = 0.899 the shares are 0.930 and 0.883 of all samples and 0.584 and 0.566 of the failures"
reported_inputs: "At δ = 0.899 the shares are 0.930 and 0.883 of all samples and 0.584 and 0.566 of the failures"; value transcribed 0.566 (h = 6)
assumptions: each ratio-test failure is or is not an extraction at δ = 0.899, so the share is an unweighted mean of binary items; this paragraph states neither how many ratio-test failures it scores nor from which integration pass (the preceding paragraph prints a count, 389 and 622, only for the second pass), so N is unavailable; the pair is read in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
derivation: stopped before derivation: the item-specific analytic N is not reported
derived_value_or_range: none (procedure stopped)
comparison_rule: none (no comparison was licensed)
status: not_computable
not_computable_reason: analytic_n_ambiguous

### AR17
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "against 0.290 ([0.248, 0.337]) and 0.318 ([0.283, 0.356]) of the ratio-test failures"
reported_inputs: "Without the cosine floor the order reverses: 0.455 to 0.465 of the test images are nearer the pair average than either endpoint, against 0.290 ([0.248, 0.337]) and 0.318 ([0.283, 0.356]) of the ratio-test failures"; p. 74: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.290 (h = 4) with N = 389
assumptions: each ratio-test failure is or is not nearer the pair average than either endpoint, so the share is an unweighted mean of N binary items; the same paragraph sets these failures against the second-pass shares 0.170, 0.082 and 0.077, so N is read as the second-pass failure count (389 at h = 4), with the pair in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 113 gives 113/389 = 0.2905, which rounds to 0.290
comparison_rule: the reported mean 0.290 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.2895 <= mean <= 0.2905 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 113; adjacent sums 112/389 = 0.2879; 113/389 = 0.2905

### AR18
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "against 0.290 ([0.248, 0.337]) and 0.318 ([0.283, 0.356]) of the ratio-test failures"
reported_inputs: "Without the cosine floor the order reverses: 0.455 to 0.465 of the test images are nearer the pair average than either endpoint, against 0.290 ([0.248, 0.337]) and 0.318 ([0.283, 0.356]) of the ratio-test failures"; p. 74: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.318 (h = 6) with N = 622
assumptions: each ratio-test failure is or is not nearer the pair average than either endpoint, so the share is an unweighted mean of N binary items; the same paragraph sets these failures against the second-pass shares 0.170, 0.082 and 0.077, so N is read as the second-pass failure count (622 at h = 6), with the pair in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 198 gives 198/622 = 0.3183, which rounds to 0.318
comparison_rule: the reported mean 0.318 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.3175 <= mean <= 0.3185 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 198; adjacent sums 197/622 = 0.3167; 198/622 = 0.3183

### AR19
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "At cosine 0.5 the contrast comes from the floor: 0.645 and 0.641 of the ratio-test failures clear it"
reported_inputs: "At cosine 0.5 the contrast comes from the floor: 0.645 and 0.641 of the ratio-test failures clear it"; p. 74: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.645 (h = 4) with N = 389
assumptions: each ratio-test failure does or does not clear the cosine floor of 0.5 to its pair's pixel average, so the share is an unweighted mean of N binary items; the same paragraph sets these failures against the second-pass shares 0.170, 0.082 and 0.077, so N is read as the second-pass failure count (389 at h = 4), with the pair in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
derivation: an unweighted mean of N=389 integer responses on [0,1] must be an integer sum divided by 389; candidate sums range over [0,389]
derived_value_or_range: sum 251 gives 251/389 = 0.6452, which rounds to 0.645
comparison_rule: the reported mean 0.645 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.6445 <= mean <= 0.6455 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 251; adjacent sums 250/389 = 0.6427; 251/389 = 0.6452

### AR20
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "At cosine 0.5 the contrast comes from the floor: 0.645 and 0.641 of the ratio-test failures clear it"
reported_inputs: "At cosine 0.5 the contrast comes from the floor: 0.645 and 0.641 of the ratio-test failures clear it"; p. 74: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.641 (h = 6) with N = 622
assumptions: each ratio-test failure does or does not clear the cosine floor of 0.5 to its pair's pixel average, so the share is an unweighted mean of N binary items; the same paragraph sets these failures against the second-pass shares 0.170, 0.082 and 0.077, so N is read as the second-pass failure count (622 at h = 6), with the pair in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
derivation: an unweighted mean of N=622 integer responses on [0,1] must be an integer sum divided by 622; candidate sums range over [0,622]
derived_value_or_range: sum 399 gives 399/622 = 0.6415, which rounds to 0.641
comparison_rule: the reported mean 0.641 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.6405 <= mean <= 0.6415 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 399; adjacent sums 398/622 = 0.6399; 399/622 = 0.6415

### AR21
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "0.048 (95% Wilson interval [0.040, 0.058]; by seed 0.036 to 0.061) of all 2304 samples at h = 4"
reported_inputs: "The samples that both fail the ratio test and are not copies make up 0.048 (95% Wilson interval [0.040, 0.058]; by seed 0.036 to 0.061) of all 2304 samples at h = 4"; Table 10 caption: "fraction of the 768 samples per network"; value transcribed 0.036 (lowest seed at h = 4) with N = 768
assumptions: each sample is or is not both a ratio-test failure and a non-copy at cosine 0.5, so one network's share is an unweighted mean of binary items over its own samples; "by seed" runs over the three networks at h = 4, so 0.036 is one network's share, and the paper states 768 samples per network for these runs (Table 10 caption); the paper states no rounding rule
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 28 gives 28/768 = 0.0365, which rounds to 0.036
comparison_rule: the reported mean 0.036 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0355 <= mean <= 0.0365 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 28; adjacent sums 27/768 = 0.0352; 28/768 = 0.0365

### AR22
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "0.048 (95% Wilson interval [0.040, 0.058]; by seed 0.036 to 0.061) of all 2304 samples at h = 4"
reported_inputs: "The samples that both fail the ratio test and are not copies make up 0.048 (95% Wilson interval [0.040, 0.058]; by seed 0.036 to 0.061) of all 2304 samples at h = 4"; Table 10 caption: "fraction of the 768 samples per network"; value transcribed 0.061 (highest seed at h = 4) with N = 768
assumptions: each sample is or is not both a ratio-test failure and a non-copy at cosine 0.5, so one network's share is an unweighted mean of binary items over its own samples; "by seed" runs over the three networks at h = 4, so 0.061 is one network's share, and the paper states 768 samples per network for these runs (Table 10 caption); the paper states no rounding rule
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 47 gives 47/768 = 0.0612, which rounds to 0.061
comparison_rule: the reported mean 0.061 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0605 <= mean <= 0.0615 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 47; adjacent sums 46/768 = 0.0599; 47/768 = 0.0612

### AR23
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "and 0.067 ([0.057, 0.078]; by seed 0.049 to 0.083) at h = 6 at cosine 0.5"
reported_inputs: "The samples that both fail the ratio test and are not copies make up 0.048"; "and 0.067 ([0.057, 0.078]; by seed 0.049 to 0.083) at h = 6 at cosine 0.5"; Table 10 caption: "fraction of the 768 samples per network"; value transcribed 0.049 (lowest seed at h = 6) with N = 768
assumptions: each sample is or is not both a ratio-test failure and a non-copy at cosine 0.5, so one network's share is an unweighted mean of binary items over its own samples; "by seed" runs over the three networks at h = 6, so 0.049 is one network's share, and the paper states 768 samples per network for these runs (Table 10 caption); the paper states no rounding rule
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 38 gives 38/768 = 0.0495, which rounds to 0.049
comparison_rule: the reported mean 0.049 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0485 <= mean <= 0.0495 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 38; adjacent sums 37/768 = 0.0482; 38/768 = 0.0495

### AR24
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "and 0.067 ([0.057, 0.078]; by seed 0.049 to 0.083) at h = 6 at cosine 0.5"
reported_inputs: "The samples that both fail the ratio test and are not copies make up 0.048"; "and 0.067 ([0.057, 0.078]; by seed 0.049 to 0.083) at h = 6 at cosine 0.5"; Table 10 caption: "fraction of the 768 samples per network"; value transcribed 0.083 (highest seed at h = 6) with N = 768
assumptions: each sample is or is not both a ratio-test failure and a non-copy at cosine 0.5, so one network's share is an unweighted mean of binary items over its own samples; "by seed" runs over the three networks at h = 6, so 0.083 is one network's share, and the paper states 768 samples per network for these runs (Table 10 caption); the paper states no rounding rule
derivation: an unweighted mean of N=768 integer responses on [0,1] must be an integer sum divided by 768; candidate sums range over [0,768]
derived_value_or_range: sum 64 gives 64/768 = 0.0833, which rounds to 0.083
comparison_rule: the reported mean 0.083 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0825 <= mean <= 0.0835 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 64; adjacent sums 63/768 = 0.0820; 64/768 = 0.0833

### AR25
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.037 (first pair, w/wc = 1.1) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 19 gives 19/512 = 0.0371, which rounds to 0.037
comparison_rule: the reported mean 0.037 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0365 <= mean <= 0.0375 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 19; adjacent sums 18/512 = 0.0352; 19/512 = 0.0371

### AR26
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.125 (first pair, w/wc = 2) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 64 gives 64/512 = 0.1250, which rounds to 0.125
comparison_rule: the reported mean 0.125 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1245 <= mean <= 0.1255 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 64; adjacent sums 64/512 = 0.1250; 65/512 = 0.1270

### AR27
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.107 (first pair, w/wc = 5) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 55 gives 55/512 = 0.1074, which rounds to 0.107
comparison_rule: the reported mean 0.107 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.1065 <= mean <= 0.1075 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 55; adjacent sums 54/512 = 0.1055; 55/512 = 0.1074

### AR28
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.086 (first pair, w/wc = 10) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 44 gives 44/512 = 0.0859, which rounds to 0.086
comparison_rule: the reported mean 0.086 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0855 <= mean <= 0.0865 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 44; adjacent sums 44/512 = 0.0859; 45/512 = 0.0879

### AR29
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are" and "0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.039 (second pair, w/wc = 1.1) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 20 gives 20/512 = 0.0391, which rounds to 0.039
comparison_rule: the reported mean 0.039 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.0385 <= mean <= 0.0395 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 20; adjacent sums 19/512 = 0.0371; 20/512 = 0.0391

### AR30
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are" and "0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.357 (second pair, w/wc = 2) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 183 gives 183/512 = 0.3574, which rounds to 0.357
comparison_rule: the reported mean 0.357 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.3565 <= mean <= 0.3575 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 183; adjacent sums 182/512 = 0.3555; 183/512 = 0.3574

### AR31
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are" and "0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.869 (second pair, w/wc = 5) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 445 gives 445/512 = 0.8691, which rounds to 0.869
comparison_rule: the reported mean 0.869 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.8685 <= mean <= 0.8695 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 445; adjacent sums 444/512 = 0.8672; 445/512 = 0.8691

### AR32
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are" and "0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.992 (second pair, w/wc = 10) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 508 gives 508/512 = 0.9922, which rounds to 0.992
comparison_rule: the reported mean 0.992 at 3 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.9915 <= mean <= 0.9925 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 508; adjacent sums 507/512 = 0.9902; 508/512 = 0.9922

### AR33
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 1.1 wc), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 1.1 wc: sources "2048", τ̃ = 10^2 "0.0015"; value transcribed 0.0015 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 3 gives 3/2048 = 0.00146, which rounds to 0.0015
comparison_rule: the reported mean 0.0015 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.00145 <= mean <= 0.00155 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 3; adjacent sums 3/2048 = 0.00146; 4/2048 = 0.00195

### AR34
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 1.1 wc), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 1.1 wc: sources "2048", τ̃ = 10^4 "0.0015"; value transcribed 0.0015 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 3 gives 3/2048 = 0.00146, which rounds to 0.0015
comparison_rule: the reported mean 0.0015 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.00145 <= mean <= 0.00155 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 3; adjacent sums 3/2048 = 0.00146; 4/2048 = 0.00195

### AR35
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 2 wc), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 2 wc: sources "2048", τ̃ = 10^2 "0.1406"; value transcribed 0.1406 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 288 gives 288/2048 = 0.14063, which rounds to 0.1406
comparison_rule: the reported mean 0.1406 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.14055 <= mean <= 0.14065 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 288; adjacent sums 287/2048 = 0.14014; 288/2048 = 0.14063

### AR36
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 2 wc), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 2 wc: sources "2048", τ̃ = 10^4 "0.1406"; value transcribed 0.1406 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 288 gives 288/2048 = 0.14063, which rounds to 0.1406
comparison_rule: the reported mean 0.1406 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.14055 <= mean <= 0.14065 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 288; adjacent sums 287/2048 = 0.14014; 288/2048 = 0.14063

### AR37
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 5 wc), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 5 wc: sources "2048", τ̃ = 10^2 "0.6777"; value transcribed 0.6777 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1388 gives 1388/2048 = 0.67773, which rounds to 0.6777
comparison_rule: the reported mean 0.6777 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.67765 <= mean <= 0.67775 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1388; adjacent sums 1387/2048 = 0.67725; 1388/2048 = 0.67773

### AR38
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 5 wc), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 5 wc: sources "2048", τ̃ = 10^4 "0.6777"; value transcribed 0.6777 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 1388 gives 1388/2048 = 0.67773, which rounds to 0.6777
comparison_rule: the reported mean 0.6777 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.67765 <= mean <= 0.67775 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1388; adjacent sums 1387/2048 = 0.67725; 1388/2048 = 0.67773

### AR39
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row simplex (d = 8, N = 9 atoms, w = 5 wc), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row simplex, d 8, N 9, w 5 wc: sources "2048", τ̃ = 10^2 "0.0205"; value transcribed 0.0205 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 42 gives 42/2048 = 0.02051, which rounds to 0.0205
comparison_rule: the reported mean 0.0205 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.02045 <= mean <= 0.02055 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 42; adjacent sums 41/2048 = 0.02002; 42/2048 = 0.02051

### AR40
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row simplex (d = 8, N = 9 atoms, w = 5 wc), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row simplex, d 8, N 9, w 5 wc: sources "2048", τ̃ = 10^4 "0.0205"; value transcribed 0.0205 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 42 gives 42/2048 = 0.02051, which rounds to 0.0205
comparison_rule: the reported mean 0.0205 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.02045 <= mean <= 0.02055 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 42; adjacent sums 41/2048 = 0.02002; 42/2048 = 0.02051

### AR41
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row rectangle (d = 2, N = 4 atoms, w = 5), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row rectangle, d 2, N 4, w 5: sources "2048", τ̃ = 10^2 "0.2461"; value transcribed 0.2461 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 504 gives 504/2048 = 0.24609, which rounds to 0.2461
comparison_rule: the reported mean 0.2461 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.24605 <= mean <= 0.24615 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 504; adjacent sums 504/2048 = 0.24609; 505/2048 = 0.24658

### AR42
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row rectangle (d = 2, N = 4 atoms, w = 5), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row rectangle, d 2, N 4, w 5: sources "2048", τ̃ = 10^4 "0.2461"; value transcribed 0.2461 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=2048 integer responses on [0,1] must be an integer sum divided by 2048; candidate sums range over [0,2048]
derived_value_or_range: sum 504 gives 504/2048 = 0.24609, which rounds to 0.2461
comparison_rule: the reported mean 0.2461 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.24605 <= mean <= 0.24615 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 504; adjacent sums 504/2048 = 0.24609; 505/2048 = 0.24658

### AR43
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row box (d = 8, N = 256 atoms, w = 5), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row box, d 8, N 256, w 5: sources "512", τ̃ = 10^2 "0.0039"; value transcribed 0.0039 with N = 512 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (512; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 2 gives 2/512 = 0.00391, which rounds to 0.0039
comparison_rule: the reported mean 0.0039 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.00385 <= mean <= 0.00395 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 2; adjacent sums 1/512 = 0.00195; 2/512 = 0.00391

### AR44
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row box (d = 8, N = 256 atoms, w = 5), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row box, d 8, N 256, w 5: sources "512", τ̃ = 10^4 "0.0020"; value transcribed 0.0020 with N = 512 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (512; the table's N column counts atoms, not sources); the paper states no rounding rule
derivation: an unweighted mean of N=512 integer responses on [0,1] must be an integer sum divided by 512; candidate sums range over [0,512]
derived_value_or_range: sum 1 gives 1/512 = 0.00195, which rounds to 0.0020
comparison_rule: the reported mean 0.0020 at 4 decimals is reachable only if some integer sum lands in its rounding interval under every conventional rounding rule (half-up, half-even)
status: consistent
rounding_interval: 0.00195 <= mean <= 0.00205 (interval interior; endpoint ties depend on the unstated rule, and a verdict is issued only where half-up and ties-to-even agree)
nearest_achievable: achieving sum 1; adjacent sums 1/512 = 0.00195; 2/512 = 0.00391
