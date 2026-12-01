# Paper B: citation check (academic-paper `citation-check` mode)

Date: 2026-12-01. Agent: citation_compliance_agent. Style: natbib author-year (plainnat for NeurIPS; iclr2027_conference.bst / tmlr.bst otherwise). APA rules were not applied. This was a read-only check: no paper file was edited.

Inputs: `paper_mechanism/main.tex`, `paper_mechanism/neurips_checklist.tex`, `paper_mechanism/refs.bib` (79 entries), `submit/pdf/B_neurips.pdf`.

Sources: arXiv export API and abs pages (including earlier versions), PMLR v235/v267/v306 index pages, papers.nips.cc (2018, 2022–2024, BibTeX for one entry), OpenReview API (venue, TMLR records), CVF open access (CVPR 2023, CVPR 2025, CVPR 2026 Findings), Crossref (DOIs), JMLR pages, GitHub (NVlabs/edm), the CIFAR page at cs.toronto.edu, library and publisher catalogues for books. For the pinpoint checks we read the full text of the arXiv PDFs. DBLP and Semantic Scholar refused automated requests (bot challenge / HTTP 429), so we did not use them.

## Summary

**78 entries checked (companionA skipped on purpose): 77 VERIFIED, 1 METADATA_ERROR, 0 NOT_FOUND, 0 UNVERIFIED.** Pinpoint claims: 12 checked, 12 VERIFIED. Licence claims: EDM VERIFIED, CIFAR-10 VERIFIED, MNIST UNVERIFIED. Orphans: 0 cite keys missing from refs.bib, 24 bib entries never cited.

| Metric | Value |
|---|---|
| `\cite*` commands (main.tex + checklist) | 91 commands, 125 key uses |
| Distinct keys cited | 55 |
| refs.bib entries | 79 |
| Cite keys with no bib entry | 0 |
| Bib entries never cited | 24 |
| Unresolved citations in B_neurips.pdf | 0. The only "(?)" in the extracted text is the figure axis label "velocity error to $(\star)$" (from `scripts/figures/make_paperB_figures_v2.py:523`), which pdftotext garbles; it is not a citation. |
| Self-citation | 1 key (`companionA`, 3 uses) out of 55 keys |
| Cited works from 2022 on | 51/55 |
| Author-year label collisions | `li2026memory`/`li2026kinetic` print as "Li et al., 2026a/2026b"; natbib applies the suffixes automatically and consistently |

## 1. Entry-by-entry metadata

The fixed entries the brief singled out (khalil2002nonlinear, chen2023probability, li2024towards, krizhevsky2009learning, lecun1998gradient) all check out.

