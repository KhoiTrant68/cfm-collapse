## Recompute Extraction

### RR1
procedure_id: grim
evidence_anchor: table: Table 10 (p. 76), column fail ratio test, row h = 4, lower end of the printed range 0.155–0.177
reported_inputs: Table 10 caption "Fail ratio test: fraction of the 768 samples per network" and "ranges over three seeds"; row h = 4, fail ratio test "0.155–0.177"; value transcribed 0.155 with N = 768
assumptions: per Table 9 each sample passes or fails the ratio test, so one network's fail-ratio-test fraction is an unweighted mean of 768 binary (0/1) items; the printed range runs over the three networks at h = 4 (three seeds each, Appendix F.1), so each end is one network's fraction; the paper states no rounding rule
n: 768
reported_mean: 0.155
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR2
procedure_id: grim
evidence_anchor: table: Table 10 (p. 76), column fail ratio test, row h = 4, upper end of the printed range 0.155–0.177
reported_inputs: Table 10 caption "Fail ratio test: fraction of the 768 samples per network" and "ranges over three seeds"; row h = 4, fail ratio test "0.155–0.177"; value transcribed 0.177 with N = 768
assumptions: per Table 9 each sample passes or fails the ratio test, so one network's fail-ratio-test fraction is an unweighted mean of 768 binary (0/1) items; the printed range runs over the three networks at h = 4 (three seeds each, Appendix F.1), so each end is one network's fraction; the paper states no rounding rule
n: 768
reported_mean: 0.177
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR3
procedure_id: grim
evidence_anchor: table: Table 10 (p. 76), column fail ratio test, row h = 6, lower end of the printed range 0.260–0.281
reported_inputs: Table 10 caption "Fail ratio test: fraction of the 768 samples per network" and "ranges over three seeds"; row h = 6, fail ratio test "0.260–0.281"; value transcribed 0.260 with N = 768
assumptions: per Table 9 each sample passes or fails the ratio test, so one network's fail-ratio-test fraction is an unweighted mean of 768 binary (0/1) items; the printed range runs over the three networks at h = 6 (three seeds each, Appendix F.1), so each end is one network's fraction; the paper states no rounding rule
n: 768
reported_mean: 0.260
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR4
procedure_id: grim
evidence_anchor: table: Table 10 (p. 76), column fail ratio test, row h = 6, upper end of the printed range 0.260–0.281
reported_inputs: Table 10 caption "Fail ratio test: fraction of the 768 samples per network" and "ranges over three seeds"; row h = 6, fail ratio test "0.260–0.281"; value transcribed 0.281 with N = 768
assumptions: per Table 9 each sample passes or fails the ratio test, so one network's fail-ratio-test fraction is an unweighted mean of 768 binary (0/1) items; the printed range runs over the three networks at h = 6 (three seeds each, Appendix F.1), so each end is one network's fraction; the paper states no rounding rule
n: 768
reported_mean: 0.281
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR5
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "0.715 (95% Wilson interval [0.668, 0.757]) and 0.752 ([0.717, 0.785]) of the ratio-test failures of the second pass"
reported_inputs: "0.715 (95% Wilson interval [0.668, 0.757]) and 0.752 ([0.717, 0.785]) of the ratio-test failures of the second pass (389 and 622 of 2304, fractions 0.169 and 0.270 against 0.168 and 0.276 in the first) at h = 4 and h = 6 are feature-space copies of a training image"; value transcribed 0.715 (h = 4) with N = 389
assumptions: per Table 9 the SSCD copy share at c is the share of samples above c, so each second-pass ratio-test failure is a feature-space copy at cosine 0.5 or not and the share is an unweighted mean of N binary items; the sentence pairs 0.715 with h = 4, where it states 389 failures; the paper states no rounding rule
n: 389
reported_mean: 0.715
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR6
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "0.715 (95% Wilson interval [0.668, 0.757]) and 0.752 ([0.717, 0.785]) of the ratio-test failures of the second pass"
reported_inputs: "0.715 (95% Wilson interval [0.668, 0.757]) and 0.752 ([0.717, 0.785]) of the ratio-test failures of the second pass (389 and 622 of 2304, fractions 0.169 and 0.270 against 0.168 and 0.276 in the first) at h = 4 and h = 6 are feature-space copies of a training image"; value transcribed 0.752 (h = 6) with N = 622
assumptions: per Table 9 the SSCD copy share at c is the share of samples above c, so each second-pass ratio-test failure is a feature-space copy at cosine 0.5 or not and the share is an unweighted mean of N binary items; the sentence pairs 0.752 with h = 6, where it states 622 failures; the paper states no rounding rule
n: 622
reported_mean: 0.752
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR7
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "it is 0.170 at both bandwidths ([0.136, 0.210] and [0.143, 0.202]) for ratio-test failures"
reported_inputs: "The share of samples that are nearer in feature space to the pair’s pixel average than to either endpoint, with cosine to it above 0.5, does: it is 0.170 at both bandwidths ([0.136, 0.210] and [0.143, 0.202]) for ratio-test failures"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.170 (h = 4) with N = 389
assumptions: the pair-average statistic of Table 9 holds or not for each second-pass ratio-test failure, so the share is an unweighted mean of N binary items; "at both bandwidths" makes 0.170 the h = 4 value, where the paragraph states 389 failures; the paper states no rounding rule
n: 389
reported_mean: 0.170
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR8
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "it is 0.170 at both bandwidths ([0.136, 0.210] and [0.143, 0.202]) for ratio-test failures"
reported_inputs: "The share of samples that are nearer in feature space to the pair’s pixel average than to either endpoint, with cosine to it above 0.5, does: it is 0.170 at both bandwidths ([0.136, 0.210] and [0.143, 0.202]) for ratio-test failures"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.170 (h = 6) with N = 622
assumptions: the pair-average statistic of Table 9 holds or not for each second-pass ratio-test failure, so the share is an unweighted mean of N binary items; "at both bandwidths" makes 0.170 also the h = 6 value, where the paragraph states 622 failures; the paper states no rounding rule
n: 622
reported_mean: 0.170
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR9
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609])"
reported_inputs: "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609])"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304" and "at h = 4 and h = 6"; value transcribed 0.560 (h = 4) with N = 389
assumptions: per Table 9 the SSCD copy share at c is the share of samples above c, so each second-pass ratio-test failure is above 0.608 or not and the share is an unweighted mean of N binary items; the pair is read in the h = 4, h = 6 order the paragraph uses, so 0.560 goes with the 389 failures at h = 4; the paper states no rounding rule
n: 389
reported_mean: 0.560
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR10
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (p. 74), "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609])"
reported_inputs: "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609])"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304" and "at h = 4 and h = 6"; value transcribed 0.571 (h = 6) with N = 622
assumptions: per Table 9 the SSCD copy share at c is the share of samples above c, so each second-pass ratio-test failure is above 0.608 or not and the share is an unweighted mean of N binary items; the pair is read in the h = 4, h = 6 order the paragraph uses, so 0.571 goes with the 622 failures at h = 6; the paper states no rounding rule
n: 622
reported_mean: 0.571
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR11
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (pp. 74–75), "At the 99% quantile, 0.608" and "this share is 0.082 and 0.077"
reported_inputs: "The share of samples that are nearer in feature space to the pair’s pixel average than to either endpoint, with cosine to it above 0.5"; "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609]), and this share is 0.082 and 0.077"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.082 (h = 4) with N = 389
assumptions: the pair-average statistic of Table 9 at the 0.608 threshold holds or not for each second-pass ratio-test failure, so the share is an unweighted mean of N binary items; the pair is read in the h = 4, h = 6 order the paragraph uses, so 0.082 goes with the 389 failures at h = 4; the paper states no rounding rule
n: 389
reported_mean: 0.082
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR12
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph A copy-detection check (pp. 74–75), "At the 99% quantile, 0.608" and "this share is 0.082 and 0.077"
reported_inputs: "The share of samples that are nearer in feature space to the pair’s pixel average than to either endpoint, with cosine to it above 0.5"; "At the 99% quantile, 0.608, the SSCD copy shares are 0.560 ([0.511, 0.609]) and 0.571 ([0.532, 0.609]), and this share is 0.082 and 0.077"; same paragraph: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.077 (h = 6) with N = 622
assumptions: the pair-average statistic of Table 9 at the 0.608 threshold holds or not for each second-pass ratio-test failure, so the share is an unweighted mean of N binary items; the pair is read in the h = 4, h = 6 order the paragraph uses, so 0.077 goes with the 622 failures at h = 6; the paper states no rounding rule
n: 622
reported_mean: 0.077
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR13
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph on the extraction criterion of Carlini et al. (p. 75), "of all 2304 samples are extractions, including 0.841 and 0.862 of the ratio-test failures"
reported_inputs: "At δ = 1.273, 0.973 (95% Wilson interval [0.966, 0.979]; h = 4) and 0.963 ([0.954, 0.970]; h = 6) of all 2304 samples are extractions, including 0.841 and 0.862 of the ratio-test failures"; value transcribed 0.841 (h = 4)
assumptions: each ratio-test failure is or is not an extraction at δ = 1.273, so the share is an unweighted mean of binary items; this paragraph states neither how many ratio-test failures it scores nor from which integration pass (the preceding paragraph prints a count, 389 and 622, only for the second pass), so N is unavailable; the pair is read in the sentence's h = 4, h = 6 order; the paper states no rounding rule
n: unavailable
reported_mean: 0.841
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR14
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph on the extraction criterion of Carlini et al. (p. 75), "of all 2304 samples are extractions, including 0.841 and 0.862 of the ratio-test failures"
reported_inputs: "At δ = 1.273, 0.973 (95% Wilson interval [0.966, 0.979]; h = 4) and 0.963 ([0.954, 0.970]; h = 6) of all 2304 samples are extractions, including 0.841 and 0.862 of the ratio-test failures"; value transcribed 0.862 (h = 6)
assumptions: each ratio-test failure is or is not an extraction at δ = 1.273, so the share is an unweighted mean of binary items; this paragraph states neither how many ratio-test failures it scores nor from which integration pass (the preceding paragraph prints a count, 389 and 622, only for the second pass), so N is unavailable; the pair is read in the sentence's h = 4, h = 6 order; the paper states no rounding rule
n: unavailable
reported_mean: 0.862
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR15
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph on the extraction criterion of Carlini et al. (p. 75), "At δ = 0.899 the shares are 0.930 and 0.883 of all samples and 0.584 and 0.566 of the failures"
reported_inputs: "At δ = 0.899 the shares are 0.930 and 0.883 of all samples and 0.584 and 0.566 of the failures"; value transcribed 0.584 (h = 4)
assumptions: each ratio-test failure is or is not an extraction at δ = 0.899, so the share is an unweighted mean of binary items; this paragraph states neither how many ratio-test failures it scores nor from which integration pass (the preceding paragraph prints a count, 389 and 622, only for the second pass), so N is unavailable; the pair is read in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
n: unavailable
reported_mean: 0.584
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR16
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph on the extraction criterion of Carlini et al. (p. 75), "At δ = 0.899 the shares are 0.930 and 0.883 of all samples and 0.584 and 0.566 of the failures"
reported_inputs: "At δ = 0.899 the shares are 0.930 and 0.883 of all samples and 0.584 and 0.566 of the failures"; value transcribed 0.566 (h = 6)
assumptions: each ratio-test failure is or is not an extraction at δ = 0.899, so the share is an unweighted mean of binary items; this paragraph states neither how many ratio-test failures it scores nor from which integration pass (the preceding paragraph prints a count, 389 and 622, only for the second pass), so N is unavailable; the pair is read in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
n: unavailable
reported_mean: 0.566
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR17
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "against 0.290 ([0.248, 0.337]) and 0.318 ([0.283, 0.356]) of the ratio-test failures"
reported_inputs: "Without the cosine floor the order reverses: 0.455 to 0.465 of the test images are nearer the pair average than either endpoint, against 0.290 ([0.248, 0.337]) and 0.318 ([0.283, 0.356]) of the ratio-test failures"; p. 74: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.290 (h = 4) with N = 389
assumptions: each ratio-test failure is or is not nearer the pair average than either endpoint, so the share is an unweighted mean of N binary items; the same paragraph sets these failures against the second-pass shares 0.170, 0.082 and 0.077, so N is read as the second-pass failure count (389 at h = 4), with the pair in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
n: 389
reported_mean: 0.290
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR18
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "against 0.290 ([0.248, 0.337]) and 0.318 ([0.283, 0.356]) of the ratio-test failures"
reported_inputs: "Without the cosine floor the order reverses: 0.455 to 0.465 of the test images are nearer the pair average than either endpoint, against 0.290 ([0.248, 0.337]) and 0.318 ([0.283, 0.356]) of the ratio-test failures"; p. 74: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.318 (h = 6) with N = 622
assumptions: each ratio-test failure is or is not nearer the pair average than either endpoint, so the share is an unweighted mean of N binary items; the same paragraph sets these failures against the second-pass shares 0.170, 0.082 and 0.077, so N is read as the second-pass failure count (622 at h = 6), with the pair in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
n: 622
reported_mean: 0.318
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR19
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "At cosine 0.5 the contrast comes from the floor: 0.645 and 0.641 of the ratio-test failures clear it"
reported_inputs: "At cosine 0.5 the contrast comes from the floor: 0.645 and 0.641 of the ratio-test failures clear it"; p. 74: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.645 (h = 4) with N = 389
assumptions: each ratio-test failure does or does not clear the cosine floor of 0.5 to its pair's pixel average, so the share is an unweighted mean of N binary items; the same paragraph sets these failures against the second-pass shares 0.170, 0.082 and 0.077, so N is read as the second-pass failure count (389 at h = 4), with the pair in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
n: 389
reported_mean: 0.645
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR20
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "At cosine 0.5 the contrast comes from the floor: 0.645 and 0.641 of the ratio-test failures clear it"
reported_inputs: "At cosine 0.5 the contrast comes from the floor: 0.645 and 0.641 of the ratio-test failures clear it"; p. 74: "the ratio-test failures of the second pass (389 and 622 of 2304"; value transcribed 0.641 (h = 6) with N = 622
assumptions: each ratio-test failure does or does not clear the cosine floor of 0.5 to its pair's pixel average, so the share is an unweighted mean of N binary items; the same paragraph sets these failures against the second-pass shares 0.170, 0.082 and 0.077, so N is read as the second-pass failure count (622 at h = 6), with the pair in the h = 4, h = 6 order the paragraph uses; the paper states no rounding rule
n: 622
reported_mean: 0.641
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR21
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "0.048 (95% Wilson interval [0.040, 0.058]; by seed 0.036 to 0.061) of all 2304 samples at h = 4"
reported_inputs: "The samples that both fail the ratio test and are not copies make up 0.048 (95% Wilson interval [0.040, 0.058]; by seed 0.036 to 0.061) of all 2304 samples at h = 4"; Table 10 caption: "fraction of the 768 samples per network"; value transcribed 0.036 (lowest seed at h = 4) with N = 768
assumptions: each sample is or is not both a ratio-test failure and a non-copy at cosine 0.5, so one network's share is an unweighted mean of binary items over its own samples; "by seed" runs over the three networks at h = 4, so 0.036 is one network's share, and the paper states 768 samples per network for these runs (Table 10 caption); the paper states no rounding rule
n: 768
reported_mean: 0.036
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR22
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "0.048 (95% Wilson interval [0.040, 0.058]; by seed 0.036 to 0.061) of all 2304 samples at h = 4"
reported_inputs: "The samples that both fail the ratio test and are not copies make up 0.048 (95% Wilson interval [0.040, 0.058]; by seed 0.036 to 0.061) of all 2304 samples at h = 4"; Table 10 caption: "fraction of the 768 samples per network"; value transcribed 0.061 (highest seed at h = 4) with N = 768
assumptions: each sample is or is not both a ratio-test failure and a non-copy at cosine 0.5, so one network's share is an unweighted mean of binary items over its own samples; "by seed" runs over the three networks at h = 4, so 0.061 is one network's share, and the paper states 768 samples per network for these runs (Table 10 caption); the paper states no rounding rule
n: 768
reported_mean: 0.061
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR23
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "and 0.067 ([0.057, 0.078]; by seed 0.049 to 0.083) at h = 6 at cosine 0.5"
reported_inputs: "The samples that both fail the ratio test and are not copies make up 0.048"; "and 0.067 ([0.057, 0.078]; by seed 0.049 to 0.083) at h = 6 at cosine 0.5"; Table 10 caption: "fraction of the 768 samples per network"; value transcribed 0.049 (lowest seed at h = 6) with N = 768
assumptions: each sample is or is not both a ratio-test failure and a non-copy at cosine 0.5, so one network's share is an unweighted mean of binary items over its own samples; "by seed" runs over the three networks at h = 6, so 0.049 is one network's share, and the paper states 768 samples per network for these runs (Table 10 caption); the paper states no rounding rule
n: 768
reported_mean: 0.049
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR24
procedure_id: grim
evidence_anchor: text: Appendix F.1, paragraph Non-member controls (p. 75), "and 0.067 ([0.057, 0.078]; by seed 0.049 to 0.083) at h = 6 at cosine 0.5"
reported_inputs: "The samples that both fail the ratio test and are not copies make up 0.048"; "and 0.067 ([0.057, 0.078]; by seed 0.049 to 0.083) at h = 6 at cosine 0.5"; Table 10 caption: "fraction of the 768 samples per network"; value transcribed 0.083 (highest seed at h = 6) with N = 768
assumptions: each sample is or is not both a ratio-test failure and a non-copy at cosine 0.5, so one network's share is an unweighted mean of binary items over its own samples; "by seed" runs over the three networks at h = 6, so 0.083 is one network's share, and the paper states 768 samples per network for these runs (Table 10 caption); the paper states no rounding rule
n: 768
reported_mean: 0.083
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR25
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.037 (first pair, w/wc = 1.1) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
n: 512
reported_mean: 0.037
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR26
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.125 (first pair, w/wc = 2) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
n: 512
reported_mean: 0.125
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR27
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.107 (first pair, w/wc = 5) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
n: 512
reported_mean: 0.107
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR28
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.086 (first pair, w/wc = 10) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
n: 512
reported_mean: 0.086
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR29
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are" and "0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.039 (second pair, w/wc = 1.1) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
n: 512
reported_mean: 0.039
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR30
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are" and "0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.357 (second pair, w/wc = 2) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
n: 512
reported_mean: 0.357
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR31
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are" and "0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.869 (second pair, w/wc = 5) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
n: 512
reported_mean: 0.869
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR32
procedure_id: grim
evidence_anchor: text: Appendix F.2, paragraph A near-duplicate pair (p. 87), "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are" and "0.039, 0.357, 0.869 and 0.992 for the second"
reported_inputs: "With the bandwidth set to give B = 1, the same 512 sources and the settings above"; "at w/wc = 1.1, 2, 5, 10 the midpoint fractions are 0.037, 0.125, 0.107 and 0.086 for the first pair and 0.039, 0.357, 0.869 and 0.992 for the second; every other source ends at one of the two images, and none is unresolved"; value transcribed 0.992 (second pair, w/wc = 10) with N = 512
assumptions: each of the 512 sources ends at the midpoint or at one of the two images, none unresolved, so a midpoint fraction is an unweighted mean of 512 binary items; values are matched to strengths in the printed order w/wc = 1.1, 2, 5, 10; the paper states no rounding rule
n: 512
reported_mean: 0.992
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR33
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 1.1 wc), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 1.1 wc: sources "2048", τ̃ = 10^2 "0.0015"; value transcribed 0.0015 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
n: 2048
reported_mean: 0.0015
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR34
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 1.1 wc), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 1.1 wc: sources "2048", τ̃ = 10^4 "0.0015"; value transcribed 0.0015 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
n: 2048
reported_mean: 0.0015
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR35
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 2 wc), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 2 wc: sources "2048", τ̃ = 10^2 "0.1406"; value transcribed 0.1406 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
n: 2048
reported_mean: 0.1406
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR36
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 2 wc), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 2 wc: sources "2048", τ̃ = 10^4 "0.1406"; value transcribed 0.1406 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
n: 2048
reported_mean: 0.1406
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR37
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 5 wc), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 5 wc: sources "2048", τ̃ = 10^2 "0.6777"; value transcribed 0.6777 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
n: 2048
reported_mean: 0.6777
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR38
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row triangle (d = 2, N = 3 atoms, w = 5 wc), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row triangle, d 2, N 3, w 5 wc: sources "2048", τ̃ = 10^4 "0.6777"; value transcribed 0.6777 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
n: 2048
reported_mean: 0.6777
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR39
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row simplex (d = 8, N = 9 atoms, w = 5 wc), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row simplex, d 8, N 9, w 5 wc: sources "2048", τ̃ = 10^2 "0.0205"; value transcribed 0.0205 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
n: 2048
reported_mean: 0.0205
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR40
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row simplex (d = 8, N = 9 atoms, w = 5 wc), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row simplex, d 8, N 9, w 5 wc: sources "2048", τ̃ = 10^4 "0.0205"; value transcribed 0.0205 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
n: 2048
reported_mean: 0.0205
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR41
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row rectangle (d = 2, N = 4 atoms, w = 5), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row rectangle, d 2, N 4, w 5: sources "2048", τ̃ = 10^2 "0.2461"; value transcribed 0.2461 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
n: 2048
reported_mean: 0.2461
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR42
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row rectangle (d = 2, N = 4 atoms, w = 5), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row rectangle, d 2, N 4, w 5: sources "2048", τ̃ = 10^4 "0.2461"; value transcribed 0.2461 with N = 2048 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (2048; the table's N column counts atoms, not sources); the paper states no rounding rule
n: 2048
reported_mean: 0.2461
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR43
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row box (d = 8, N = 256 atoms, w = 5), column τ̃ = 10^2
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row box, d 8, N 256, w 5: sources "512", τ̃ = 10^2 "0.0039"; value transcribed 0.0039 with N = 512 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (512; the table's N column counts atoms, not sources); the paper states no rounding rule
n: 512
reported_mean: 0.0039
scale_min: 0
scale_max: 1
rounding_rule: unstated

### RR44
procedure_id: grim
evidence_anchor: table: Table 17 (p. 84), row box (d = 8, N = 256 atoms, w = 5), column τ̃ = 10^4
reported_inputs: Table 17 caption "fraction of Gaussian sources whose profile ξ stays in {|ξ| < 5} at fast time τ̃"; row box, d 8, N 256, w 5: sources "512", τ̃ = 10^4 "0.0020"; value transcribed 0.0020 with N = 512 sources
assumptions: each Gaussian source's profile is or is not inside {|ξ| < 5} at the stated fast time, so the printed fraction is an unweighted mean of binary items over the row's sources entry (512; the table's N column counts atoms, not sources); the paper states no rounding rule
n: 512
reported_mean: 0.0020
scale_min: 0
scale_max: 1
rounding_rule: unstated
