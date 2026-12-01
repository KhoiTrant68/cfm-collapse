# Paper B: response to the 2026-11-30 panel (must-fix items)

Status: applied in the working tree on top of `presentation-revision` (`8aa1987`) + the paper-A changes, not committed.
Build: B_neurips 42 pages (was 39; +3 from the robustness appendix), `??` = 0, no STIX, notation lint clean, main text ends before References on p. 19.
Number gate: only `0.14` (dropped from the abstract, still in the body) and the figure-text `100` disappear; the added numbers are the new robustness tables.

| Item | Status | What changed |
|---|---|---|
| R16 (DA C1, validated) per-trajectory "decided later" | Done | Abstract, intro and conclusion now state the two decisions at model level; the intro says that for a memorising model a single trajectory's outcome can be fixed above σ = 5 (App. D). The "Landing is decided late" contribution is removed. |
| R2 theorem or measurement | Done | Abstract leads with the swap measurement; Contribution 1 is now "Choice without landing"; the theorem is presented as naming what the measurement requires, "our measurements do not test it". Contributions cut from five to four. |
| R3 delta over two-stage / hybrid-sampler work | Done | §2 Hybrid samplers: the prior works already describe an early and a late decision; what is new is (i) the network-first direction, showing a network can fix its image (be in the exact basin) and still not reach it, and (ii) the per-trajectory landing condition. |
| R6 scope | Done (abstract); title open | Abstract scoped to class-conditional EDM on CIFAR-10. **The title is unchanged (author's choice).** |
| R1 theorem not tested / "consistent with" | Done (text); test open | Abstract, contributions, conclusion and §6 say the measurements are compatible with Theorem 4.1 but do not test it; §6 adds that 4.1(b)'s hypothesis holds for most samples that do not land. **Open:** per-sample trapping check (planned items ii, iv). |
| R8 the 88% figure | Done (re-analysis) | New Table `tab:robust-choice` (from stored per-sample outputs, `scripts/paperB_robustness_20261130.py`): =L at σ=1 is 0.896 / 0.880 / 0.996 at the nominal level (Wilson CIs) but 0.830 / 0.831 / 0.993 with the switch at the geometric mean of schedule levels; ≥ 0.97 on samples with d1/d2 < 0.9. Headline now "at least 83% on every model (88% at the nominal level), ≥97% when not near-tied". Top-2 / non-pixel variants are not computable from the stored outputs (stated). |
| R10 threshold sensitivity | Done (re-analysis) | New Table `tab:robust-landing`: landing columns and half/90% landing levels at d1/d2 < 0.2, 1/3, 0.5 and d1 < 3.396. Half-landing for the public model moves from s = 0.166 to 1.132, but under every criterion it comes after half-choice. New Table `tab:robust-ratio`: d1/d2 quartiles per level (no gap near 1/3). At 1/3 the script reproduces all 88 checked printed numbers. |
| R13 reconcile with Bertrand / Liu | Done | New Table `tab:time-axes` on t = 1/(1+σ); §2 replaces "close to when Bertrand et al. find the image determined" with: their switch times (t = 0.15–0.3) fall where no public-model sample lands under our criterion, and the comparison is not like for like (models, criteria, latent space). |
| R4 sampling-time vs training-time account | Done (text); test open | §2 Two times states the extra prediction (a non-memorising model fails to land from the exact state) and points to Table 7; the cross-training-time comparison (planned item vi) is not run. |
| R9 predictions / refutation | Done (text) | §5.3: the predictions carry no verifiable timestamp, were not derived from the theorem, and the refutation criterion is stated; the refuted prediction was already reported as such. |
| R11 training-recipe confound | Done (text) | §6: subset models 10 Mimg without augmentation (1000-image 0.5 Mimg), public model 200 Mimg with non-leaking augmentation (Karras et al. 2022) — **please verify the public recipe against the EDM release** — so the contrast is not training-set size alone. |
| R12 causal "late field" sentence | Done | §5.4: landing depends on both the late field and the handed state (window swaps); a fixed-handed-state control is not run. |
| R14 companion overlap | Done | New §3 paragraph: Props 3.1–3.2 and Thm 3.3 are shared with the companion; Thms 4.1, 4.2, Appendices A–B results on trained fields and all experiments are not. The atomless statement is now self-contained (bi-Lipschitz ⇒ null sets to null sets ⇒ absolutely continuous). |
| R15 implications | Done | §7 Implications: what the swaps imply for a deployer (a field swap at the choice levels does not stop a memorising model; 93% of its images are chosen at s = 5), with the two-stage mitigation reading labelled a hypothesis, untested. |
| R5 registered forward prediction | Open | Needs new runs (planned items ii / iii). |
| R7 replicate swaps (2000-image, second 500-image, seeds) | Open | Needs GPU (planned item iii); §6 already lists the omission. |

Not touched: proofs, the "Use of large language models" paragraph.