| Key | Status | What is wrong | Correct value / source |
|---|---|---|---|
| chidambaram2024guidance (not cited) | METADATA_ERROR | Listed as "arXiv preprint arXiv:2409.13074", but the paper appeared at NeurIPS 2024. Title and authors are correct. | `@inproceedings`, booktitle = Advances in Neural Information Processing Systems (NeurIPS), volume 37, year 2024. https://papers.nips.cc/paper_files/paper/2024/hash/9a3942c235daa9c5f62a8598ae81a946-Abstract-Conference.html ; https://openreview.net/forum?id=AdS3H8SaPi |
| khalil2002nonlinear | VERIFIED | none | Khalil, *Nonlinear Systems*, 3rd ed., Prentice Hall, 2002 (ISBN 9780130673893). Ch. 9 is "Stability of Perturbed Systems"; §9.1 is "Vanishing Perturbation". https://www.pearson.com/en-us/subject-catalog/p/nonlinear-systems/P200000003306/9780130673893 |
| chen2023probability | VERIFIED | none | NeurIPS 36 (2023); authors and order match. https://papers.nips.cc/paper_files/paper/2023/hash/d84a27ff694345aacc21c72097a69ea2-Abstract-Conference.html ; arXiv:2305.11798 |
| li2024towards | VERIFIED | none. The bib title matches the ICLR 2024 version. The arXiv version (2306.09251) is titled "Towards **Faster** Non-Asymptotic Convergence …"; do not add that arXiv id with the ICLR title without noting the difference. | https://openreview.net/forum?id=4VGEeER6W9 (ICLR 2024 poster) |
| krizhevsky2009learning | VERIFIED | none | Title, author and year as given on the dataset page, which asks users to cite this tech report. https://www.cs.toronto.edu/~kriz/cifar.html |
| lecun1998gradient | VERIFIED | none (optional: add doi 10.1109/5.726791) | Proc. IEEE 86(11):2278–2324, 1998. https://doi.org/10.1109/5.726791 |
| baptista2025memorization | VERIFIED | none | arXiv:2501.15785v2, 18 Mar 2025 |
| pidstrigach2022manifolds | VERIFIED | none | NeurIPS 2022 proceedings |
| gu2023memorization | VERIFIED | none | TMLR 2025. https://openreview.net/forum?id=D3DBqvSDbj |
| kadkhodaie2024generalization | VERIFIED | none | ICLR 2024 (arXiv:2310.02557 journal-ref) |
| biroli2023diffusion | VERIFIED | none (optional doi 10.1088/1742-5468/acf8ba) | Crossref: JSTAT 2023(9):093402 |
| kamb2024creativity | VERIFIED | none | PMLR 267:28795–28831 |
| physicscfm2026 (not cited) | VERIFIED | none. The bib comment about v1/v2 (different title, six authors) is correct. | arXiv:2603.14135v3 |
| sesmat2026leaks | VERIFIED | none. The bib title includes "the", as PMLR does; arXiv v3 omits it. | PMLR 306:109269–109293 |
| gradvar2025 (not cited) | VERIFIED | none | NeurIPS 2025 spotlight. https://openreview.net/forum?id=pVaqdFlUAO ; arXiv:2510.18118 |
| yoon2023memorization | VERIFIED | none | 1st SPIGM workshop @ ICML 2023. https://openreview.net/forum?id=shciCbSk9h |
| carlini2023extracting | VERIFIED | none (optional pages 5253–5270) | USENIX Security '23 |
| somepalli2023diffusion | VERIFIED | none (optional pages 6048–6058) | CVPR 2023, CVF open access |
| buchanan2025edge | VERIFIED | none | NeurIPS 2025 poster. https://openreview.net/forum?id=rWW5wdECl8 |
| ho2022classifier (not cited) | VERIFIED | none | NeurIPS 2021 DGM workshop (arXiv comment) |
| lipman2023flow | VERIFIED | none | ICLR 2023 (OpenReview hv4gj2OUfY) |
| albergo2023building | VERIFIED | none | ICLR 2023 |
| albergo2023stochastic | VERIFIED | none | JMLR 26(209):1–80, 2025. https://www.jmlr.org/papers/v26/23-1605.html |
| liu2023rectified | VERIFIED | none | ICLR 2023. https://iclr.cc/virtual/2023/poster/11266 |
| tong2024improving | VERIFIED | none | TMLR (OpenReview CD9Snc73AW); arXiv v4, 2024 |
| nadaraya1964estimating (not cited) | VERIFIED | none | Crossref 10.1137/1109020: 9(1):141–142 |
| watson1964smooth (not cited) | VERIFIED | none. We could not confirm the issue number (4) independently. | Sankhyā A 26:359–372 (Bielefeld PUB record 2715511) |
| ho2022cascaded (not cited) | VERIFIED | none | JMLR 23(47):1–33 |
| sadat2024cads (not cited) | VERIFIED | none | ICLR 2024 (arXiv:2310.17347 journal-ref) |
| scarvelis2025closedform | VERIFIED | none | TMLR 2025 (OpenReview JkMifr17wc) |
| chen2026scoresmoothing | VERIFIED | none | ICLR 2026 poster (OpenReview O33LAUliUF) |
| smola2026support (not cited) | VERIFIED | none | arXiv:2605.13386v1 |
| somepalli2023copying (not cited) | VERIFIED | none | NeurIPS 36:47783–47803 (NeurIPS BibTeX) |
| hartman2002ode (not cited) | VERIFIED | none | SIAM Classics in Applied Mathematics 38, 2002, a corrected reprint of the 2nd edition |
| ambrosio2008gradient (not cited) | VERIFIED | none | Birkhäuser, 2nd ed. 2008, doi 10.1007/978-3-7643-8722-8 |
| tsybakov2009nonparametric (not cited) | VERIFIED | none | Springer, 2009 (Open Library) |
| gyorfi2002distribution (not cited) | VERIFIED | none | Springer Series in Statistics, 2002, doi 10.1007/b97848 |
| graf2000quantization (not cited) | VERIFIED | none | LNM 1730, Springer, 2000, doi 10.1007/BFb0103945 |
| bertrand2025closed | VERIFIED | none | NeurIPS 2025 oral (OpenReview kVz9uvqUna) |
| gao2024flow | VERIFIED | none (no archival venue found) | arXiv:2410.23594v1 |
| pfrommer2025conditional (not cited) | VERIFIED | none. The NeurIPS title differs from the arXiv title, as the bib note says. | NeurIPS 2025 poster (OpenReview Z2lWGBx2v2) |
| biroli2024dynamical | VERIFIED | none | Nat. Commun. 15, 9957 (2024), doi verified on Crossref |
| li2026memory | VERIFIED | none | arXiv:2606.08554v1 |
| jain2025attraction | VERIFIED | none. The pages and DOI check out on Crossref. | CVPR 2025, 12871–12879, doi 10.1109/CVPR52734.2025.01201 |
| briq2026tracing | VERIFIED | none. Optional: OpenReview also lists an ATTRIB 2026 workshop version. | arXiv:2608.30081v2 |
| jacot2018neural (not cited) | VERIFIED | none | NeurIPS 2018 proceedings |
| rahaman2019spectral (not cited) | VERIFIED | none | ICML 2019 (arXiv:1806.08734 journal-ref) |
| liu2025pde | VERIFIED | none | arXiv:2511.05940v3, 7 Oct 2026 |
| liu2026geometric | VERIFIED | none. The v1 title given in the note is correct. | arXiv:2605.12231v2, 29 Oct 2026 |
| benton2024error | VERIFIED | none | TMLR 02/2024 (PDF header; OpenReview uqQPyWFDhY) |
| beltran2026reward | VERIFIED | none. arXiv and OpenReview write the third author as "Zhang Xiaofeng"; the bib's "Xiaofeng Zhang" gives the correct BibTeX surname, Zhang. | NeurIPS 2026 poster (OpenReview ZEUZR2yKyB); arXiv:2606.19162v1 |
| kynkaanniemi2024interval | VERIFIED | none | NeurIPS 2024 proceedings |
| hale1980ode (not cited) | VERIFIED | none | 2nd ed., Krieger, Huntington NY, 1980 (WorldCat 5170595) |
| niedoba2024mechanistic | VERIFIED | none | PMLR 267:46389–46411 |
| dwork2014algorithmic (not cited) | VERIFIED | none. Crossref gives pages 211–487, but the monograph and DBLP give 211–407, as the bib does. | doi 10.1561/0400000042 |
| karras2022elucidating | VERIFIED | none | NeurIPS 35 (2022) |
| dodson2026calm | VERIFIED | none | PMLR 306:25643–25694 |
| lopezamado2026modes | VERIFIED | none | arXiv:2609.39648v1 |
| jaziri2026spectral | VERIFIED | none. arXiv misspells the last author as "Visvanthan"; the bib's "Visvanathan" is right. | arXiv:2611.01775v1 |
| verma2026early | VERIFIED | none | arXiv:2610.11670v1 |
| cheng2026privacy | VERIFIED | none | arXiv:2610.27710v3 |
| bonnaire2025why | VERIFIED | none | NeurIPS 2025 oral (OpenReview BSZqpqgqM0) |
| kim2025how | VERIFIED | none | NeurIPS 2026 poster (OpenReview 2b5I5iwFrW) |
| bradley2024cfg (not cited) | VERIFIED | none | TMLR 2025 (OpenReview zrWNtzSZsf bibtex) |
| pham2025memorization | VERIFIED | none (only workshop versions exist) | arXiv:2505.21777v3 |
| aithal2024hallucinations (not cited) | VERIFIED | none | NeurIPS 37 (2024) |
| liu2022composable (not cited) | VERIFIED | none | ECCV 2022 (arXiv comment) |
| karras2024autoguidance (not cited) | VERIFIED | none | NeurIPS 2024 proceedings |
| wen2024detecting | VERIFIED | none | ICLR 2024 oral (OpenReview 84n3UwkH7b) |
| raya2023ssb | VERIFIED | none | NeurIPS 2023 proceedings |
| guillemin1974differential (not cited) | VERIFIED | none | Prentice-Hall, 1974 (Open Library) |
| shah2025ambient | VERIFIED | none | PMLR 267:54143–54166 |
| li2024critical | VERIFIED | none | PMLR 235:27474–27498 |
| kaiser2026structural | VERIFIED | none | arXiv:2603.13419v3, 8 Oct 2026 (v1 had another title) |
| companionA | skipped | Anonymised on purpose; we did not try to resolve it. | — |
| liu2025navigation | VERIFIED | none | CVPR 2026 Findings, 2649–2658 (CVF open access) |
| li2026kinetic | VERIFIED | none | PMLR 306:67431–67472 |
| favero2025bigger | VERIFIED | none | TMLR 2026 (OpenReview P6r9OxZ1vm) |
| wan2025elucidating | VERIFIED | none. The bib title matches PMLR; arXiv v4 renamed it "… with Respect to Data Geometries and Denoisers". | PMLR 267:62020–62083 |

