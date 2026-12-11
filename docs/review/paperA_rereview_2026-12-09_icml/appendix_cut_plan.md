# Kế hoạch rút gọn appendix của Paper A cho bản hội nghị (ICML/ICLR)

Ngày 2026-12-09. Chỉ là kế hoạch, `main.tex` chưa sửa.
Số trang lấy từ `submit/pdf/A_icml.pdf` (90 trang) build cùng ngày; số dòng là dòng của
`paper_theory/main.tex` hiện tại.

## Nguyên tắc

1. **Chỉ cắt ở bản hội nghị.** ICML và ICLR dùng chung cờ `\ificlr` (main.tex dòng 33–36). Mọi phần
   cắt được bọc trong `\ificlr ... \else <bản đầy đủ> \fi` (hoặc một cờ mới `\ifconfshort`), nên
   bản TMLR và arXiv giữ nguyên 100 trang. `verify_paper_numbers.py` đọc nguồn ở mọi nhánh, nên các
   kiểm tra `in_tex` không bị ảnh hưởng.
2. **Không bỏ kết quả toán.** Mọi định lý, mệnh đề vẫn có phát biểu và chứng minh trong bản hội
   nghị. Phần cắt chỉ gồm thí nghiệm phụ, đoạn trùng lặp, và chi tiết kỹ thuật của kiểm chứng số.
3. **Phần số bị cắt chuyển sang supplementary.** `supp_A` (zip code ẩn danh) đã có sẵn trong
   `build.py`. Phần cắt được thay bằng 1–2 câu trong PDF: tóm tắt kết quả và trỏ tới tên script
   trong supplementary. Không trỏ tới bản arXiv, vì làm vậy lộ danh tính.
4. **Mỗi phần cắt phải còn một câu thay thế.** Những mục được thêm vào để trả lời panel (handoff
   bound, certified sink, stress test) giữ lại kết luận, chỉ bỏ chi tiết.

## Hiện trạng (bản ICML)

| Phần | Trang | Số trang |
|---|---|---|
| A. Material moved from the main text | 16–25 | 10 |
| B. Proofs for Section 4 | 26–34 | 9 |
| C. Proofs for Section 5 | 35–66 | 32 |
| D + E | 67–70 | 4 |
| F. Numerical protocols | 71–90 | 20 |
| **Tổng appendix (kể cả 2 trang mục lục và ký hiệu)** | 14–90 | **≈ 77** |

## Đợt 1: F. Numerical protocols (rủi ro thấp, không đụng toán của thân bài), 20 → khoảng 9 trang

