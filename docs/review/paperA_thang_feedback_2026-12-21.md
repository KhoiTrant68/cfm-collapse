# Paper A (A_icml_conf): lộ trình sửa theo góp ý của reviewer Thang Nguyen (2026-12-21)

**Nguồn góp ý:** bản tóm tắt tiếng Việt do người dùng dán vào, tổng hợp từ 2 ảnh chụp tin nhắn của
reviewer. Em không xem được ảnh gốc, nên các mục dưới đây dựa trên bản tóm tắt đó.

**Bản được đối chiếu:** nhánh ICML của `paper_theory/main_conf.tex` tại `18524d2`, bản build
`submit/pdf/A_icml_conf.pdf`. Thân bài dài 8 trang và kết thúc ở y≈683 trên trang 8, nên **chỉ còn
khoảng 3 dòng trống**. Vì vậy, mọi phần thêm vào thân bài đều phải đi kèm phần cắt tương ứng.

**Trạng thái:** đây mới là lộ trình. Em chưa sửa bản thảo. Mỗi mục cần tác giả chọn một trong ba
hướng: `làm`, `làm một phần` hoặc `không làm (kèm lý do)`.

**Bối cảnh cần giữ:**
- A là **bài lý thuyết**. A không đề xuất phương pháp hay mô hình. Kết quả của A là các định lý về
  field chính xác (exact field), cộng với phần số liệu dùng để kiểm chứng định lý.
- Khung "Method → Experiments → Ablation → Visualization" mà reviewer đề xuất là khung của bài
  phương pháp (CVPR-style). Vì vậy em giữ ý của từng góp ý, nhưng điều chỉnh cách làm cho hợp với
  một bài lý thuyết ở ICML.
- Các quyết định trước vẫn giữ nguyên:
  - danh sách 3 đóng góp và câu nêu giới hạn trong intro (panel fix R1/R4);
  - mục Limitations riêng. Checklist ICML có yêu cầu nêu limitations trong thân bài, và reviewer
    ICML được dặn là đánh giá cao sự trung thực về giới hạn.
  - AI-use statement không đổi.

## 0. Nhận xét tổng thể: "đọc như technical report"

Em thấy nhận xét này **đúng một phần**. Có ba dấu hiệu cụ thể trong bản hiện tại:

1. **Tên mục không theo quy ước.**
   - Hiện có các tên "Setup and notation", "The exact reference", "Interventions on exact fields",
     "What a learned field needs to reach a blend" và "Numerical evidence".
   - Bài ICML thường dùng các tên quen thuộc: Preliminaries, Main Results, Experiments.
2. **Tên đoạn dạng câu hoặc câu hỏi.**
   - Ví dụ: "What the answer changes.", "What this means in practice.", "Which combinations blend
     two examples."
   - Đây cũng là thói quen #19 trong danh sách của humanize-ml-paper.
3. **Mục 7 là một chuỗi số liệu viết liền.**
   - Mục này không có phần setup, không có tiểu mục, và không có câu kết luận cho từng thí nghiệm.
   - Đoạn "The label-noise reference in trained networks" dài khoảng 40 dòng và nằm ở bản mở rộng.

Các mục 1–7 dưới đây giải quyết những dấu hiệu trên. Phần văn phong ở cấp câu (các danh sách của
Best-Paper-Writing-Skill và humanize-ml-paper) đã được xử lý một phần ở lượt sửa `18524d2`.

## 1. Title

**Hiện tại:** "Which Interventions Keep the Exact Conditional Flow on Its Training Set?"

**Đánh giá:**
- Title dạng câu hỏi vẫn gặp ở ICML, nên title này không sai quy ước.
- Tuy nhiên, chữ "Its" nhân cách hoá flow, và title không có từ khoá mà người đọc sẽ tìm, như
  guidance, composition hay memorization.
- Đổi title là quyết định của tác giả. Lưu ý thêm: OpenReview yêu cầu title đầy đủ từ hạn nộp abstract.

**Một số phương án để tác giả cân nhắc.** Các phương án đều không thêm khẳng định mới so với nội dung
của bài:
- (a) "Guidance, Composition and Memorization in Exact Conditional Flow Matching"
- (b) "When Do Guidance and Composition Leave the Training Set? An Exact Analysis of Conditional
  Flow Matching"
- (c) "On the Endpoints of Guided and Composed Exact Conditional Flows"
- (d) Giữ title hiện tại, chỉ bỏ "Its": "Which Interventions Keep Exact Conditional Flows on the
  Training Set?"

**Chi phí:**
- Phải sửa `\title`, `\icmltitle` và `\icmltitlerunning` trong cả `main_conf.tex` và `main.tex`.
- Title (b) dài hơn nên có thể chiếm thêm một dòng ở khối title.

## 2. Abstract