Optional fields that are missing but are not errors: DOIs for lecun1998gradient, biroli2023diffusion and jain (jain already has one); page ranges for carlini2023extracting and somepalli2023diffusion.

## 2. Pinpoint and attributed claims

| Location | Citation | Claim in paper | Status | Evidence |
|---|---|---|---|---|
| main.tex:357 | wan2025elucidating, Thm 5.3 | The FM ODE reproduces any finite data law | VERIFIED | Thm 5.3 (arXiv v4): Ψ₁ exists a.e. and (Ψ₁)#p_prior = p under Assumption 5.2. The text after the assumption says "Any discrete distribution satisfies the assumptions with k = 0." |
| main.tex:536 | same, Thm 5.3 | Covers any finite law with positive weights | VERIFIED | Same as above |
| main.tex:359, 498 | baptista2025memorization, Thm 6.4 | The optimal conditional score sees only the examples carrying the queried label | VERIFIED | Thm 6.4 (v2): s_N(x,y_j,t) is a sum over n ∈ I_j, the samples with label y_j; it is undefined for y outside the data set |
| main.tex:360 | liu2025pde, Thm 3.7, v3 | Almost every deterministic trajectory of the exact score ends on a training example | VERIFIED | Thm 3.7(i) (v3): for Lebesgue-a.e. x_T the trajectory has a limit in S = supp(u₀). The text after the theorem says that for empirical data it converges to a training sample. |
| main.tex:362 | liu2026geometric, Thm 2.5, v2 | Mixing or guiding two exact scores with a fixed weight gives finitely many equilibria, which need not be training examples | VERIFIED | Thm 2.5(i): E_λ is finite and every trajectory converges to some y* ∈ E_λ, for fixed λ ≥ 0 and finite atomic laws. E_λ is defined by x ∈ λ conv Π₁(x) + (1−λ) conv Π₂(x), so its points are generally not atoms. |
| main.tex:444 | benton2024error, Sec. 3 and Thm 1 | Small regression error without stability control gives poor endpoint guarantees | VERIFIED | Thm 1: W₂ ≤ ε exp(∫L_t) requires a Lipschitz bound (Assumption 3). Sec. 3 explains that without smoothness the L2 error can be arbitrarily small while the endpoint error is large. |
| main.tex:445 | beltran2026reward, App. D, Props D.1, D.3 | Same claim | VERIFIED | Prop. D.1: sup_t L2 error ≤ ε, yet the endpoint reward gap is ≥ 1−2δ. Prop. D.3: a radial-shell construction with small L2 error drives the endpoint reward down to η+δ. |
| main.tex:446–447 | li2024towards | Guarantees for the deterministic PF sampler require control of the score's Jacobian | VERIFIED | Assumption 2 is a bound on the Jacobian estimation error ε_Jacobi. The text says "our theory for the deterministic sampler relies on both Assumptions 1 and 2", and §3.2.1 shows that Assumption 1 alone is insufficient. |
| main.tex:446–447 | chen2023probability | … or a corrector step | VERIFIED | Abstract: "the probability flow ODE implementation (together with a corrector step)"; DPOM and DPUM use Langevin correctors. (They assume an L-Lipschitz true score, not Jacobian accuracy of the estimate; the "or" in the sentence covers this.) |
| main.tex:448 | li2026memory, Thms 4–5 | Distance from the Euler endpoint to the training set bounded by the training loss under a bounded density ratio; a lower bound under non-cancellation and comparability assumptions | VERIFIED | Thm 4 (Assumptions 1 and 3; Assumption 3 is dν_k/dρ_{t_k} ≤ Γ) bounds dist(Z₀ʰ, X) by √(ΓA_h L_train/η) plus a residual. Thm 5 (Assumption 4 is non-cancellation and comparability) bounds the mean-square deviation from the selected X_i from below. "Implies the risk-transfer condition … with K equal to the bound" is the paper's own inference and was not checked against the source. |
| main.tex:454 | pidstrigach2022manifolds, Thm 2 | Reverse SDE: a learned score at bounded distance from the empirical one returns only training examples | VERIFIED | Thm 2: "if ‖s(x,t) − ∇log p̂_t‖ is bounded, then Assumption 2 holds, and the SGM has memorized its training data" |
| main.tex:647 | khalil2002nonlinear, Ch. 9 | Classical vanishing-perturbation argument | VERIFIED (at the table-of-contents level) | Ch. 9 is "Stability of Perturbed Systems" and §9.1 is "Vanishing Perturbation" (Pearson and Schweitzer catalogue tables of contents). We did not read the book's text. |