| # | Mục (dòng, trang) | Hành động | Tiết kiệm | Tham chiếu từ thân bài cần sửa |
|---|---|---|---|---|
| F1 | Learned guided label averaging in d=8, d=32 "(anecdote)" + Table 20 (6970–7019, tr. 87–89) | Bỏ khỏi bản hội nghị. Lưới chưa xong (10/27 run) và tự gọi là anecdote, nên trong bản ngắn chỉ có hại. Câu ở Limitations đổi thành "learned runs use d ≤ 2". | ≈ 2.5 | `tab:learned-composition-nd` (2) |
| F2 | A bound after the two-atom handoff: 4 lemma + 3 mệnh đề (6616–6969, tr. 83–87) | Thay bằng một đoạn khoảng 8 dòng: phát biểu Corollary "Robust classification" không kèm chứng minh, rồi trỏ tới supplementary. Caption Hình 1(d) và Hình 11 giữ câu "illustrates the two-atom theorem embedded in d=3072". | ≈ 3 | `app:cifar-composition` (3): giữ label ở đoạn thay thế |
| F3 | A certified sink test: 1 lemma + 2 mệnh đề + `alg:classify` (6156–6331, tr. 78–81) | Giữ phát biểu Prop. "Certified lower bound on the basin probability" và một dòng kết quả. Chứng minh trapping ball và cận Lipschitz chuyển sang supplementary. | ≈ 2.5 | `apx:certsink` (1), `alg:classify` (1) |
| F4 | Orientation of the simplex configurations (6332–6434, tr. 81–82) | Chuyển sang supplementary, chỉ để lại câu "coordinates as in script X". | ≈ 1 | không có |
| F5 | Exact-field stress test + Positive control + "The stress test cannot see an attracting tie" (5791–5870, tr. 72–73) | Gộp thành một đoạn khoảng 10 dòng cộng Table 13. Gọi rõ đây là *sanity check* (panel 12-05 DA ii). | ≈ 0.8 | `tab:stress` (1) |
| F6 | A copy-detection check + The copy threshold (5636–5678, tr. 72) | Rút còn 2 câu: kết quả và ngưỡng, kèm trỏ tới script. | ≈ 0.7 | không có |
| F7 | Negative prompts (Prop. F.1) (5964–6087, tr. 76–78) | **Chuyển** sang C.8 "Two-atom ties", vì đó là chứng minh chứ không phải protocol. Không tiết kiệm trang, nhưng không còn chuyện mệnh đề nằm trong mục "Numerical protocols". Phần bảng và script giữ ở F. | 0 | `apx:negprompt`, `prop:negprompt`, `tab:negprompt`: label đi theo |
| F8 | Siết câu chữ còn lại trong F.1, F.2 (mô tả protocol lặp lại tham số) | Biên tập | ≈ 1 | — |

Tổng đợt 1: **khoảng 11 trang.**

## Đợt 2: A. Material moved from the main text, 10 → khoảng 6 trang

| # | Mục | Hành động | Tiết kiệm |
|---|---|---|---|
| A1 | Tên section | Đổi thành "Additional discussion, figures and known results". Bỏ câu mở đầu "material that the conference version moves out of the main text". | 0 |
| A2 | A.2 Extended related work (tr. 17–18) | Trong thân bài đặt một **bảng so sánh với prior work** (gợi ý từ bài tham khảo). A.2 bỏ những đoạn trùng với bảng, chỉ giữ phần chi tiết về Jiang & Ma, Liu & Zuazua và Gao et al. | ≈ 1 |
| A3 | A.3: template chứng minh + `templatetab` | Template đã được nhắc lại ở C.3 "Two general steps", nên giữ một chỗ (C.3) và ở A.3 chỉ để một câu trỏ tới. | ≈ 1 |
| A4 | A.3: các hình phase, tie-mechanism, spectral basins | Giữ hình spectral basins (Hình 3, được dẫn nhiều). Hình phase và hình tie-mechanism chỉ giữ ở TMLR, hoặc gộp thành một hình hai panel. | ≈ 1 |
| A5 | A.4 Numerical evidence (bản đầy đủ của §7) | Bỏ những câu lặp lại thân bài; giữ bảng. | ≈ 1 |

Tổng đợt 2: **khoảng 4 trang.**

## Đợt 3: Chứng minh (cần anh quyết, vì đụng nội dung toán), 45 → khoảng 38 trang

| # | Mục (trang) | Phương án | Tiết kiệm | Rủi ro |
|---|---|---|---|---|
| P1 | C.4 Positive mixtures + C.5 Guidance (tr. 40–49) | Lõi ở cường độ cố định đã có trong Jiang & Ma và Liu & Zuazua. Dẫn nguồn cho lõi, chỉ chứng minh đầy đủ phần mở rộng (mixing measure tùy ý, schedule BV có bước nhảy). | ≈ 3 | Trung bình. Phải chắc là phần mở rộng tách được khỏi lõi mà không cần lặp lại lập luận. |
| P2 | B.2–B.3 Hard conditioning (tr. 28–33) | Giữ phát biểu (abstract và bảng regime dẫn tới `thm:hardconj`, `thm:hardconj-class` 9 lần). Rút chứng minh Thm "labels covering several examples; local" thành sketch, bản đầy đủ chỉ giữ ở TMLR. | ≈ 2 | Thấp đến trung bình. Đây là kết quả phụ, ngoài chế độ chính của bài. |
| P3 | C.1 Relation to the closest convergence theorems (tr. 35–37) | Khi đã có bảng so sánh ở thân bài thì rút còn khoảng 1 trang. | ≈ 1 | Thấp |
| P4 | C.6 "Size of the basin just above the threshold" (tr. 52–55) | Giữ phát biểu và phần scaling, rút chi tiết tính toán. | ≈ 1 | Thấp (`apx:threshold-scaling` được dẫn 3 lần, label vẫn giữ) |