**Hiện tại:** bản ICML dài 194 từ, 6 câu, một đoạn.
- Câu mở đầu là câu hỏi nghiên cứu. Câu tiếp theo khoanh phạm vi ("We answer this for the exact
  field…, not for trained networks").
- Hai câu tiếp theo nêu kết quả.
- Abstract **thiếu câu bối cảnh**: vì sao câu hỏi này quan trọng. Ví dụ: minimiser thực nghiệm chỉ
  ghi nhớ dữ liệu huấn luyện, trong khi guidance và composition lại được dùng như cách tạo mẫu mới.
- Abstract chưa nói rõ đóng góp có dạng định lý ("we prove").

**Đề xuất:** viết lại theo trình tự bối cảnh → vấn đề → cách tiếp cận → kết quả → hệ quả.
- Giữ nguyên các con số và điều kiện của định lý: $w_c=1/\sinh^2B$, prior dương, ≥3 field và có
  field bị trừ, cùng điều kiện về log-odds.
- Giữ giới hạn rằng kết quả là về field chính xác, không về mạng đã huấn luyện (panel fix R1).
- Mục tiêu độ dài: ≤200 từ, 5–6 câu.

**Chi phí:**
- Abstract nằm trên trang 1, nên nếu dài thêm một dòng, cả thân bài sẽ bị đẩy xuống một dòng.
- Abstract trên OpenReview phải khớp với abstract trong PDF.
- Em sẽ viết bản nháp để tác giả duyệt trước khi thay.

## 3. Related Work: "chỉ liệt kê"

**Hiện tại:** bản ICML có 3 đoạn: "Memorisation and other routes off the training set",
"Convergence of the flow" và "Guidance and composition".
- **Đoạn 1 đúng là danh sách trích dẫn.** Ví dụ: "The empirical minimiser memorises [3], and trained
  denoisers generalise through inductive biases [2]…". Đoạn này không nói các công trình đó làm gì và
  khác A ở đâu.
- **Đoạn 2 và 3 đã có so sánh cụ thể.** Ví dụ, đoạn 2 viết rằng Liu et al. Thm 2.5 chứng minh hội tụ
  nhưng để ngỏ câu hỏi giới hạn nào đạt được, và đoạn 3 so sánh A với AND operator của Skreta et al.
  Tuy vậy, các so sánh này viết rất nén.
- Bản mở rộng (`main.tex`, moveblock `relatedfull`) có phần Related Work đầy đủ hơn, với 6 đoạn.

**Đề xuất (làm một phần):**
- Viết lại đoạn 1: với mỗi nhóm công trình, nêu một câu về cách làm và một câu về điểm khác với A.
  Ví dụ:
  - score smoothing thay đổi chính field;
  - locality/equivariance là thiên kiến kiến trúc;
  - còn A giữ nguyên field chính xác và chỉ thay đổi cách can thiệp lúc lấy mẫu.
- Ở đoạn 2 và 3, mỗi đoạn thêm một câu kết, nêu điều A trả lời mà công trình trước để ngỏ.

**Chi phí:**
- Khoảng 6–10 dòng cột, nên phải cắt bù ở chỗ khác (xem mục 8).

## 4. Gộp các mục 3–6 thành một mục

**Hiện tại:**
- §3 Setup and notation
- §4 The exact reference
- §5 Interventions on exact fields, gồm 6 tiểu mục
- §6 What a learned field needs to reach a blend

**Đánh giá:**
- **Gộp là hợp lý**, vì 4 mục này cùng là phần lý thuyết.
- **Tên "Method" thì không đúng với A**, vì A không đề xuất phương pháp nào. Đặt tên "Method" sẽ làm
  reviewer ICML hiểu sai đóng góp.
- Các bài lý thuyết ở ICML thường tách thành "Preliminaries" và "Main Results" (hoặc "Theoretical
  Results").

**Đề xuất cấu trúc** (giữ ý của reviewer, đổi tên cho đúng loại bài):

```
1. Introduction
2. Related Work
3. Preliminaries                      (= §3 cũ)
4. Main Results                       (= §4–§6 cũ)
   4.1 The Exact Reference            (§4 cũ)
   4.2 Positive Field Mixtures Keep the Atoms
   4.3 Guidance and Any Two Fields Keep the Atoms
   4.4 Composing Two Interventions Can Leave the Atoms
   4.5 A Spectral Criterion in Any Dimension
   4.6 Composing Conditions
   4.7 What a Learned Field Needs to Reach a Blend   (§6 cũ)
5. Experiments                        (§7 cũ, xem mục 5–7)
6. Limitations
7. Conclusion
```

**Phương án khác:** gộp cả §3 vào thành "3 Theoretical Framework" với các tiểu mục 3.1 Setup, 3.2–3.8.
Phương án này sát với đề xuất của reviewer hơn, nhưng khác cách trình bày quen thuộc của bài lý thuyết.

**Chi phí:**
- Các nhãn `sec:theory`, `sec:intervention-atomicity`, `sec:regular-learned`… giữ nguyên.
- Số mục trong tiêu đề phụ lục ("Proofs for Section X") sẽ tự cập nhật.
- Phải sửa đồng bộ `main.tex` (bản mở rộng), sinh lại concordance (`make_concordance_A.py`), và cập
  nhật các câu trong intro nhắc đến số mục (đoạn "Organisation").
- Về trang: bỏ 2 tiêu đề mục và thêm 2 tiêu đề tiểu mục, nên gần như không đổi.
- Tiêu đề viết theo Title Case, đúng checklist ICML. Hiện các tiêu đề đang viết theo sentence case,
  ví dụ "Related work". Có đổi hay không là quyết định riêng, và nếu đổi thì đổi đồng loạt.

## 5. Đổi tên §7 "Numerical evidence" thành "Experiments"

**Đánh giá:** đồng ý. Thân bài đã có nhãn `sec:experiments`, nên chỉ cần đổi tiêu đề. Chi phí bằng 0.

**Đề xuất:** chia các đoạn hiện có thành tiểu mục, không thêm số liệu mới:
- **5.1 Setup:**
  - field chính xác giải bằng Radau/bisection, với các quy tắc dừng lấy từ chứng minh;
  - velocity MLP với d≤2;
  - CIFAR-10 với U-Net 35,75M tham số;
  - đường dẫn tới phụ lục chứa giao thức.
- **5.2 Exact Fields Match the Theorems:** gồm đoạn "Exact fields" hiện có (luật gần ngưỡng $w_c$, các
  hàng sink được chứng nhận bằng interval arithmetic, 143/3841 tổ hợp có dấu, CIFAR tại $2w_c$).
- **5.3 Learned Fields:** gồm đoạn "Learned fields" hiện có (MLP trượt blend; input oracle asinh; label
  noise ở d=2 so với CIFAR-10).
- Mỗi tiểu mục mở đầu bằng câu hỏi mà nó trả lời và kết thúc bằng một câu kết luận.

**Chi phí:** ba tiêu đề tiểu mục, khoảng 3–4 dòng.

## 6. Ablation studies

**Đánh giá:** trong bài phương pháp, ablation là bỏ dần từng thành phần của mô hình. A không có mô hình
để bỏ thành phần. Tuy vậy, **A đã có các phép so sánh mang tính ablation**, chỉ là chưa được trình bày
dưới tên đó:

| "Thành phần" thay đổi | Đã có trong bài | Ở đâu |
|---|---|---|
| Feature đầu vào của mạng: MLP chuẩn so với input oracle $\operatorname{asinh}(tx/\eps^2)$ | có | §7 "Learned fields", Table learned-perseed |
| Độ tách của điều kiện $B$ ($B\le2$ so với $B=3$) | có | cùng chỗ |
| Trọng số guidance $w$ quanh $w_c$ (từ $0$ đến $5w_c$) | có | Figure composition, Table learned-composition |
| Bandwidth label noise $h$ | có | label-noise reference ($h\ge0.05$, $h=0.01$; CIFAR $h=4,6$) |
| Bước tích phân, nhân đôi bước | có | appendix kernel-protocol (thay đổi ≤0,008) |
| Seed và lần rút tập huấn luyện | có | 5 seed ở d=2, 3 lần rút ở CIFAR |

**Đề xuất (làm một phần):** thêm tiểu mục **5.4 Ablations** cùng một bảng nhỏ trong cột, tập hợp các
dòng trên từ số liệu đã có trong `results/` và đã được `verify_paper_numbers.py` kiểm. Không cần chạy
thêm thí nghiệm.

**Tuỳ chọn có tốn GPU:** ablation theo kích thước mạng (width/depth) và số bước huấn luyện cho MLP ở
d≤2. Việc này cần chạy mới, được phép dùng GPU 0 cho lượt sửa A/B, và cần tác giả duyệt trước. Em
không đề xuất làm trước hạn nộp nếu không có lý do mạnh.

**Chi phí:** bảng cùng 2–3 câu, khoảng 0,2 cột.

## 7. Visualization và so sánh trực quan

**Hiện tại, thân bài bản ICML có:**
- Figure 1 (`fig:unrolled`): quỹ đạo của field chính xác trên 3 atom;
- Figure 2 (`fig:composition`): xác suất về midpoint theo $w$;
- Table 1, Table 2.

**Bản mở rộng có thêm** `fig_cifar_composition.pdf`. Hình này là một ví dụ CIFAR-10: hai ảnh huấn
luyện, và blend tại midpoint mà field chính xác sinh ra khi $w=2w_c$. Đây là kết quả trực quan mà
reviewer đang muốn thấy.

**Đề xuất:**
- (a) Đưa một bản thu gọn của hình CIFAR composition vào §5.2, cỡ một cột, 1–2 cặp ảnh. Hình gồm ảnh
  A, ảnh B, mẫu từ field chính xác dưới composition, và mẫu của mạng đã huấn luyện từ cùng điểm xuất
  phát nếu dữ liệu đã có sẵn.
- (b) Phương án nhẹ hơn: thêm một panel vào Figure 2 thay vì tạo hình mới.
- Caption phải ghi rõ đây là minh hoạ chưa được chứng nhận ("uncertified illustration"), giống như
  câu đang có trong §7.

**Chi phí:**
- Khoảng 0,25–0,3 cột, nên phải cắt bù.
- Phải kiểm lại vị trí của float trên trang 7–8.

## 8. Nguồn cắt bù để giữ thân bài ≤8 trang

Ước lượng tổng phần thêm từ các mục 3, 5, 6 và 7(a) là khoảng 0,6–0,8 cột. Các chỗ có thể cắt:
- Phần lặp lại trong "What the answer changes" và "What this means in practice" (mục 4 của báo cáo
  Best-Paper-Writing-Skill): quy tắc dấu được nêu 5 lần, "only reweight" được nêu 4 lần. Ước tính
  cắt được 3–4 dòng.
- Đoạn "Organisation" ở cuối intro. Khi đã có cấu trúc chuẩn thì có thể bỏ đoạn này, khoảng 3–4 dòng.
- Thu gọn đoạn "Which combinations blend two examples" và "Negative prompts" trong §5.6, hoặc đưa
  bảng sign-rule sang phụ lục.
- Rút ngắn chú thích (caption) của Table 1 và Table 2.

## 9. Đối chiếu với 2–3 bài ICML cùng hướng

Reviewer đề xuất đối chiếu với các bài CVPR/ICML. Với A, các bài nên đối chiếu là bài lý thuyết về
diffusion/flow ở ICML/NeurIPS đã được trích trong A, ví dụ:
- `liu2026geometric`
- `jiang2026guidance`
- `chidambaram2024guidance`
- `bradley2024cfg`

CVPR ít phù hợp, vì CVPR là hội nghị thị giác và chủ yếu đăng bài phương pháp.

Nếu tác giả đồng ý, em sẽ lấy bản arXiv công khai theo mã ID, so sánh cấu trúc mục, cách đặt tên tiêu
đề và tỉ lệ thân bài/phụ lục, rồi ghi kết quả vào báo cáo này. Không có thông tin nào của dự án được
gửi đi.

## 10. Thứ tự đề xuất

1. Mục 5 (đổi tên §7 và chia tiểu mục) và mục 4 (gộp §4–§6 thành Main Results). Hai mục này không tốn
   trang và giải quyết phần lớn nhận xét "technical report".
2. Mục 2 (abstract) và mục 1 (title). Em viết nháp, tác giả duyệt.
3. Mục 3 (Related Work), mục 6 (bảng ablation) và mục 7 (hình CIFAR), kèm cắt bù theo mục 8.
4. Mục 9 (đối chiếu) nếu tác giả muốn có căn cứ cho cách đặt tên.

**Sau mỗi đợt sửa, em chạy lại các bước kiểm:**
- build `A_icml_conf` và `A_icml`;
- kiểm thân bài kết thúc ở trang 8, cột phải đến y≤717;
- 0 `??`;
- concordance cập nhật;
- `verify_paper_numbers` cho cả hai bản;
- build lại `supp_A`;
- xuất patch vào `revision_wip/`.

## 11. Đã làm: đợt 1 (2026-12-21)

Phần này áp dụng mục 4 và mục 5 vào cả `main_conf.tex` và `main.tex`. Không có câu chữ nào của nội
dung bị đổi.

**Cấu trúc mới.** Khác với đề xuất ở mục 4, các tiểu mục cũ 5.1–5.5 thành 4.2.1–4.2.5, không phải
4.3–4.7.

| Trước | Sau |
|---|---|
| §4 The exact reference | §4 Main results → 4.1 The exact reference |
| §5 Interventions on exact fields | 4.2 Interventions on exact fields |
| §5.1–§5.5 | 4.2.1–4.2.5 (`\subsubsection`; ICML in chữ hoa nhỏ) |
| §6 What a learned field needs to reach a blend | 4.3 |
| §7 Numerical evidence | §5 Experiments |
| §8, §9 | §6 Limitations, §7 Conclusion |

**Lý do giữ 4.2 làm tiểu mục cha:**
- Nhãn `sec:intervention-atomicity` được dùng khoảng 15 lần với nghĩa "toàn bộ kết quả về can thiệp".
  Các chỗ dùng gồm intro, template (S2), §4.3, phụ lục, và tiêu đề "Proofs for Section …".
- Nếu tách phẳng thành 4.3–4.7, các tham chiếu này sẽ chỉ trỏ vào phần mở đầu ngắn của 4.2.
- Cấu trúc 3 cấp vẫn nằm trong giới hạn của checklist ICML.

**Các sửa kèm theo:**
- "This section" → "This subsection" ở 3 chỗ (2 chỗ chỉ có trong nhánh TMLR).
- "All results of this section" → "of this subsection" (cả hai nhánh).
- Bản mở rộng: đổi tiêu đề phụ lục "Numerical evidence" thành "Experiments" (`app:moved-experiments`).
- Bản conference: phần giới thiệu phụ lục đổi "the full numerical evidence" → "the full experiments".
- Cập nhật các comment ghi số mục.
- Tiêu đề phụ lục giờ in là "Proofs for Section 4.1 / 4.2" và "Proof for Section 4.3".

**Chưa làm: chia §5 Experiments thành tiểu mục 5.1 Exact fields và 5.2 Learned fields.**
- Hai tiêu đề tiểu mục tốn khoảng 3 dòng và đẩy dòng cuối của Conclusion sang trang 9.
- Hiện §5 vẫn dùng hai tiêu đề đoạn in đậm "Exact fields." và "Learned fields." như trước.
- Muốn có tiểu mục thì phải cắt bù khoảng 3 dòng (xem mục 8). Việc này cần tác giả quyết.

**Kiểm tra:**
- `A_icml_conf`: 67 trang, thân bài kết thúc ở trang 8, cột phải tại y≈683 ("open."), không đổi so
  với trước. Như vậy việc gộp mục không tốn dòng nào.
- `A_icml`: 97 trang.
- Cả hai bản: 0 `??`, 0 cảnh báo undefined hoặc multiply defined.
- Concordance cập nhật; pre-check của `supp_A` đạt.
- `verify_paper_numbers`: 1729/1729 (conference) và 1732/1732 (mở rộng).
- Đã build lại `supp_A`: `extended_version.pdf` trong zip trùng byte với `submit/pdf/A_icml.pdf`.

## 12. Đối chiếu với 6 bài đã đăng (mục 9; làm ngày 2026-12-21)

**Cách làm:**
- Em tải bản arXiv công khai (PDF và HTML) theo mã ID của 6 bài, đều là bài A đã trích trong `refs.bib`.
  Em đọc tên mục, abstract, Related Work, phần thí nghiệm và đếm số hình trong thân bài.
- Đây là bản arXiv, nên có thể khác đôi chút so với bản camera-ready.
- Số hình đếm từ HTML có tính cả hình con, nên chỉ là số gần đúng.

| Bài | Venue | Loại |
|---|---|---|
| Kamb & Ganguli, *An analytic theory of creativity in convolutional diffusion models* (2412.20292) | ICML 2025 | lý thuyết + kiểm chứng |
| Du et al., *Reduce, Reuse, Recycle* (2302.11552) | ICML 2023 | phương pháp (composition) |
| Chidambaram et al., *What does guidance do?* (2409.13074) | NeurIPS 2024 | lý thuyết |
| Bertrand et al., *On the Closed-Form of Flow Matching* (2506.03719) | NeurIPS 2025 | lý thuyết + thực nghiệm |
| Kadkhodaie et al., *Generalization in Diffusion Models Arises from…* (2310.02557) | ICLR 2024 | thực nghiệm + phân tích |
| Somepalli et al., *Diffusion Art or Digital Forgery?* (2212.03860) | CVPR 2023 | thực nghiệm |

### 12.1 Cấu trúc mục

**Kamb (ICML 2025), bài gần A nhất về loại bài:**
- 1 Introduction and related work
- 2 The ideal score machine only memorizes
- 3 Equivariant and local score machines (3.1–3.4)
- 4 A theory of creativity after convergence
- 5 Tests of the theory on trained models (5.1–5.4)
- 6 The relation between theory and attention
- 7 Discussion

**Chidambaram (NeurIPS 2024):**
- 1 Introduction (1.1 Related work)
- 2 Preliminaries and proof overview
- 3 Mixtures of compactly supported distributions
- 4 Mixtures of Gaussians
- 5 Impact of score estimation error
- 6 Experiments (6.1 Synthetic, 6.2 Approximately separable image data, 6.3 ImageNet)
- 7 Conclusion

**Bertrand (NeurIPS 2025):**
- 1 Introduction
- 2 Recalls on conditional flow matching
- 3 Investigating the key sources of generalization (3.1 *Target stochasticity is not what you need*, …)
- 4 Learning with the closed-form formula (4.2 Experiments)
- 5 Related work
- 6 Conclusion, limitations and broader impact

**Kadkhodaie (ICLR 2024):**
- 1 Introduction
- 2 Diffusion model variance and denoising generalization
- 3 Inductive biases
- 4 Discussion

**Du (ICML 2023):**
- 1 Introduction, 2 Background, 3–4 phương pháp
- 5 Experiments (5.1–5.5, mỗi tiểu mục một bài toán)
- 6 Discussion

**Somepalli (CVPR 2023):**
- 1 Introduction, 2 Background
- 3–8 là các câu hỏi và case study
- 9 Limitations & Conclusion

**Nhận xét:**
- **Không bài nào có mục "Method"**, kể cả bài phương pháp của Du (các mục phương pháp được đặt tên theo nội
  dung). Vì vậy, khung "3 Method" mà reviewer gợi ý không phải thông lệ, và việc không dùng tên đó ở đợt 1
  là có cơ sở.
- **Không bài nào dùng đúng tên "Main results".** Các bài lý thuyết đặt tên mục theo nội dung, hoặc bằng
  một câu khẳng định ("The ideal score machine only memorizes"). Cách đặt "4 Main results" ở đợt 1 vẫn
  chấp nhận được, nhưng chung chung hơn các bài mẫu. Phương án sát thông lệ hơn là đặt tên theo nội dung,
  ví dụ "4 The exact field under sampling interventions". Việc này để tác giả quyết.
- **Tiêu đề dạng câu khẳng định là thông lệ.** Các tiểu mục như "Positive field mixtures keep the atoms"
  của A giống cách đặt tên của Kamb và Bertrand. Như vậy, đó không phải dấu hiệu "do AI đặt".
- **Tên "Experiments" là phổ biến.** Có 3 trên 6 bài dùng tên này; Kamb dùng "Tests of the theory on
  trained models". Các bài lý thuyết chia phần thí nghiệm thành tiểu mục theo bối cảnh, ví dụ synthetic →
  image data → ImageNet (Chidambaram), hoặc theo từng khẳng định được kiểm (Kamb). Điều này ủng hộ việc
  chia §5 của A thành 5.1/5.2 nếu tìm được 3 dòng để cắt bù.
- **Vị trí của Related Work không cố định.** Bài có thể gộp nó vào intro (Kamb), đặt thành 1.1
  (Chidambaram), đặt ở §5 gần cuối (Bertrand), hoặc dùng mục "Background" (Du, Somepalli). Vị trí §2 của A
  vẫn hợp lệ.
- **Không bài nào có mục Limitations đứng riêng.** Hai bài gộp nó với Conclusion ("Conclusion, limitations
  and broader impact" và "Limitations & Conclusion"); bốn bài còn lại không có tiêu đề nào nói đến
  limitations. A giữ mục riêng vì có panel fix và vì reviewer ICML được dặn đánh giá cao sự trung thực về
  giới hạn. Nếu cần lấy thêm dòng, có thể gộp mục này với Conclusion theo đúng thông lệ trên. Tác giả
  quyết.

### 12.2 Abstract

**Số liệu:**
- Abstract dài 116–245 từ (A: 194).
- Cả 6 bài đều có **câu bối cảnh** ở đầu hoặc câu thứ hai. Ví dụ:
  - "Since their introduction, diffusion models have quickly become the prevailing approach…" (Du);
  - "The use of guidance … was originally motivated by the premise that…" (Chidambaram);
  - "Modern deep generative models can now produce…" (Bertrand).
- Bài lý thuyết nêu đóng góp bằng động từ rõ: "we prove" (Chidambaram, 2 lần), "we rule out" (Bertrand),
  "We obtain an analytic … theory" (Kamb).

**Áp vào A:**
- Abstract ICML của A mở đầu bằng câu hỏi, không có câu bối cảnh, và không có động từ "prove".
- Vậy **góp ý về abstract là đúng**. Bản nháp ở đợt 2 nên theo trình tự: bối cảnh (ghi nhớ của minimiser
  thực nghiệm, và việc guidance/composition được dùng để tạo mẫu mới) → câu hỏi → "we prove" + kết quả →
  kiểm chứng → hệ quả.

### 12.3 Title

**Mẫu quan sát được:**
- Hai bài dùng **câu hỏi kèm phụ đề mô tả**:
  - "What does guidance do? A fine-grained analysis in a simple setting";
  - "Diffusion Art or Digital Forgery? Investigating Data Replication in Diffusion Models".
- Hai bài dùng **câu khẳng định**:
  - "Generalization in Diffusion Models Arises from …";
  - "On the Closed-Form of Flow Matching: Generalization Does Not Arise from …".
- Một bài dùng **mô tả**: "An analytic theory of creativity in convolutional diffusion models".

**Áp vào A:** title dạng câu hỏi là thông lệ, nhưng các bài mẫu đều thêm phụ đề nêu bối cảnh và loại
phân tích. Phương án sát mẫu nhất: "Which Interventions Leave the Training Set? An Exact Analysis of
Guidance and Composition in Conditional Flow Matching". Tác giả quyết.

### 12.4 Related Work

**Cả hai bài lý thuyết có phần Related Work rõ ràng đều phân tích, không liệt kê:**
- **Bertrand:** câu mở đầu chia tài liệu thành 3 hướng, mỗi hướng là một đoạn có tiêu đề in đậm. Mỗi đoạn
  nêu công trình gần nhất làm gì, rồi nói điểm khác ("The closest existing work is by Ryzhakov et al., who
  propose …. Nevertheless, their motivation is … we argue this claim rests on …").
- **Chidambaram:** dùng các tiêu đề đoạn "Comparison to Wu et al." và "Comparison to Bradley and
  Nakkiran". Mỗi đoạn tóm tắt kết quả của công trình đó, rồi nói phần A bổ sung.

**Áp vào A:** **góp ý về Related Work là đúng**, nhất là với đoạn 1 của A. Mẫu nên theo: câu chia nhóm →
với mỗi nhóm, công trình gần nhất làm gì → "In contrast, we …".

### 12.5 Ablation

Từ "ablation" xuất hiện **0 lần** trong thân bài của cả 6 bài, kể cả bài phương pháp của Du (ICML) và bài
CVPR. Các bài lý thuyết kiểm chứng bằng cách thay đổi bối cảnh (synthetic → ảnh thật) và tham số (thang
guidance, kích thước tập huấn luyện), và không gọi việc đó là ablation.

**Áp vào A:** đây là căn cứ để **không thêm mục "Ablation studies"** riêng. Thay vào đó, A có thể trình
bày các biến thể đã có (input oracle, $B$, $w$, $h$, bước tích phân, seed) như một bảng hoặc đoạn
"sensitivity" trong §5, đúng như phương án "làm một phần" ở mục 6. Nếu cần, có thể giải thích điều này
với reviewer bằng chính các bài mẫu trên.

### 12.6 Hình trực quan

**Số liệu:**
- Cả 6 bài đều có nhiều hình trong thân bài, khoảng 7–19 nếu tính cả hình con.
- 5 trên 6 bài có **hình ảnh mẫu** đặt cạnh nhau. Ví dụ:
  - Kamb: ảnh do lý thuyết dự đoán cạnh ảnh của mạng đã huấn luyện;
  - Kadkhodaie: ảnh sinh từ hai tập con rời nhau;
  - Somepalli: ảnh sinh cạnh ảnh huấn luyện bị sao chép;
  - Du: ảnh composition;
  - Chidambaram: mẫu ImageNet theo thang guidance.
- Thân bài của A chỉ có 2 hình (đều là đồ thị/quỹ đạo) và 2 bảng.

**Áp vào A:** **góp ý về visualization là đúng và quan trọng nhất về mặt thông lệ.** Ứng viên tự nhiên là
bản thu gọn của `fig_cifar_composition.pdf` (mục 7a): hai ảnh huấn luyện cạnh blend tại midpoint. Chi phí
khoảng 0,25–0,3 cột, nên cần cắt bù.

### 12.7 Điều chỉnh lộ trình theo kết quả đối chiếu

| Mục | Trước đối chiếu | Sau đối chiếu |
|---|---|---|
| 1 Title | 4 phương án | ưu tiên câu hỏi + phụ đề (12.3) |
| 2 Abstract | viết lại | giữ, có thêm mẫu cụ thể (12.2) |
| 3 Related Work | làm một phần | nâng lên: viết lại cả 3 đoạn theo mẫu "nhóm → công trình gần nhất → điểm khác" (12.4) |
| 4 Gộp mục | đã làm ("Main results") | cân nhắc đổi sang tên theo nội dung (12.1) |
| 5 Experiments | đã đổi tên; chưa chia tiểu mục | có căn cứ để chia 5.1/5.2, cần 3 dòng |
| 6 Ablation | bảng tổng hợp | không thêm mục "Ablation"; có thể có đoạn hoặc bảng sensitivity (12.5) |
| 7 Visualization | làm | ưu tiên cao: đưa hình CIFAR vào thân bài (12.6) |

## 13. Đợt 2: bản nháp title và abstract (chờ tác giả duyệt, chưa đưa vào bản thảo)

Bản nháp theo mẫu ở mục 12.2 và 12.3. **Mọi khẳng định và điều kiện của định lý giữ nguyên câu chữ của
abstract hiện tại.** Bản nháp chỉ thay đổi ba chỗ:
- thêm câu bối cảnh;
- gộp câu hỏi với động từ "prove";
- bỏ hai cụm giải thích để giữ độ dài.

### 13.1 Title

**Đề xuất:**
- `\icmltitle`: "Which Interventions Leave the Training Set? Guidance and Composition in Exact Conditional Flow
  Matching". Xuống dòng sau "Guidance and"; vẫn chiếm 2 dòng như title hiện tại.
- `\icmltitlerunning`: "Which Interventions Leave the Training Set?"
- Đây là mẫu câu hỏi kèm phụ đề, giống Chidambaram và Somepalli. Phần câu hỏi giữ nội dung của title cũ
  nhưng đảo chiều từ "keep … on" sang "leave"; phụ đề nêu hai can thiệp chính và đối tượng là field chính xác.

**Phương án khác:**
- "Which Interventions Leave the Training Set? An Analysis of Exact Conditional Flow Matching"
- "Guidance, Composition and Memorization in Exact Conditional Flow Matching" (mô tả, giống Kamb)
- Giữ title cũ, chỉ bỏ "Its": "Which Interventions Keep Exact Conditional Flows on the Training Set?"

### 13.2 Abstract (199 từ, 6 câu; bản hiện tại 194 từ, 6 câu)

```latex
For a finite training set, the deterministic flow of the exact conditional flow-matching field, a
network's regression target, returns training examples almost surely; label noise, classifier-free
guidance and compositional generation modify this field. We ask which of them move the endpoints
off the training set and prove that, with priors strictly positive on a common finite support, as
under Gaussian label noise on identifying labels, positive mixtures of fields, bounded nonnegative
guidance schedules of bounded variation and fixed affine combinations of two fields only reweight
the training examples. Among combinations with constant coefficients, leaving the training set
needs three or more fields, some subtracted, and at a point whose two nearest examples are tied, a
subtracted field whose prior log-odds between them lie strictly inside the range of the others.
The conjunction of compositional generation meets this condition: when its two conditions have
log-odds $\pm2B$, it sends positive probability to the midpoint of the two examples, a blend,
exactly when the guidance weight exceeds $w_c=1/\sinh^2B$. Under hard conditioning, a fixed
average of two fields already blends. These blends are properties of the regression target: our
velocity networks ($d\le2$) miss them, and whether trained compositional samplers reach them is
open.
```

**So với bản hiện tại:**

| Chỗ | Hiện tại | Bản nháp |
|---|---|---|
| Câu 1 | Câu hỏi: "We ask which sampling interventions move the endpoints … off a finite training set." | **Câu bối cảnh mới.** Field chính xác của tập hữu hạn có flow trả về mẫu huấn luyện hầu chắc chắn; label noise, CFG và composition thay đổi field đó. Lấy từ đoạn 1 của Introduction (Gao & Li; Gu et al.; Bertrand et al.), không thêm khẳng định mới. |
| Câu 2 | "When the priors are strictly positive … only reweight the training examples." | "We ask which of them move the endpoints off the training set **and prove that**, with priors …". Phần kết quả giữ nguyên câu chữ. |
| Câu 3–4 | sign rule; conjunction và $w_c$ | giữ nguyên |
| Câu 5 | "Under hard conditioning, the training regime of classifier-free guidance, a fixed average of two fields already blends." | bỏ cụm "the training regime of classifier-free guidance" (Table 1 và Introduction vẫn nói điều này) |
| Câu 6 | phạm vi: mạng $d\le2$ trượt blend; mạng đã huấn luyện là câu hỏi mở | giữ nguyên (panel fix R1) |

**Kiểm tra trang.** Em thay tạm bản nháp vào `main_conf.tex`, build, đo, rồi khôi phục file gốc.
- Title vẫn chiếm 2 dòng. Abstract dài thêm 1 dòng.
- Thân bài vẫn kết thúc ở trang 8 tại y≈683, bằng hiện tại, vì khoảng trống quanh các float hấp thụ dòng
  thêm.
- Bản nháp đầu tiên (208 từ, có cả cụm "the training regime of classifier-free guidance") làm thân bài tràn
  sang trang 9 khoảng 2 dòng, nên em đã bỏ.

**Lưu ý:**
- Hai bản conference và mở rộng dùng cùng một abstract, nên khi duyệt sẽ phải thay ở cả hai file.
- Abstract trên OpenReview phải khớp với abstract trong PDF.
- Bản nháp không nhắc tới negative prompt và tiêu chí phổ trong không gian nhiều chiều; abstract hiện tại
  cũng không nhắc. Nếu tác giả muốn thêm thì phải bỏ một ý khác, vì không còn chỗ.

## 14. Đã làm: ba điều chỉnh sau đối chiếu (2026-12-21)

Sửa theo ba điểm của mục 12.1, áp vào cả `main_conf.tex` và `main.tex`. Không đổi câu chữ của nội dung.

| Trước | Sau | Căn cứ |
|---|---|---|
| §4 Main results | §4 **Exact fields under interventions** (nhãn `sec:main-results` giữ nguyên) | các bài lý thuyết đặt tên mục theo nội dung |
| §5 Experiments, hai tiêu đề đoạn in đậm | 5.1 **Exact fields** (`sec:exp-exact`), 5.2 **Learned fields** (`sec:exp-learned`) | Chidambaram 6.1–6.3, Kamb 5.1–5.4 |
| §6 Limitations, §7 Conclusion | §6 **Limitations and conclusion**, gồm hai đoạn in đậm "Limitations." và "Conclusion." (giữ cả nhãn `sec:limitations` và `sec:conclusion`) | Bertrand ("Conclusion, limitations and broader impact"), Somepalli ("Limitations & Conclusion") |

**Ghi chú:**
- Nội dung phần Limitations giữ nguyên, nên panel fix R1/R4 không bị ảnh hưởng. Bốn chỗ tham chiếu
  "Section~\ref{sec:limitations}" giờ trỏ về §6.
- Có thể đổi tên §4 sang phương án khác: "Interventions on the exact field" (nhưng trùng ý với 4.2) hoặc
  "Theory". Tác giả quyết.

**Kiểm tra:**
- `A_icml_conf`: 67 trang. Thân bài kết thúc ở trang 8, cột phải tại y≈714, sát giới hạn khoảng 717.
  Gộp Limitations với Conclusion lấy lại vừa đủ chỗ cho hai tiêu đề tiểu mục.
- Đã thử ghép thêm bản nháp title và abstract ở mục 13 (sửa tạm rồi khôi phục): thân bài vẫn kết thúc
  ở y≈714.
- **Trang 8 gần như không còn chỗ trống.** Mọi phần thêm sau này (Related Work, hình CIFAR, bảng
  sensitivity) đều phải cắt bù theo mục 8.
- `A_icml`: 97 trang.
- Cả hai bản: 0 `??`, 0 cảnh báo undefined hoặc multiply defined.
- Concordance cập nhật; pre-check của `supp_A` đạt.
- `verify_paper_numbers`: 1729/1729 (conference) và 1732/1732 (mở rộng).
- Đã build lại `supp_A`.

## 15. Đã làm: đưa title và abstract của mục 13 vào bản thảo (2026-12-21, tác giả duyệt)

**Phạm vi thay đổi** (cả `main_conf.tex` và `main.tex`):
- `\title`, `\icmltitle`, `\icmltitlerunning`: thay bằng title đề xuất ở mục 13.1.
- Abstract nhánh ICLR/ICML: thay bằng bản 199 từ ở mục 13.2.
- Abstract nhánh TMLR (`\else`) giữ nguyên. Nhánh này không có trong các bản build `A_icml_conf`, `A_icml`
  và `supp_A`.

**Không đổi:**
- `notes_student/` vẫn ghi title cũ. Đây là ghi chú cho sinh viên, không phải bài nộp.
- Các báo cáo review cũ trong `docs/review/` giữ title cũ như bản ghi lịch sử.

**Kiểm tra:**
- Trang 1 của cả hai PDF in title và abstract mới. Metadata `Title` của PDF cũng đã cập nhật.
- `A_icml_conf`: 67 trang, thân bài kết thúc ở trang 8 tại y≈714.
- `A_icml`: 97 trang.
- Cả hai bản: 0 `??`, 0 cảnh báo undefined hoặc multiply defined.
- Concordance cập nhật; pre-check của `supp_A` đạt.
- `verify_paper_numbers`: 1729/1729 (conference) và 1732/1732 (mở rộng).
- Đã build lại `supp_A`.

**Việc của tác giả khi nộp:** title và abstract trên OpenReview phải khớp với PDF.

## 16. Đợt 3: bản nháp Related Work (chờ tác giả duyệt, chưa đưa vào bản thảo)

Viết theo mẫu phân tích ở mục 12.4: mỗi đoạn nêu nhóm công trình làm gì, rồi kết bằng một câu nói A khác ở đâu.
- Giữ nguyên 3 tiêu đề đoạn và toàn bộ trích dẫn.
- Không thêm công trình mới và không thêm khẳng định toán học mới.
- Chỉ sửa nhánh `\ificlr` (bản ICML). Phần Related Work đầy đủ ở Appendix A.2 giữ nguyên.

### 16.1 Bản nháp (210 từ; bản hiện tại 211 từ)

```latex
\paragraph{Memorisation and other routes off the training set.} The empirical minimiser memorises
\citep{biroli2024dynamical,gu2023memorization,bertrand2025closed}; generalisation departs from it
through inductive biases
\citep{kadkhodaie2024generalization,bonnaire2025why}, a smoothed score
\citep{scarvelis2025closedform,chen2026scoresmoothing}, locality with equivariance
\citep{kamb2024creativity,niedoba2024mechanistic}, or smooth learned scores that interpolate
between modes \citep{aithal2024hallucinations}. Each replaces the exact field; we keep it and
change only how fields are combined.

\paragraph{Convergence of the flow.} \citet[Theorem~2.5, version~2]{liu2026geometric} show that
every trajectory of a fixed combination of two finite atomic laws converges and leave open which
limits are reached (their Section~7); with the cutoff density of
\citet[Theorem~4.2]{jiang2026guidance} this gives atomic endpoints at fixed $w\ge0$
(Appendix~\ref{apx:comparison}). \citet[Theorem~3]{azangulov2026adaptive} treat the stochastic
sampler, and \citet[Theorem~3.1]{cao2026robustness} disjoint convex supports, which excludes finite
data. Under positive priors we identify the limits for probability mixtures and bounded
nonnegative schedules of bounded variation.

\paragraph{Guidance and composition.} Guidance does not sample the guided target
law~\citep{chidambaram2024guidance,bradley2024cfg}; \citet{pavasovic2025cfg} analyse it in a
high-dimensional limit. Composition adds guidance terms
\citep{liu2022composable,garipov2023sculpting}, which do not sample the product of
experts~\citep{du2023reduce}; the AND operator of \citet{skreta2025superposition} steers with
state-dependent weights towards points of equal density. We ask where the exact flow ends,
for finite data and constant weights: our blends come from the score-sum conjunction, not its
product, whose exact field ends on an atom, at the ties the AND operator seeks
(Appendix~\extref{app:moved-related}).
```

**Chú thích Table 1 phải sửa kèm để giữ trang** (chỉ nhánh `\ificlr`):

| Hiện tại | Bản nháp |
|---|---|
| "Also not covered: condition annealing (Sadat), state-dependent weights (Skreta), score smoothing and locality (Section 2), and autoguidance as practised (Karras)." | "Also not covered: condition annealing (Sadat), autoguidance as practised (Karras) and the other methods of Section 2." |

Lý do: Related Work mới đã nêu rõ smoothing, locality và trọng số phụ thuộc trạng thái của Skreta, nên chú thích
chỉ cần trỏ về Section 2.

### 16.2 Thay đổi theo từng đoạn

| Đoạn | Hiện tại | Bản nháp |
|---|---|---|
| Memorisation… | Liệt kê: minimiser ghi nhớ; denoiser khái quát nhờ inductive bias; "hai route closed-form… đều nằm ngoài phạm vi", cùng nội suy giữa các mode | Một chuỗi lập luận: minimiser ghi nhớ, nên mô hình khái quát phải rời nó theo một trong bốn cách (inductive bias, score làm trơn, locality với equivariance, score học được trơn). **"Each replaces the exact field; we keep it and change only how fields are combined."** |
| Convergence of the flow | Liu & Zuazua, Jiang & Ma, Azangulov, Cao; không có câu kết | Giữ các kết quả đã trích. Bỏ chi tiết "for guidance between nested supports to an atom or a tie of atoms" (vẫn có ở Appendix A.2 và Table 1). **Thêm câu kết:** "Under positive priors we identify the limits for probability mixtures and bounded nonnegative schedules of bounded variation." |
| Guidance and composition | So sánh xen kẽ từng công trình | Hai câu tóm tắt các công trình (guidance không lấy mẫu đúng luật đích; composition không lấy mẫu product of experts; AND operator đi về các điểm cùng mật độ), rồi **câu đối chiếu:** "We ask where the exact flow ends, for finite data and constant weights", sau đó là vị trí của blend so với product và AND operator. |

### 16.3 Kiểm tra khẳng định

| Câu | Căn cứ trong bài |
|---|---|
| Mỗi cách trong đoạn 1 thay field chính xác | Appendix A.2: denoiser đã huấn luyện rời minimiser; Scarvelis làm trơn score closed-form; Kamb/Niedoba là field closed-form khác; Aithal quy cho độ trơn của score học được, "rather than to the exact field" |
| "Under positive priors we identify the limits for probability mixtures and bounded nonnegative schedules of bounded variation" | Theorem 4.1 (posmix) và Theorem 4.2(c) (twofields); Appendix A.2: "Our direct trajectory argument treats arbitrary probability mixtures of positive-prior fields and bounded nonnegative guidance schedules of bounded variation near the endpoint" |
| Summed scores không lấy mẫu product of experts | Du et al. (Appendix A.2) |
| Blend thuộc conjunction dạng tổng score, không thuộc product; field chính xác của product kết thúc ở atom | Câu cũ giữ nguyên ý; Appendix A.2 với Theorem 4.1 |
| Blend hình thành tại các tie mà AND operator hướng tới | Câu cũ: "towards points of equal density, the ties at which our blends form" |

### 16.4 Kiểm tra trang (sửa tạm rồi khôi phục)

| Thử | Kết quả |
|---|---|
| Bản nháp đầu, 272 từ | Table 2 bị đẩy từ trang 7 sang trang 8; Conclusion tràn sang trang 9 |
| Rút còn 206–216 từ, chưa sửa chú thích | Vẫn dài hơn khoảng 3 dòng, vẫn tràn |
| **Bản nháp 210 từ + chú thích Table 1 rút gọn** | **Thân bài kết thúc ở trang 8 tại y≈714, Table 2 vẫn ở trang 7, đúng như hiện tại;** 0 `??`, 0 undefined |

**Khi duyệt:**
- `main.tex` có thêm nhánh `\ificml`/`\else` trong hai đoạn sau. Em sẽ thay phần `\ificml` bằng bản nháp,
  giữ phần `\else` (ICLR), rồi build `A_icml` và chạy đủ các bước kiểm tra.
- Trang 8 vẫn không còn dòng trống.

## 17. Đã làm: đưa Related Work của mục 16 vào bản thảo (2026-12-21, tác giả duyệt)

**Thay đổi:**
- `main_conf.tex`: thay Related Work nhánh `\ificlr` bằng bản nháp ở mục 16.1, và thay câu "Also not covered" trong
  chú thích Table 1.
- `main.tex`:
  - Related Work giờ tách thành `\ificml` (bản nháp, dùng `\ref` thay `\extref`) và `\else` (giữ nguyên
    văn bản ICLR cũ).
  - Chú thích Table 1 sửa giống bản conference.
- Không đổi: Related Work đầy đủ ở Appendix A.2 (moveblock `relatedfull`).

**Kiểm tra:**
- `A_icml_conf`: 67 trang. Thân bài kết thúc ở trang 8 tại y≈714; Table 2 vẫn ở trang 7.
- `A_icml`: 97 trang.
- Cả hai bản:
  - 0 `??`, 0 cảnh báo undefined hoặc multiply defined;
  - PDF in đúng Related Work mới và chú thích mới.
- Concordance cập nhật; pre-check của `supp_A` đạt.
- `verify_paper_numbers`: 1729/1729 (conference) và 1732/1732 (mở rộng).
- Đã build lại `supp_A`.

**Còn lại theo lộ trình:**
- hình CIFAR so sánh trực quan;
- đoạn hoặc bảng sensitivity thay cho Ablation.

Cả hai việc đều cần cắt bù trang theo mục 8.

## 18. Đợt 4: bản nháp hình CIFAR-10 (chờ tác giả duyệt, chưa đưa vào bản thảo)

### 18.1 Sửa lại một nhận định ở mục 7 và 12.6

Thân bài **đã có** một hình CIFAR-10. Figure 1(d) cho thấy một cặp ảnh và midpoint của chúng; mục 7 và 12.6
đã bỏ sót panel này. Dù vậy, góp ý của reviewer vẫn đúng: một cặp, in ở kích thước nhỏ, chưa phải là phép so
sánh trực quan theo dải tham số, như cách các bài mẫu đặt ảnh cạnh nhau.

### 18.2 Phương án chọn: thêm panel (c) vào Figure 2, không tạo hình mới

- Figure 2 đang chỉ chiếm 0,86 chiều rộng trang. Bản nháp vẽ lại hình để chiếm đủ chiều rộng trang:
  - panel (a) và (b) nhỏ đi khoảng 6–8%;
  - panel (c) dùng phần chiều rộng còn lại;
  - **chiều cao hình gần như giữ nguyên**, nên không phải cắt chữ ở chỗ khác.
- Panel (c) cùng thông điệp với Figure 2: midpoint chỉ nhận xác suất dương khi vượt $w_c$. Panel này đưa
  thông điệp đó lên dữ liệu thật, với $d=3072$.
- **Nội dung panel (c):** 4 trong 8 cặp CIFAR-10 của Appendix SF.2.
  - Mỗi hàng gồm ảnh $a_i$, midpoint $z$ (có khung) và ảnh $a_j$.
  - Bên phải mỗi hàng là tỷ lệ trong 512 điểm xuất phát dùng chung mà flow chính xác đưa về $z$, ở $2w_c$ và
    $10w_c$. Các con số lấy từ `results/cifar_composition_replay/summary.json`, cùng nguồn với Figure SF.2:

  | Cặp | Tỷ lệ ở $2w_c$ | Tỷ lệ ở $10w_c$ |
  |---|---|---|
  | 1104/1984 | 8% | 18% |
  | 1578/1677 | 24% | 54% |
  | 81/819 | 27% | 85% |
  | 1491/1514 | 35% | 97% |

- **Quy tắc chọn cặp (ghi trong caption):** cặp có tỷ lệ ở $10w_c$ thấp nhất, hai cặp ở giữa (hạng 4 và 5) và
  cặp cao nhất. Không chọn theo hình thức ảnh.
- Hình CIFAR đầy đủ (8 cặp và đường cong theo $w$) vẫn ở Appendix SF.2 của bản mở rộng.

Bản nháp của hình: `docs/review/paperA_thang_fig2_cifar_draft.pdf` (xem nhanh: `.png` cùng tên).

### 18.3 Câu thêm vào caption (chỉ nhánh `\ificlr`, nối sau câu về panel (b))

```latex
(c) Four of the eight CIFAR-10 pairs of
Appendix~\extref{app:cifar-composition} ($d=3072$, $B=1$; lowest, middle two and highest fraction at
$10w_c$): images $a_i,a_j$ and their pixelwise midpoint $z$ (framed), with the fraction of $512$
shared sources whose exact flow ends at $z$ at $2w_c$ and $10w_c$; none below $w_c$.
```

**Lưu ý:**
- "none below $w_c$": tại các mức $w/w_c\in\{0, 0.5, 0.9\}$ đã đo, tỷ lệ của cả 8 cặp đều bằng 0.
- Các tỷ lệ này dựa trên phép rút gọn về hai atom ở cuối quỹ đạo, có cận a posteriori tính bằng số thực dấu
  phẩy động. §5.1 đã nói điều này. Nếu tác giả muốn, có thể thêm chữ "computed" trước "exact flow" trong
  caption; dòng cuối của caption vẫn còn chỗ.

### 18.4 Kiểm tra trang (sửa tạm rồi khôi phục)

- `A_icml_conf`: 67 trang.
- Figure 2 vẫn ở trang 6, Table 2 vẫn ở trang 7.
- Thân bài kết thúc ở trang 8 tại y≈714, như hiện tại.

### 18.5 Khi duyệt, em sẽ làm

1. Sửa trực tiếp `scripts/figures/make_composition_figure.py`:
   - thêm panel (c);
   - xuất thêm `paper_theory/figures/fig_composition_cifar.pdf` (bản ICML, rộng 6,75 in);
   - giữ nguyên `fig_composition.pdf` cho nhánh ICLR.
2. Trong `main_conf.tex` và nhánh ICML của `main.tex`, dùng hình mới ở `\textwidth` và thêm câu (c) vào
   caption.
3. Thêm script và dữ liệu vào danh sách mã nguồn của Figure 2 (`\texttt{...}` ở Appendix Code) nếu cần.
   Kiểm tra `submit/build.py` có đưa hình mới vào `supp_A` không.
4. Build cả hai bản, chạy đủ các bước kiểm tra, rồi build lại `supp_A`.

## 19. Đã làm: đưa panel CIFAR-10 của mục 18 vào Figure 2 (2026-12-21, tác giả duyệt)

**Thay đổi:**
- `scripts/figures/make_composition_figure.py` (sửa trực tiếp):
  - `main()` gọi `draw()` hai lần;
  - lần thứ hai xuất thêm `paper_theory/figures/fig_composition_cifar.pdf`, rộng 6,75 in, gồm (a), (b) thu hẹp
    và panel (c) do `cifar_panel()` vẽ. Panel (c) đọc `results/cifar_composition_replay/summary.json` và
    `selected_images.npz`, rồi chọn cặp theo quy tắc ở mục 18.2;
  - docstring ghi thêm panel (c).
- `fig_composition.pdf`: vẽ lại cho ra hình giống hệt từng pixel ở 200 dpi, nên giữ nguyên file cũ trong
  repo.
- `main_conf.tex` và `main.tex`:
  - nhánh ICML dùng `fig_composition_cifar.pdf` ở `\textwidth`; nhánh ICLR vẫn dùng `fig_composition.pdf`
    ở 0,98;
  - caption ICML thêm câu (c) của mục 18.3. Trong `main.tex` dùng `\ref` thay `\extref`.
- `scripts/README.md`: thêm một dòng cho hình mới.
- `supp_A`: zip không chứa các hình của bài, trừ hình CIFAR ở phụ lục, nên không phải thêm hình mới vào
  zip. Script `make_composition_figure.py`, `figstyle_paperA.py` và dữ liệu `results/cifar_composition_replay/`
  (`summary.json`, `selected_images.npz`) đã có trong zip, đủ để vẽ lại panel (c).

**Kiểm tra:**
- `A_icml_conf`: 67 trang. Figure 2 ở trang 6, Table 2 ở trang 7, thân bài kết thúc ở trang 8 tại y≈714.
- `A_icml`: 97 trang.
- Cả hai bản:
  - 0 `??`, 0 cảnh báo undefined hoặc multiply defined;
  - caption (c) in ra đúng.
- Concordance cập nhật; pre-check của `supp_A` đạt.
- `verify_paper_numbers`: 1729/1729 (conference) và 1732/1732 (mở rộng).
- Đã build lại `supp_A`.

**Còn lại theo lộ trình:** đoạn hoặc bảng sensitivity thay cho Ablation (mục 6 và 12.5). Trang 8 vẫn không
còn dòng trống.

## 20. Đợt 5: bản nháp sensitivity thay cho Ablation (chờ tác giả duyệt, chưa đưa vào bản thảo)

### 20.1 Phương án

- **Không thêm mục "Ablation studies".** Theo mục 12.5, không bài nào trong 6 bài mẫu dùng từ này; với A
  cũng không có mô hình nào để bỏ dần thành phần.
- **Bảng "Sensitivity" đặt ở phụ lục của bản mở rộng.** Bảng nằm cuối Appendix A.4 (bản đầy đủ của
  Experiments), sau Figure S8, và in thành Table S8.
  - Có 12 hàng, chia ba nhóm: field chính xác, field học được, tham chiếu label-noise.
  - Mỗi hàng ghi yếu tố thay đổi (các yếu tố khác giữ nguyên), các giá trị đã thử, tác động, và nguồn.
  - **Mọi con số đều đã có trong bài ở mục được trích**, không có số mới và không chạy thí nghiệm mới.
- **Thân bài chỉ thêm một câu** ở đầu §5 (cả `main_conf.tex` và nhánh ICML của `main.tex`):
  "Table~S8 lists the factors we varied and their effect."
- Không đặt bảng vào thân bài, vì trang 8 không còn dòng trống. Một bảng ở thân bài sẽ tốn khoảng 0,4 cột,
  phải cắt chữ tương ứng.

### 20.2 Bản nháp (chèn vào `main.tex` sau `\placeblock{numB}`, trước `\FloatBarrier`)

```latex

\paragraph{Sensitivity.} Table~\ref{tab:sensitivity} collects the factors varied in the experiments
above and in Appendix~\ref{app:expdetails}, the values tried and their effect; every number is one
reported in the cited item.

\begin{widetable}[t]
\caption{Sensitivity of the experimental conclusions. Each row varies one factor with the others
fixed; the numbers are those of the cited items, collected here.}
\label{tab:sensitivity}
\centering\small
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{0.19\textwidth}>{\raggedright\arraybackslash}p{0.25\textwidth}>{\raggedright\arraybackslash}p{0.36\textwidth}>{\raggedright\arraybackslash}p{0.14\textwidth}@{}}
\toprule
factor varied & values tried & effect & source\\
\midrule
\multicolumn{4}{@{}l}{\emph{Exact field: guided label average of Theorem~\ref{thm:composition}}}\\
separation $B$ & $1,2,3$; $w/w_c$ from $0.5$ to $10$ & midpoint probability $0$ for $w\le0.9\,w_c$ and positive above $w_c$; near $w_c$ every $B$ follows $\sqrt{2/\pi}\,(w/w_c-1)/\cosh B$ & Fig.~\ref{fig:composition}(b), Tables~\ref{tab:composition}, \ref{tab:threshold-scaling}\\
priors, weights, unconditional log-odds ($B=2$, $w=1$) & $\lambda=(0.6,0.4)$; $(B_1,B_2)=(2,-1.5)$; $B_u=0.3$; all three perturbed & the basin stays open: $0.742$, $0.781$, $0.863$, $0.711$ (symmetric: $0.891$) & App.~\ref{app:intervention-protocol}\\
CIFAR-10 pair choice ($B=1$) & eight largest-margin pairs; twelve random mutual-nearest-neighbour pairs & positive at $2w_c$ for every pair; $0.224$ and $0.050$ of the pair--source combinations & App.~\ref{app:cifar-composition}\\
CIFAR-10 tolerances & handoff $10^{-12}\to10^{-9}$; relative integration $10^{-6}\to10^{-8}$ & same class for every source of the eight pairs at $w/w_c\in\{0.9,1.1,2,5,10\}$ & App.~\ref{app:cifar-composition}\\
fixed-step check & log-time RK4 resolution doubled & every atom assignment unchanged & Table~\ref{tab:stress}\\
\midrule
\multicolumn{4}{@{}l}{\emph{Learned fields ($d\le2$, five seeds)}}\\
network input & standard; $\operatorname{asinh}(tx/\eps^2)$ centred at the tie; centred elsewhere & a blend is reproduced only with the input centred at the tie & Table~\ref{tab:learned-main}, App.~\ref{apx:bottleneck-runs}\\
parametrisation, with that input & velocity; data predictor & data predictor within $0.029$ of the exact fraction in every seed at $B\le2$; velocity only in some seeds and at some strengths & Table~\ref{tab:learned-perseed}\\
separation $B$, with that input & $1,2$; $3$ & within $0.036$ in four of five seeds at $B=3$ & Table~\ref{tab:learned-perseed}\\
training at $B=1$, standard input & log-uniform $1-t$; separate unconditional network & the midpoint is still missed & Table~\ref{tab:learned-composition}\\
\midrule
\multicolumn{4}{@{}l}{\emph{Label-noise reference}}\\
bandwidth $h$ ($d=2$) & $0.01$, $0.05$, $0.1$, $0.5$ & generated over reference variance $0.994$ to $1.011$ for $h\ge0.05$; at $h=0.01$ per-seed $0.92$ to $1.96$, undecided & Table~\ref{tab:p7kernel}\\
CIFAR-10 training draw ($h=4$) & three draws & log--log slope $0.32$ to $0.43$ (exact field: $1$) & Table~\ref{tab:cifar-kernel}\\
CIFAR-10 network step & doubled & ratio-test failure fractions move by at most $0.008$ & App.~\ref{app:kernel-protocol}\\
\bottomrule
\end{tabular}
\end{widetable}
```

**Câu thêm vào đầu §5:**

```latex
Exact-field computations are finite-time evaluations, not proofs; where they can fail they agree
with the theorems (Appendices~\extref{app:moved-experiments} and~\extref{app:expdetails}).
Table~\extref{tab:sensitivity} lists the factors we varied and their effect.
```

### 20.3 Nguồn của từng hàng

| Hàng | Nguồn trong bản mở rộng |
|---|---|
| separation $B$ (exact) | Table S19 (`tab:composition`): $0$ ở $w/w_c\le0{,}9$; dương ở $1{,}1$, $2$, $10$. Table S20 (`tab:threshold-scaling`) và Figure 2(b) |
| priors/weights/log-odds | App. F.2 (`app:intervention-protocol`): $0{,}742$; $0{,}781$; $0{,}863$; $0{,}711$; đối xứng $0{,}891$ |
| CIFAR-10 pair choice | App. F.2: 917/4096 = $0{,}224$ (8 cặp chọn), 309/6144 = $0{,}050$ (12 cặp ngẫu nhiên); mọi cặp dương ở $2w_c$ |
| CIFAR-10 tolerances | App. SF.2: "same-source classes also agree across all eight pairs when the full-field handoff tolerance is changed to $10^{-9}$ or its relative integration tolerance to $10^{-8}$" |
| fixed-step check | Table S15 (`tab:stress`): "Doubling the log-time RK4 resolution leaves every atom assignment unchanged" |
| network input | Table 2, App. F.2 (`apx:bottleneck-runs`): đặt tâm ở chỗ khác thì midpoint trống |
| parametrisation | Table S22 (`tab:learned-perseed`) và §5: data predictor trong $0{,}029$ ở mọi seed khi $B\le2$; velocity chỉ ở một số seed và một số mức guidance |
| separation $B$ (learned) | §5: trong $0{,}036$ ở 4/5 seed khi $B=3$ |
| training at $B=1$ | §5: "at $B=1$, neither log-uniform sampling of $1-t$ nor a separate unconditional network changes this"; Table S21 |
| bandwidth $h$ | Table S12 (`tab:p7kernel`): tỷ số $1{,}002$ / $0{,}994$ / $1{,}011$ ở $h=0{,}05$ / $0{,}1$ / $0{,}5$; caption: theo từng seed $0{,}92$–$1{,}96$ ở $h=0{,}01$ |
| CIFAR-10 training draw | §5 bản đầy đủ: slope $0{,}32$–$0{,}43$ ở $h=4$; field chính xác cho slope $1$ |
| CIFAR-10 network step | §5 bản đầy đủ: "doubling the networks' step moves these fractions by at most $0{,}008$" |

Các số hiệu S ở bảng trên là số hiệu **sau khi** chèn bảng. Bảng mới đẩy các bảng phía sau lên 1 số; script
concordance sẽ tự cập nhật các `\snumdef`.

### 20.4 Kiểm tra (sửa tạm rồi khôi phục)

- `A_icml_conf`: 67 trang. Thân bài kết thúc ở trang 8 tại y≈714; Figure 2 ở trang 6, Table 2 ở trang 7.
- `A_icml`: 98 trang (thêm 1 trang). Bảng in thành Table S8 ở trang 30; 0 tham chiếu undefined.
- Bản nháp đã đổi các cột sang `\raggedright` (`array` đã được nạp), để tránh khoảng trắng giãn do căn đều hai
  bên mà bản build thử cho thấy.

### 20.5 Khi duyệt, em sẽ làm

1. Chèn bảng vào `main.tex` và thêm câu ở đầu §5 vào cả hai file.
2. Build cả bốn target `A_icml_conf`, `A_iclr_conf`, `A_icml`, `A_iclr`, rồi chạy `make_concordance_A.py`
   để cập nhật `\snumdef` và bảng concordance.
3. Build lại, chạy đủ các bước kiểm tra, rồi build lại `supp_A`.

## 21. Đợt 5 đã đưa vào cả hai bản (bảng sensitivity)

Tác giả duyệt mục 20 ("Đưa vào cả hai").

### 21.1 Đổi vị trí so với bản nháp

- **Bản nháp:** bảng đặt cuối Appendix A.4 và in thành Table S8.
- **Vấn đề:** bảng ở đó làm số của mọi bảng S phía sau tăng 1 (S9→S10, …, S21→S22). Thân bài của bản
  conference có nhiều chỗ "Table S…", nên chữ dài thêm một chút. Table 2 bị đẩy sang trang 8 và phần
  Conclusion tràn sang trang 9 khoảng 10 dòng. Bản build thử ở mục 20.4 không thấy lỗi này vì nó không
  cập nhật các `\snumdef`.
- **Cách sửa:** đặt bảng ở cuối Appendix F, ngay trước đoạn "Artifacts", để nó là bảng cuối cùng (Table 23,
  in là Table S23 trong bản conference). Không bảng nào khác đổi số; bảng concordance và các
  `\snumdef` khác giữ nguyên, chỉ thêm `\snumdef{tab:sensitivity}{23}`.
- Câu dẫn của đoạn `\paragraph{Sensitivity.}` đổi "in the experiments above and in Appendix~F" thành
  "in the experiments of Section~\ref{sec:intervention-tests} and this appendix". Nội dung bảng giữ đúng
  bản nháp.

### 21.2 Kết quả

- `A_icml_conf`: 67 trang. Thân bài kết thúc ở trang 8, y≈714 ("open."); Figure 2 ở trang 6, Table 2 ở
  trang 7. Câu ở §5 in thành "Table S23 lists the factors we varied and their effect."
- `A_icml`: 97 trang. Bảng in thành Table 23 ở trang 97.
- Kiểm tra: 0 `??`; 0 undefined hoặc multiply defined; concordance up to date; `verify_paper_numbers`
  1729/1729 (conf) và 1732/1732 (main); supp pre-checks ok; `supp_A` build lại, `extended_version.pdf`
  khớp byte với `submit/pdf/A_icml.pdf`.