## 3. "Assets and licenses" (main.tex:2299–2303) and checklist item 12 (neurips_checklist.tex:198)

| Claim | Status | Evidence |
|---|---|---|
| The EDM code and its public class-conditional CIFAR-10 checkpoint are under CC BY-NC-SA 4.0 | VERIFIED | NVlabs/edm LICENSE.txt is "Attribution-NonCommercial-ShareAlike 4.0 International". The README says "All material, including source code and pre-trained models, is licensed under … CC BY-NC-SA 4.0". `edm-cifar10-32x32-cond-vp.pkl` is one of these models; only the `baseline-*-uncond-*` pickles derive from Apache-2.0 models. https://github.com/NVlabs/edm |
| CIFAR-10: no licence stated by its distributor | VERIFIED | https://www.cs.toronto.edu/~kriz/cifar.html has no licence or terms text; it only asks users to cite the tech report |
| MNIST: no licence stated by its distributors | UNVERIFIED | On 2026-12-01, http://yann.lecun.com/exdb/mnist/ returned a bare Apache directory index with no licence text, https failed (connection refused), and the Wayback Machine could not be fetched. Third-party mirrors disagree and none of them is the distributor: Voxel51 says CC BY-SA 3.0, the Hugging Face card says MIT, mldata says CC0. The claim "found no license stated" is consistent with what we could see but has not been checked against the original page. MNIST is also derived from NIST SD-1/SD-3; the paper says nothing about this. |

