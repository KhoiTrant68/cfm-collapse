### Reviewer Configuration Card #3

**Role**: Peer Reviewer 2
**Display role**: Peer Reviewer 2
**Identity Description**: Researcher in the theory and practice of diffusion and flow-matching models, working on memorisation versus generalisation of the empirical optimum and on classifier-free guidance and compositional generation; trains such models and designs controlled experiments on them.
**Review Focus**:
  1. Check the positioning against the closest prior results on the exact empirical field and on guidance [§2, p. 3; App. C.1, pp. 29–30; Table 7, p. 31; References, pp. 9–12]. These are Wan et al. 2025; Liu & Zuazua 2025, 2026; Jiang & Ma 2026; Azangulov et al. 2026; Cao et al. 2026; Biroli et al. 2024; Bertrand et al. 2025. Check also:
     - whether the comparative statements of the rewritten §2 represent the cited works correctly: "Each replaces the exact field; we keep it and change only how fields are combined"; Cao et al.'s supports, "which excludes finite data"; and "Under positive priors we identify the limits for probability mixtures and bounded nonnegative schedules of bounded variation";
     - whether closely related work is missing from the 57-entry reference list.
  2. Check whether Table 1 places classifier-free guidance as trained in practice correctly among the three regimes, and whether the text says which results apply to it [Table 1, p. 3; §1, pp. 1–2; §4.2.5, p. 6; App. B.3, pp. 24–27; App. C.1, p. 29; Impact Statement, p. 9]. Here practice means condition dropout on shared class or text labels.
  3. Check whether the composition and negative-prompt literature is represented correctly [§2, p. 3; §4.2.5, p. 6; Table 6 and its caption, p. 19; Impact Statement, p. 9]:
     - composition: Liu et al. 2022; Garipov et al. 2023; Du et al. 2023; Bradley et al. 2025; Skreta et al. 2025;
     - negative prompts: Ban et al. 2024; Armandpour et al. 2023; Koulischer et al. 2025;
     - the claim that the blends come from the score-sum conjunction, not its product. Check what the manuscript itself states in support of "whose exact field ends on an atom", which §2 attributes to Appendix SA.2.
  4. Check the design of the learned-field experiments as the manuscript states it [§5, p. 8; §5.2, p. 8; Table 2, p. 7; §4.3, p. 8]: architectures, the oracle input asinh(tx/ε²) centred at a known tie, the number of seeds, dimension d ≤ 2. Check whether the spreads in Table 2 support the statements of §5.2. The protocol, Tables S20–S21 and Figure S8 are checked only if the author adds the extended version.
  5. Check the CIFAR-10 pair computations in the new Figure 2(c) and the claims its caption makes [Fig. 2(c) and caption, p. 6; Fig. 1(d), p. 2; §5.1, p. 8]:
     - the selection "lowest, middle two and highest fraction at 10wc";
     - "the fraction of 512 shared sources";
     - "none below wc";
     - whether the count of pairs agrees across the text: the caption reads "Four of the eight CIFAR-10 pairs", while §5.1 reads "twenty CIFAR-10 pairs";
     - whether the status "an uncertified illustration" (§5.1) is visible where the figure is cited.

     In the same way, check the other exact-field numerical statements of §5.1: the near-threshold collapse of Figure 2(b) and "The 143 of 3841 random signed combinations" [§5.1, p. 8; Fig. 2(b), p. 6].
**Will particularly care about**: Whether the gap between the exact field and trained networks, which the paper reports itself, limits what the results say about memorisation in practice [§4.3, p. 8; §5.2, p. 8].
**Possible blind spots**: May not check the proofs line by line; may not weigh the privacy framing.