Không đề xuất cắt C.7 (Thm 5.4), C.8 và C.9 (trường hợp tới hạn), vì đó là phần mới và mạnh nhất
của bài.

Tổng đợt 3: **khoảng 7 trang.**

## Kết quả dự kiến

| | Hiện tại | Sau đợt 1 | Sau đợt 1+2 | Sau đợt 1+2+3 |
|---|---|---|---|---|
| Appendix (bản ICML) | ≈ 77 | ≈ 66 | ≈ 62 | ≈ 55 |
| Tổng PDF ICML | 90 | ≈ 79 | ≈ 75 | ≈ 68 |
| Bản TMLR, arXiv | 100 | 100 | 100 | 100 |

## Kiểm tra sau mỗi đợt

- Build cả 4 bản; ICML vẫn hết thân bài ở tr. 8; không có `??` và không có overfull mới.
- `verify_paper_numbers.py` vẫn qua hết (hiện 1360/1360).
- Grep mọi `\ref` từ thân bài tới các label bị bọc trong `\else`, để không còn tham chiếu treo ở
  bản ICLR/ICML (cột cuối của các bảng trên liệt kê sẵn).
- Bảng vị trí chứng minh (`tab:roadmap`) và đoạn "Organization of the appendix" phải cập nhật cho
  khớp.
- `supp_A` phải có đủ script và README cho từng mục chuyển sang supplementary (F2, F3, F4, F6).

## Việc cần anh quyết

1. Đồng ý nguyên tắc chỉ cắt ở bản hội nghị và giữ TMLR/arXiv đầy đủ?
2. Làm đợt nào: chỉ đợt 1 (an toàn), đợt 1+2, hay cả đợt 3 (cần anh duyệt lập luận P1)?
3. F1 (lưới d=8/32): bỏ hẳn ở bản hội nghị, hay giữ một câu "an incomplete grid in higher dimension
   found no blend" kèm trỏ tới supplementary?

## Kết quả đợt 1 (2026-12-09, trên `paper_theory/main_conf.tex`)

- F1–F7 đã làm. Lemma "Exact profile equation with remainder" (`lem:handoff-profile`) được chứng minh C.9
  (trường hợp tới hạn) dùng, nên nó được chuyển vào C.9 cùng phần ký hiệu, không cắt.
- Bản ICML từ 90 xuống **85 trang**; bản ICLR từ 95 xuống **89 trang**. Thấp hơn ước tính (−11) vì:
  Prop. F.1 chỉ chuyển chỗ (C.8–C.9 dài thêm khoảng 2 trang), và phần F còn 14 bảng/hình
  nên bố cục bị float chi phối (hai trang cuối chỉ còn 276 và 435 từ).
- Thân bài ICML vẫn hết ở tr. 8; không có `??`, không có tham chiếu treo ở lần chạy cuối, số overfull
  bằng bản gốc (8).
- `verify_paper_numbers.py` có thêm biến `PAPER_A_TEX`; chạy với `main_conf.tex`: 1360/1360.
- `supp_A.zip` (90.0 MB) có thêm `extended_version.pdf` (bản ICML đầy đủ, ẩn danh) và một mục README
  cho nó; đây là chỗ các câu "supplementary material" trong bản rút gọn trỏ tới.

