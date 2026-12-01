# Paper A: citation check (2026-12-01)

Mode: academic-paper `citation-check` (citation_compliance_agent), run read-only on the paper. The style is natbib author-year with `tmlr.bst` / `iclr2027_conference.bst`, so this report checks the bib entries for internal consistency and correctness. It does not apply APA rules.

Inputs: `paper_theory/main.tex`, `paper_theory/refs.bib` (81 entries), and the built PDF `submit/pdf/A_tmlr.pdf` (used to check the printed reference list).

**Summary: 81 entries. 78 VERIFIED, 3 METADATA_ERROR (1 substantive, 2 capitalisation only), 0 NOT_FOUND, 0 UNVERIFIED. Pinpoint claims: all 44 citations with an optional argument were checked, grouped into 27 rows; 26 VERIFIED (3 of them against the table of contents only), 1 PARTIAL (azangulov2026adaptive, Theorem 3, cited 4 times), 0 UNVERIFIED. Orphans: 0 missing keys, 14 uncited entries (none of them printed).**

## Sources used

- arXiv API (`export.arxiv.org/api/query`) for all 56 entries that carry an arXiv id: title, authors, versions, journal_ref, comments.
- The arXiv PDFs of every work cited with a pinpoint, at the version the bib or text names: 2605.12231v2, 2607.19725v2, 2505.19367v2, 2605.07220v2, 2501.15785v2, 2603.14135v3, 2512.18736v1, 2511.05940v3, 2412.18730v4, 2305.16860v2.
- The PMLR volume indexes v202, v235, v267, v300 and v306, the TMLR accepted-papers list (jmlr.org/tmlr/papers), the JMLR v26 page, and the NeurIPS 2018/2022/2024 and ICLR 2024 proceedings indexes.
- Crossref, for the DOIs and the classic articles and books. Semantic Scholar's match API was used only partly, because it rate-limited (429). Open Library was used for the older books.
- The author-hosted PDF of Sontag (sontaglab.org).
- Web search and fetch for NeurIPS, ICLR and ICML virtual pages where no index was reachable. DBLP and OpenReview refused automated access (bot challenge), so neither was used directly.

## Entry table

All 81 entries. "Cited" = cited in main.tex.

