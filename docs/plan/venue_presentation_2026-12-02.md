# Quy ước trình bày ở ICLR, ICML, NeurIPS và TMLR, đối chiếu với Paper A và Paper B

Bản 2026-12-02, branch `presentation-venue`. File này gom (1) quy ước của các venue, lấy từ trang chính thức
và template LaTeX của họ, (2) kết quả kiểm tra hai paper theo các quy ước đó, (3) những gì đã sửa, và (4) những
đề xuất còn chờ tác giả quyết. Bộ rule chung vẫn là [paper_revision_rules.md](paper_revision_rules.md). Phần R9
mới trong file đó tóm tắt các quy ước dưới đây.

## 1. Quy ước của venue

Nguồn đã đọc trực tiếp ngày 2026-12-01:
[ICLR 2027 Author Guidelines](https://iclr.cc/Conferences/2027/AuthorGuidelines),
[ICLR 2027 AI Policy for Authors](https://iclr.cc/Conferences/2027/AIPolicyForAuthors),
template `iclr2027_conference.tex` (GitHub `ICLR/Master-Template`),
[ICML 2027 Use of Generative AI by Authors](https://icml.cc/Conferences/2027/UseOfGenerativeAIByAuthors),
[ICML 2026 Author Instructions](https://icml.cc/Conferences/2026/AuthorInstructions) và
[Call for Papers](https://icml.cc/Conferences/2026/CallForPapers),
[NeurIPS 2026 Main Track Handbook](https://nips.cc/Conferences/2026/MainTrackHandbook).
Template của ICML và NeurIPS năm nay chưa đọc được trực tiếp. Quy ước caption của hai template này giống ICLR
trong các năm trước, nhưng chưa kiểm lại cho năm nay.

### 1.1 Độ dài và các mục bắt buộc

| | ICLR 2027 | ICML 2026 | NeurIPS 2026 | TMLR |
|---|---|---|---|---|
| Main text khi nộp | 9 trang; vượt là desk reject | 8 trang | 9 trang | không giới hạn |
| Camera-ready | 10 trang | 9 trang | 10 trang | |
| Không tính trang | references, appendix, AI use statement, ethics, reproducibility | references, appendix, impact statement | references, appendix, checklist | |
| Mục bắt buộc | **AI use statement** | **Impact statement** (cuối paper, trước references) | **Paper checklist** | |
| Mục khuyến khích | ethics statement, reproducibility statement (tối đa 1 trang mỗi mục) | | | |
| Bố cục | 1 cột, text block 5.5 in × 9 in, Times 10 pt | 2 cột | 1 cột, 5.5 in | 1 cột, 6.5 in |

Hạn nộp: ICLR 2027 đã đóng (2026-09-25). ICML 2026 đã qua. ICML 2027 chưa có ngày trên các trang đã đọc.

### 1.2 Khai báo dùng AI

| | Phải khai | Không cần khai | Hình thức |
|---|---|---|---|
| ICLR 2027 | tạo dữ liệu, xây mô hình lý thuyết, **phát biểu claim toán, cung cấp ý chính cho chứng minh, viết chứng minh**, đề xuất giả thuyết, **thiết kế hoặc góp ý về phương pháp và thí nghiệm**, **implement phương pháp**, diễn giải kết quả | (chỉ "khuyến khích" khai) sửa code, vẽ figure, viết nháp, sửa câu chữ, tìm tài liệu | mục "AI use statement" bắt buộc, không tính trang. Template mẫu: "In this work, we used generative AI tools for …" + "We take responsibility for the final content". Form nộp bài hỏi thêm |
| ICML 2027 | viết nháp phần lớn bản thảo, implement phương pháp hoặc phần lớn code thí nghiệm, **phát biểu claim toán, suy ra kết quả, hỗ trợ chứng minh** | sửa chính tả, ngữ pháp, câu chữ, định dạng, autocomplete | "AI Disclosure Statement" cuối paper, không tính trang; nêu cách kiểm output. "Err on the side of disclosure" |
| NeurIPS 2026 | chỉ khi LLM là thành phần quan trọng, mới hoặc không chuẩn của phương pháp | spell check, sửa câu chữ, hỗ trợ code cơ bản | trong phần thí nghiệm; checklist có mục riêng |

Cả ba venue: tác giả chịu trách nhiệm toàn bộ nội dung, AI không được đứng tên tác giả, và khai sai hoặc giấu
có thể dẫn tới desk reject. Không trang nào yêu cầu ghi tên tool trong paper. ICLR nói form nộp bài sẽ hỏi
thêm thông tin.

### 1.3 LaTeX, figure, bảng

- **Bảng:** tiêu đề bảng đặt **trên** bảng; caption figure đặt **dưới** figure. Caption viết thường, trừ chữ đầu
  và tên riêng (template ICLR 2026 và 2027).
- **Figure:** "neat, clean, and legible", nét đủ đậm để in, đọc được khi in đen trắng (ICLR). ICML 2026 yêu cầu
  đồ thị dạng **vector** (pdf/eps). Bitmap chỉ dùng cho ảnh không vector hoá được.
- **Trích dẫn:** natbib, dùng `\citet` khi tên tác giả là một phần của câu, `\citep` trong các trường hợp còn lại.
- **Ẩn danh:** tự trích dẫn ở ngôi thứ ba, không có acknowledgements, link code phải ẩn danh.
- **Thực hành chung của paper ở venue top**, không phải luật: câu đầu caption nêu kết luận; chữ trong figure khi
  in không nhỏ hơn khoảng 7 pt và không lớn hơn chữ thân bài; một màu giữ một nghĩa trong cả paper; không đặt
  title bên trong file hình; chứng minh đầy đủ ở appendix, main text giữ phát biểu và proof sketch ngắn; không
  overclaim (Lipton & Steinhardt, *Troubling Trends in Machine Learning Scholarship*, arXiv:1807.03341); figure
  theo Rougier, Droettboom & Bourne, *Ten Simple Rules for Better Figures*, PLOS Comput. Biol. 10(9), e1003833
  (2014).

## 2. Kết quả kiểm tra hai paper

| Hạng mục | Trước (main, 4adbcc2) | Sau (branch này) |
|---|---|---|
| Chữ trong figure matplotlib khi in, bản ICLR/NeurIPS | trung vị 5.9 pt (A_iclr), 6.1 pt (B_iclr, B_neurips); sàn 7 pt thành 5.9 pt | trung vị 7.1–7.2 pt; không còn chữ nào dưới 7 pt, trừ số mũ của nhãn trục như $10^{-6}$ (R6.2) |
| Chữ trong figure, bản TMLR | trung vị 7.0–7.3 pt | trung vị 8.4–8.5 pt (figure phóng 1.18) |
| Font trong figure | Nimbus Sans TT (build trên lab09) + CM | TeX Gyre Heros TT (build local: cùng nét chữ Helvetica) + CM; không có STIX, không có Type 3 |
| Vị trí tiêu đề bảng | 38/38 bảng ở dưới | 38/38 ở trên |
| Mục khai báo AI | "Use of large language models"; B ghi bản nháp chứng minh từ model và một bước "checked only by model-based audits" | "AI use statement" theo template ICLR 2027; cả A và B ghi mọi chứng minh là của tác giả và đã được tác giả kiểm |
| Caption mở đầu bằng kết luận (R6.5) | 6/22 figure | 13/22 figure |
| Trích dẫn | toàn `\citet`/`\citep`, không có `\cite` trần | không đổi |
| Tham chiếu chéo | luôn có `~` trước `\ref` | không đổi |
| Abstract | A ≈ 185 từ (TMLR), B ≈ 223 từ (NeurIPS) và 276 từ (TMLR) | không đổi, xem đề xuất P1 |
| Proof có khung Step (R4.6) | A 29/31, B 1/8 | không đổi, xem đề xuất P3 |

Đo bằng PyMuPDF trên PDF build bằng `submit/build.py` (pdflatex/latexmk). Script đo nằm ngoài repo; cách đo:
lấy cỡ chữ đã render của mọi span không thuộc font thân bài (NimbusRomNo9L, CM viết hoa) trong từng PDF.

## 3. Những gì đã sửa (mỗi commit một hạng mục, theo R7.2)

1. `40c2f60` Figure vẽ ở bề rộng 5.5 in của ICLR/NeurIPS (`FULL_W` trong `figstyle.py`). Các figure dàn trang bằng
   toạ độ inch được dàn lại cho khung hẹp hơn, giữ nguyên dữ liệu, màu và cỡ chữ: fig_landing, fig_collapse,
   fig_collapse_details, fig_signed_combinations, fig_learned_composition, fig_posterior_choice, fig_heun,
   fig_intervention_validation, fig_teaser, fig_swap. Một số nhãn được rút gọn khi caption đã chứa thông tin đó
   (liệt kê trong commit message). Figure của A nằm trong appendix bản ICLR không còn bị thu về 0.72 hay 0.82
   textwidth.
2. `8efa9e6` Tiêu đề của 38 bảng đặt trên bảng, thêm `\captionsetup[table]{position=top}`. Nguồn chỉ đổi thứ tự
   dòng.
3. `b72bd38` Hai mục khai báo AI viết lại theo template ICLR 2027, kèm checklist NeurIPS và README của B. Một commit
   sau bỏ câu về bản nháp chứng minh của B (P0).
4. `ed3f9de` Bảy caption mở đầu bằng kết luận mà paper đã nêu ở chỗ khác. Không đổi con số nào.
5. Grid ảnh CIFAR-10 của B (fig_image_training) được include đúng kích thước đã vẽ, không còn thu về 0.78.

Gate R8 trên branch này:
- notation lint: `clean`;
- build 6 bản: exit 0;
- `??`: 0;
- con số: so với bản build trên server của cùng revision, TMLR không đổi số nào trong text; chỉ khác nhãn trục
  của figure vẽ lại và cách pdftotext tách số;
- font: không có STIX;
- trang: Conclusion nằm trọn trong trang 9 ở A_iclr, B_iclr và B_neurips.

## 4. Đề xuất chưa áp dụng (tác giả quyết)

- **P0 (đã xong 2026-12-02).** Tác giả xác nhận ba chứng minh Theorem 4.1, Proposition C.1 và C.2 của B là do
  tác giả tự viết. Câu về "bản nháp từ model-based solver" (lấy từ ghi chú LLM ngày 2026-11-19) không đúng nên đã
  bỏ. B giờ ghi giống A ("All theorems and proofs are the authors' own and were verified by the authors"). Mục
  LLM trong checklist NeurIPS chuyển thành NA, vì LLM không phải thành phần của phương pháp. Các file trong
  `docs/review/disclosure_2026-12-01/` mô tả đoạn khai báo cũ; đó là biên bản lịch sử, nên giữ nguyên.
- **P1 (đã xong 2026-12-02).** Abstract rút còn khoảng 150 từ (R2.5): A khoảng 160 từ (TMLR) và 142 từ (ICLR); B
  khoảng 156 từ (TMLR) và 166 từ (NeurIPS/ICLR). Mọi claim và mọi qualifier giới hạn claim vẫn giữ. Các chi tiết bị
  cắt vẫn có trong thân bài: khoảng tin cậy $[0.804,0.855]$, $88\%$ ở mức nominal, $97\%$ khi không gần tie,
  khoảng $s$, và việc điều kiện landing không phát hiện copy tốt hơn khoảng cách tới ảnh train gần nhất.
- **P2. Caption còn mở đầu bằng nhãn (9/22).**
  - A: fig:intervention-validation ("Intervention diagnostics.").
  - B: fig:overview ("Overview of the paper."), fig:intuition, fig:landing-geometry, fig:mechanism, fig:heun.
  - Ba figure chi tiết trong appendix của B: fig:collapse-details, fig:cifar-training-grid, fig:image-class. Với
    figure phụ, giữ nhãn mô tả là chấp nhận được.
  - Gợi ý cho fig:heun: "With $36$ or $64$ steps, $c_k<1$ holds at every step of EDM's schedule for at least
    $99.6\%$ of on-atom samples; with $18$ steps it fails at the last steps."
  - Các figure còn lại cần tác giả chọn câu kết luận.
- **P3. Khung proof của B.** 7/8 proof của B chưa theo khung Setup → Step → Conclusion (R4.6). Việc này chạm vào
  proof nên cần gate "bất biến toán" và tác giả duyệt (R8).
- **P4. Bố cục ICML.** Nếu nộp ICML 2027: 2 cột, 8 trang, cần impact statement và AI Disclosure Statement. Figure
  full-width phải dùng `figure*` (rộng khoảng 6.75 in), còn figure 1 cột chỉ rộng khoảng 3.25 in. Bộ figure
  hiện tại vẽ cho khung 5.5 in nên phải vẽ lại dạng 1 cột.
- **P5. Overfull box (có từ trước, không do branch này).** A_iclr: 11 (lớn nhất 41.7 pt). B_iclr và B_neurips:
  2 (22.6 pt, ở display equation trong proof thuộc appendix). B_tmlr: 1 (2.2 pt, bảng `tab:swap`). A_tmlr và
  A_arxiv: 0. Nên xử lý những box nằm trong main text trước.