## Kết quả đợt 2 (2026-12-09, trên `paper_theory/main_conf.tex`)

- A1: section đổi tên thành "Additional discussion, known results and figures"; bỏ câu "material that
  the conference version moves out".
- A2: không thêm bảng so sánh vào thân bài (thân bài ICML đã kín 8 trang). Rút đoạn Hopfield
  (giữ đủ bốn trích dẫn và phép so sánh phổ) và đoạn hội tụ (chi tiết chuyển về C.1).
- A3: bỏ khung template lặp (thân bài ICML đã có); giữ Table 5 (cách mỗi kết quả kiểm hai bước).
- A4: bỏ hình tie-mechanism và phase khỏi bản hội nghị (chỉ nhánh TMLR dẫn tới chúng).
- A5: A.4 bỏ phần lặp §7 và các protocol ở F; giữ các bảng và hình mà thân bài dẫn tới.
- Phần A: tr. 14–25 → 14–23. Bản ICML 85 → **83 trang**, ICLR 89 → **87 trang**.
- Thân bài vẫn hết ở tr. 8; không có `??` hay tham chiếu treo; verify 1360/1360 trên cả `main.tex` và
  `main_conf.tex`.

## Kết quả đợt 3 (2026-12-09, trên `paper_theory/main_conf.tex`)

- **P1 không làm như kế hoạch.** Đọc lại C.4–C.5 thì chứng minh của Thm 5.1 và Thm 5.2(c) chính là phần
  mới (mixing measure tùy ý, schedule BV có bước nhảy hoặc tiến chậm). Kết quả của Jiang & Ma và
  Liu & Zuazua chỉ phủ trường hợp cường độ cố định, và C.1 đã trình bày phép suy ra đó. Nếu dẫn nguồn thay
  cho chứng minh thì sẽ mất đúng phần đóng góp. Thay vào đó, hai chứng minh phụ được rút thành sketch:
  Example "exceptional set can be a hyperplane" và Prop. Label bottleneck.
- P2: chứng minh Thm "hard conjunction with labels covering several examples; local" thành sketch, đoạn
  kiểm số theo sau còn một câu. Chứng minh Thm hard conjunction (identifying labels) giữ nguyên, vì bản
  local dẫn tới các bước của nó.
- P3: C.1 bỏ các câu về Azangulov và Cao lặp với A.2; phép suy ra từ Jiang & Ma và Liu & Zuazua và Table
  so sánh giữ nguyên.
- P4: đoạn "Size of the basin just above the threshold" rút phần giải phương trình Bernoulli; luật
  $P_0$ và phép so số giữ nguyên.
- Mỗi sketch kết thúc bằng câu trỏ tới supplementary (`extended_version.pdf` có chứng minh đầy đủ).
- Bản ICML 83 → **81 trang**, ICLR 87 → **86 trang**. Thân bài vẫn hết ở tr. 8; không có `??` hay
  tham chiếu treo; overfull 8 như bản gốc; verify 1360/1360.

## Tổng kết ba đợt

| | Ban đầu | Sau đợt 1 | Sau đợt 2 | Sau đợt 3 |
|---|---|---|---|---|
| ICML (`A_icml_conf`) | 90 | 85 | 83 | 81 |
| ICLR (`A_iclr_conf`) | 95 | 89 | 87 | 86 |

Appendix bản ICML còn khoảng 68 trang. Phần còn lại chủ yếu là chứng minh của các định lý chính
(C.4–C.9, khoảng 33 trang) và các bảng số mà thân bài dẫn tới. Muốn giảm thêm thì phải bỏ cả kết quả,
chẳng hạn chuyển toàn bộ hard conditioning (B.2–B.3) hoặc label noise trong mạng huấn luyện (F.1) sang
bản mở rộng; việc đó thay đổi phạm vi của bản hội nghị.