## 4. Orphans

**Cite keys with no bib entry: none.** All 55 keys resolve, and the PDF has no "?" citations.

**Bib entries never cited (24).** natbib only prints cited entries, so these do not appear in the PDF. Several are marked as kept in sync with paper_theory/refs.bib.

aithal2024hallucinations, ambrosio2008gradient, bradley2024cfg, chidambaram2024guidance, gradvar2025, graf2000quantization, guillemin1974differential, gyorfi2002distribution, hale1980ode, hartman2002ode, ho2022cascaded, ho2022classifier, jacot2018neural, karras2024autoguidance, liu2022composable, nadaraya1964estimating, pfrommer2025conditional, physicscfm2026, rahaman2019spectral, sadat2024cads, smola2026support, somepalli2023copying, tsybakov2009nonparametric, watson1964smooth.

## 5. Corrections

None were applied, because the check was read-only. Suggested change (an uncited entry, so it has no effect on the PDF):

```bibtex
@inproceedings{chidambaram2024guidance,
  author    = {Muthu Chidambaram and Khashayar Gatmiry and Sitan Chen and Holden Lee and Jianfeng Lu},
  title     = {What does guidance do? {A} fine-grained analysis in a simple setting},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  volume    = {37},
  year      = {2024},
  note      = {arXiv:2409.13074}
}
```

Items for the authors to decide:
1. MNIST licence sentence. Confirm against the original LeCun/Cortes/Burges page, or reword to something like "no licence is stated on the distribution page".
2. Optional DOIs and page ranges (see the end of §1).