| key | cited | status | what is wrong | correct value and source |
|---|---|---|---|---|
| vastola2025generalization | yes | **METADATA_ERROR** | `@misc` with only `note = {arXiv:2504.12532}`, so the printed entry shows no venue. The paper was published at ICLR 2025. | `@inproceedings`, booktitle = International Conference on Learning Representations (ICLR), 2025. Source: arXiv journal_ref "The Thirteenth International Conference on Learning Representations, 2025. https://openreview.net/forum?id=7lUdo8Vuqa" (https://arxiv.org/abs/2504.12532). Title, author and year are correct. |
| skreta2025superposition | yes | **METADATA_ERROR** (capitalisation only) | `It{\^o}` is not brace-protected as a word, so tmlr.bst prints "using the itô density estimator" in lowercase (PDF p. 25). | `{It\^{o}}` or `{It{\^o}}`, which prints "Itô". The metadata is otherwise correct (https://arxiv.org/abs/2412.17762; ICLR 2025 spotlight according to the arXiv comment). |
| somepalli2023diffusion | yes | **METADATA_ERROR** (capitalisation only) | Sentence-casing lowercases the word after "?": the PDF prints "Diffusion art or digital forgery? investigating data replication…". | `{I}nvestigating`. The metadata is correct: CVPR 2023, pp. 6048–6058, doi 10.1109/CVPR52729.2023.00586 (Crossref). |
| baptista2025memorization | yes | VERIFIED | – | arXiv 2501.15785v2 (18 Mar 2025); no journal version found |
| pidstrigach2022manifolds | yes | VERIFIED | – | arXiv 2206.01018; NeurIPS 2022 (S2: conf/nips/Pidstrigach22) |
| gu2023memorization | yes | VERIFIED | Key year (2023) differs from the year field (2025); cosmetic. | TMLR, Feb 2025 (TMLR list) |
| kadkhodaie2024generalization | yes | VERIFIED | – | ICLR 2024 proceedings index |
| biroli2023diffusion | yes | VERIFIED | DOI could be added: 10.1088/1742-5468/acf8ba | Crossref: JSTAT 2023(9) 093402 |
| kamb2024creativity | yes | VERIFIED | – | PMLR 267:28795–28831 |
| physicscfm2026 | yes | VERIFIED | – | arXiv 2603.14135v3: 7 authors and the v3 title match |
| sesmat2026leaks | yes | VERIFIED | The arXiv v3 title has no "the" ("Characterising Membership Signals"). The bib matches the PMLR title. | PMLR 306:109269–109293 |
| gradvar2025 | no | VERIFIED | – | NeurIPS 2025 (S2: conf/nips/ReuDBV25), arXiv 2510.18118 |
| yoon2023memorization | yes | VERIFIED | – | ICML 2023 SPIGM workshop (icml.cc/virtual/2023/28053; mlanthology) |
| carlini2023extracting | yes | VERIFIED | Pages 5253–5270 could be added | USENIX Security 2023 (S2/DBLP) |
| somepalli2023copying | yes | VERIFIED | – | NeurIPS 36 (papers.nips.cc); pages as in the standard record |
| buchanan2025edge | yes | VERIFIED | – | NeurIPS 2025 (Crossref NeurIPS 38, doi 10.52202/085713-3213) |
| ho2022classifier | yes | VERIFIED | Key 2022 / year 2021: the workshop version is 2021, which is fine. | arXiv comment: NeurIPS 2021 DGMs workshop |
| lipman2023flow | yes | VERIFIED | – | ICLR 2023 (iclr.cc/virtual/2023/poster/11309) |
| albergo2023building | yes | VERIFIED | – | arXiv comment "ICLR 2023" |
| albergo2023stochastic | yes | VERIFIED | – | JMLR 26(209):1–80, 2025 (jmlr.org) |
| liu2023rectified | yes | VERIFIED | – | ICLR 2023 (S2/DBLP conf/iclr/LiuG023) |
| tong2024improving | no | VERIFIED | – | TMLR, Mar 2024 (TMLR list) |
| nadaraya1964estimating | yes | VERIFIED | DOI could be added: 10.1137/1109020 | Crossref |
| watson1964smooth | yes | VERIFIED | – | Sankhyā A 26(4):359–372 (S2) |
| ho2022cascaded | yes | VERIFIED | – | JMLR 23(47):1–33 (S2/DBLP) |
| sadat2024cads | yes | VERIFIED | – | ICLR 2024 proceedings index |
| scarvelis2025closedform | yes | VERIFIED | – | TMLR, May 2025 (TMLR list) |
| chen2026scoresmoothing | yes | VERIFIED | – | arXiv journal_ref: ICLR 2026 |
| smola2026support | yes | VERIFIED | – | arXiv 2605.13386 (submitted to NeurIPS 2026; no acceptance found) |
| hartman2002ode | yes | VERIFIED | Series volume 38 could be added | Crossref doi 10.1137/1.9780898719222, 2nd ed., SIAM 2002 |
| ambrosio2008gradient | yes | VERIFIED | – | Birkhäuser, Lectures in Math. ETH Zürich, 2nd ed. 2008 (Springer) |
| tsybakov2009nonparametric | no | VERIFIED | – | Crossref doi 10.1007/b13794 |
| gyorfi2002distribution | no | VERIFIED | – | S2/DBLP doi 10.1007/b97848 |
| graf2000quantization | yes | VERIFIED | – | LNM 1730, Springer 2000 (Crossref) |
| bertrand2025closed | yes | VERIFIED | – | NeurIPS 2025 oral (neurips.cc/virtual/2025/oral/116379) |
| gao2024flow | yes | VERIFIED | – | arXiv 2410.23594v1; no venue found |
| pfrommer2025conditional | yes | VERIFIED | – | NeurIPS 2025 title "Is Your Diffusion Model Actually Denoising?" (S2, doi 10.52202/085713-3157) |
| biroli2024dynamical | yes | VERIFIED | – | Crossref: Nat. Commun. 15, 9957 |
| li2026memory | yes | VERIFIED | – | arXiv 2606.08554 |
| jain2025attraction | yes | VERIFIED | – | Crossref: CVPR 2025, pp. 12871–12879 |
| briq2026tracing | no | VERIFIED | – | arXiv 2608.30081 |
| jacot2018neural | no | VERIFIED | – | NeurIPS 2018 proceedings index |
| rahaman2019spectral | no | VERIFIED | – | ICML 2019 (S2/DBLP), PMLR 97:5301–5310 |
| jiang2026guidance | yes | VERIFIED | – | arXiv 2607.19725v2 |
| liu2025pde | yes | VERIFIED | – | arXiv 2511.05940v3 (7 Oct 2026) |
| liu2026geometric | yes | VERIFIED | – | arXiv 2605.12231v2: the title matches v2 |
| azangulov2026adaptive | yes | VERIFIED | – | PMLR 300:4087–4095 |
| wan2025elucidating | yes | VERIFIED | The arXiv API title is stale ("with Respect to Data Geometries…"). The v4 PDF and PMLR titles match the bib. | PMLR 267:62020–62083 |
| cao2026robustness | yes | VERIFIED | – | arXiv 2605.07220v2 |
| benton2024error | yes | VERIFIED | – | TMLR, Feb 2024 (TMLR list) |
| beltran2026reward | no | VERIFIED | – | NeurIPS 2026 poster (neurips.cc/virtual/2026/poster/151614) |
| kynkaanniemi2024interval | yes | VERIFIED | The URL and `note` both print the arXiv id (shown twice in the PDF), and the booktitle lacks "(NeurIPS)" unlike the other entries. | NeurIPS 2024 (arXiv comment) |
| chidambaram2024guidance | yes | VERIFIED | – | Crossref doi 10.52202/079017-2698, pp. 84968–85005 |
| cai2026particle | yes | VERIFIED | – | arXiv 2609.06947v1 |
| du2023reduce | yes | VERIFIED | "Will Sussman Grathwohl" matches PMLR | PMLR 202:8489–8510 |
| sontag1998mathematical | yes | VERIFIED | – | 2nd ed., Springer 1998 (Open Library; author PDF) |
| hale1980ode | no | VERIFIED | – | Krieger 1980 (Open Library) |
| niedoba2024mechanistic | yes | VERIFIED | – | PMLR 267:46389–46411 |
| dwork2014algorithmic | yes | VERIFIED | DOI could be added: 10.1561/0400000042 | S2/DBLP: FnT TCS 9(3–4):211–407 |
| karras2022elucidating | no | VERIFIED | – | NeurIPS 2022 proceedings index |
| dodson2026calm | no | VERIFIED | – | PMLR 306:25643–25694 |
| lopezamado2026modes | no | VERIFIED | – | arXiv 2609.39648 |
| jaziri2026spectral | no | VERIFIED | arXiv metadata misspells "Visvanthan"; the bib's "Visvanathan" is correct | arXiv 2611.01775 |
| verma2026early | no | VERIFIED | – | arXiv 2610.11670 |
| bonnaire2025why | yes | VERIFIED | – | NeurIPS 2025 oral (arXiv comment) |
| kim2025how | yes | VERIFIED | Key year 2025 / year 2026; cosmetic | NeurIPS 2026 (arXiv v2 comment) |
| bradley2024cfg | yes | VERIFIED | – | TMLR, Aug 2025 (TMLR list) |
| pham2025memorization | yes | VERIFIED | – | arXiv 2505.21777v3; no archival venue found |
| aithal2024hallucinations | yes | VERIFIED | – | NeurIPS 37 (proceedings.neurips.cc) |
| liu2022composable | yes | VERIFIED | – | Crossref: ECCV 2022, LNCS, pp. 423–439 |
| karras2024autoguidance | yes | VERIFIED | – | NeurIPS 2024 proceedings index |
| wen2024detecting | yes | VERIFIED | – | ICLR 2024 oral (iclr.cc) |
| raya2023ssb | yes | VERIFIED | – | NeurIPS 36 (proceedings.nips.cc) |
| guillemin1974differential | yes | VERIFIED | – | Prentice-Hall 1974 (Open Library) |
| dockhorn2023differentially | yes | VERIFIED | – | TMLR, Sep 2023 (TMLR list) |
| duan2023are | yes | VERIFIED | – | PMLR 202:8717–8730 |
| matsumoto2023membership | yes | VERIFIED | Pages 77–83 could be added | Crossref: 2023 IEEE SPW, doi 10.1109/SPW59333.2023.00013 |
| bradley2025mechanisms | yes | VERIFIED | – | PMLR 267:5319–5354 |
| wu2024theoretical | yes | VERIFIED | – | PMLR 235:53291–53327 |
| chen2024memorizationfree | yes | VERIFIED | – | Crossref: CVPR 2024, pp. 8425–8434 |
| miglior2026compflow | yes | VERIFIED | – | ICML 2026, 2nd Workshop on Compositional Learning, poster (icml.cc/virtual/2026/69353). I could not open the OpenReview page (bot check), so the "non-archival" label is unconfirmed. |

Every entry's authors, author order and title were compared against the arXiv record or the proceedings record named above. No mismatch was found apart from the rows that note one.

### Consistency notes (do not affect status)

- Some ICML, NeurIPS and CVPR entries carry volume and pages (kamb, niedoba, wan, sesmat, du, chidambaram, jain, somepalli2023copying) while others of the same kind do not (duan, bradley2025mechanisms, wu2024, carlini, somepalli2023diffusion, chen2024). The values are listed in the table if uniform entries are wanted.
- arXiv-only entries mix three styles: `@misc` + eprint (baptista), `@article` with `journal = {arXiv preprint …}`, and a version note with a versioned URL. Only baptista and jiang carry an arXiv DOI.
- `companionA`: no entry or citation with this key exists in refs.bib or main.tex.

## Pinpoint-claim table

All locators below were checked against the version the paper names, or against the arXiv version that matches the venue version.

| main.tex line(s) | citation | status | finding |
|---|---|---|---|
| 372, 429–434, 2274, 2339 | liu2026geometric Thm 2.5 (v2) | VERIFIED | Thm 2.5 covers empirical (finite atomic) laws at fixed λ≥0. Every trajectory converges to some y*∈E_λ. Part (ii) gives the strict-cell rate. |
| 433–434, 2281, 2320, 806–808 | liu2026geometric Remark 2.7 | VERIFIED | 1-D example: the trajectory started at 0 stays there, although 0 is a strict local maximum, so convergence cannot be strengthened to convergence to a local minimum. |
| 434 | liu2026geometric Sec. 7 | VERIFIED | Sec. 7(iv), "Endpoint selection and terminal distributions", leaves reachability and selection open. |
| 714 (table) | liu2026geometric Lemma 5.5 | VERIFIED | Energy estimate ∂_τV_τ = −4t I_λ ≤ b_B, where I_λ is a weighted KL of the posterior to the prior u_{0,k}. This matches "relative entropy to a positive prior". |
| 887–889, 2312–2313 | liu2026geometric Thm 2.5(ii) + Cor 3.7 | VERIFIED | Cor. 3.7 (A1⊆A2, λ>1): endpoints lie in A1∪S1. Thm 2.5(ii) / Rem. 2.6 give the O(√t) rate with a constant that depends on the initialization. The change of variables to the paper's ε was not re-derived. |
| 2296 | liu2026geometric Prop 3.1 + Rem 3.2 | VERIFIED | Perturbation r∈L²(0,∞) in logarithmic time gives localization; for empirical data, convergence. |
| 373, 444, 2247, 2342 | jiang2026guidance Thm 4.2, Eq. (16) (v2) | VERIFIED | Deterministic CFG density at cutoff t0: p^ω q^{1−ω} times an exponential path integral of the squared score difference, Eq. (16). |
| 2286, 2342 | jiang2026guidance Thm 4.3 | VERIFIED | Time-dependent ω∈W^{1,1}, Eq. (20). |
| 374, 442–443, 2309–2311, 2348 | azangulov2026adaptive Thm 3 | **PARTIAL** | Thm 3 (v2 = AISTATS) assumes compact support and bounded guidance w<C_max (Sec. 3.2 states 0<w≤C_max, possibly non-constant, and p(c)>0), and concludes Y_T^w∈supp p(·|c) a.s. The extension to "uniformly above −1/2" is **Remark 4**, not Thm 3. Suggest citing "Theorem 3 and Remark 4". The Girsanov/KL proof description is correct. |
| 375, 2316–2319 | cao2026robustness Thm 3.1 (v2) | VERIFIED | Guided ODE with γ≥1 (that is, w=γ−1≥0); every start converges to K_{η0}. Assumption 3.1 requires disjoint convex compact supports with interior points and a target density bounded below. |
| 406, 2330 | baptista2025memorization Def 6.2, Thm 6.4 (v2) | VERIFIED | Def 6.2: empirical conditional law on the indices I_j sharing a label. Thm 6.4: optimal score is the 1/|I_j|-weighted Gaussian combination; undefined off the label set. |
| 500, 532, 537 | baptista2025memorization (cf.) / Thm 6.4 | VERIFIED | Thm 6.4 states the minimiser is undefined at unobserved labels. |
| 807 | baptista2025memorization Example 4.4 | VERIFIED | VE process, N=2, d=2, symmetric points; the vertical axis is invariant. |
| 408 | physicscfm2026 Sec. 3.3 (v3) | VERIFIED | Sec. 3.3 "Case 2": non-overlapping piecewise-constant label basis φ_k; the velocity in each cell is a positive partition-of-unity average over that cell's samples. |
| 414 | pfrommer2025conditional Thms 2–3 | VERIFIED | Thm 2: weights are piecewise-cubic spline functions of z (not necessarily positive). Thm 3: Fourier-smoothed interpolant. |
| 425, 2336 | liu2025pde Thm 3.7 (v3) | VERIFIED | (i) a.e. x_T converges to a point of S; (iii) for finite S, rate O(√t). |
| 427, 580, 703, 2333 | wan2025elucidating Thm 5.3 | VERIFIED | Under Assumption 5.2 (positive reach, local mass bound; discrete laws included with k=0): Ψ1 exists a.e. and (Ψ1)#p_prior = p. |
| 1278, 1285 | benton2024error Thm 1 | VERIFIED | W2(π̂1, π1) ≤ ε·exp(∫L_t), under Assumptions 1–3 (Assumption 3: L_t-Lipschitz). |
| 4767 | benton2024error Sec. 3, discussion of Assumption 3 | VERIFIED | The text after Assumptions 1–3 explains that without smoothness, small L² error does not control the flow. |
| 2486 | sontag Def 2.6.1 | VERIFIED | rhs f(t,x,u) = f̃(π(t),x,u), with f̃ and f̃_x continuous and π measurable and locally essentially bounded. |
| 2488 | sontag Thm 54 | VERIFIED | Existence/uniqueness theorem in App. C (p. 476). |
| 2490 | sontag Prop C.3.6 | VERIFIED | A solution that stays in a compact set is defined for all t. |
| 2492 | sontag Thm 1 + Rem 2.8.1 | VERIFIED | Differentiability via the variational equation (2.35); Rem 2.8.1 extends it to time-varying systems. |
| 2494 | sontag Lemma/Exercise C.4.1(f) | VERIFIED | det Φ(τ,σ) = exp ∫ trace A. The label in the source is "Lemma/Exercise", as cited. |
| 1894 | hartman2002ode Ch. II | VERIFIED (contents only) | Ch. II "Existence", §1 Picard–Lindelöf (UPenn and MAA catalogue contents). The chapter text was not opened. |
| 1933 | ambrosio2008gradient Ch. 8 | VERIFIED (contents only) | Ch. 8 "A.C. curves in P_p(X) and the continuity equation", §8.1 the continuity equation in R^d. |
| 3932 | guillemin1974differential Ch. 2 §3 | VERIFIED (contents only) | Ch. 2 §3 "Transversality", p. 67 (1974 contents). |

Rows group repeated citations of the same item. Line 500 is a plain `cf.` citation and is covered by the Thm 6.4 row.

## Orphans

- In-text keys missing from refs.bib: **none** (67 distinct keys cited, including `\citealp` and keys inside optional-argument forms).
- Bib entries never cited (14): beltran2026reward, briq2026tracing, dodson2026calm, gradvar2025, gyorfi2002distribution, hale1980ode, jacot2018neural, jaziri2026spectral, karras2022elucidating, lopezamado2026modes, rahaman2019spectral, tong2024improving, tsybakov2009nonparametric, verma2026early. main.tex has no `\nocite`, and the built PDF's reference list does not contain them, so they are harmless.
- I found no `??` marks in A_tmlr.pdf.

## Notes

- **Self-citation ratio:** not computed. The submission is anonymised and `companionA` does not occur, so self-citations cannot be identified from the files.
- **Source currency:** of the 67 cited entries, 58 (87%) are from 2022 or later and 30 (45%) from 2025–2026. Pre-2016 sources: Nadaraya 1964, Watson 1964, Guillemin–Pollack 1974, Sontag 1998, Graf–Luschgy 2000, Hartman 2002, Ambrosio et al. 2008, Dwork–Roth 2014. All are cited for standard theorems or definitions, which is appropriate.
- **Retractions:** none of the entries is flagged in the records consulted. The Retraction Watch database itself was not queried.
- No files other than this report were modified.
