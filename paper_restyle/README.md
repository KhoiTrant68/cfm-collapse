# paper_restyle: bản viết lại phong cách của bài A (ICML) và bài B (NeurIPS)

Thư mục này chứa hai bản sao để viết lại văn phong, hình minh họa và cách trình bày chứng minh. Bản đang nộp không đổi:

| Bản sao | Sao từ | Target build | PDF |
|---|---|---|---|
| `A_icml/` | `paper_theory/` (2026-12-13, `63e554f`), bỏ `main.tex`; đồng bộ lại 2026-12-14 sau round 1–9 | `A_restyle_icml_conf` (`main_conf.tex`, ICML) | `submit/pdf/A_restyle_icml_conf.pdf` |
| `B_neurips/` | `paper_mechanism/` (2026-12-13, `63e554f`) | `B_restyle_neurips` (NeurIPS 2026) | `submit/pdf/B_restyle_neurips.pdf` |

Build (từ thư mục gốc repo). Hai target này chỉ build khi được gọi tên, `python submit/build.py` không có đối số sẽ không build chúng:

```bash
PYTHONPATH=. python -B submit/build.py A_restyle_icml_conf B_restyle_neurips
```

Ngay sau khi sao, hai target cho ra PDF có văn bản trùng với `A_icml_conf` (87 trang) và `B_neurips` (62 trang).

**Lưu ý về nhánh.** Cả build ICML lẫn build NeurIPS đều đặt `\iclrtrue`, nên văn bản được in là nhánh `\ificlr …` và nội
dung của `\moveblock` được đẩy xuống phụ lục. Các nhánh `\else` chỉ dùng cho TMLR/arXiv. Ở đây chỉ sửa nhánh được in.

**Kiểm số liệu.** `scripts/checks/verify_paper_numbers.py` ghim từng câu chứa số trong `paper_theory/` và
`paper_mechanism/`, không đọc các bản sao này. Nếu tác giả chọn dùng bản viết lại, phải chuyển văn bản về thư mục gốc
và cập nhật các mẫu câu trong script; mọi con số phải giữ nguyên.

## Đồng bộ 2026-12-14

`A_icml/main_conf.tex` được gộp ba chiều: gốc là `paper_theory/main_conf.tex` ở `63e554f`, một bên là bản viết lại,
bên kia là `paper_theory/main_conf.tex` sau round 1–9 (panel 2026-12-13, mục 1–44). `refs.bib` và
`figures/fig_learned_composition.pdf` được chép lại từ `paper_theory/`. Sau khi gộp, hiệu giữa bản sao và
`paper_theory/main_conf.tex` chỉ còn các sửa đổi phong cách. Verifier chạy trên bản sao
(`PAPER_A_TEX=paper_restyle/A_icml/main_conf.tex`): 1727 đạt, 0 lỗi.

Ba chỗ xung đột được giải như sau:
- **Mở đầu.** Giữ văn bản viết lại, thêm các thay đổi của panel: bỏ trích dẫn `biroli2023diffusion`; câu "Little of
  it transfers, which we report as a scope result and a limitation, not as a contribution: …" thay cho chỗ trỏ
  "(contribution~4)", vì `paper_theory` đã bỏ đóng góp 4; câu "The blend results below, the sign rule, the threshold
  and the spectral test, hold only in this regime"; và "where composition is deployed, … a local result: there we
  have no global result and none for three or more fields".
- **Proof idea của Theorem `thm:spectral`.** Giữ "First / Next / Finally"; đoạn phạm vi lấy nội dung mới của
  `paper_theory` (câu về $w_c$ trong cấu hình đối xứng, Remark `rem:generic`). `paper_theory` đã dùng cùng cách dời
  đoạn này xuống phụ lục.
- **Outline of the proof (phụ lục).** Giữ; sửa cách chia nhóm cho khớp câu mà `paper_theory` thêm vào bước Setup:
  "Step 4 proves a Lyapunov–Perron graph theorem, and Step 5 brings the system … to the form".

Vì `paper_theory` đã dời đoạn phạm vi giống bản viết lại, bản viết lại mất chỗ trống cũ và tràn sang trang 9. Để giữ
8 trang (bản ICML):
- đoạn "Technical challenges." được in trong phụ lục, ở cuối phần tổng quan (`\icmlmoveblock{techchallenges}`);
- câu mở và đoạn "Interventions on the exact field." được gộp thành một đoạn, bỏ tiêu đề in đậm;
- đoạn "Positive priors." bỏ tiêu đề in đậm;
- bỏ câu "The contributions of our paper are three-fold:" (đóng góp 4 đã bị `paper_theory` bỏ).

`B_neurips/` không cần đồng bộ: `paper_mechanism/` không đổi kể từ `63e554f`.

## Quy tắc

- Chứng minh là của tác giả. Ở đây chỉ được đổi cách trình bày: thêm lộ trình, tên các bước, câu giải thích giữa các
  phương trình, tách bổ đề. Không đổi lập luận, giả thiết hay kết luận. Mỗi chỗ chạm vào chứng minh được ghi trong
  bảng "Thay đổi cần tác giả duyệt" bên dưới.
- Không sửa đoạn AI use statement.
- Không thêm hay bớt kết quả, con số, giới hạn. Lời rào chỉ được *dời chỗ* (vào giả thiết, Remark, Limitations),
  không được xóa.
- Tránh các từ dễ bị coi là văn AI, kể cả khi bài mẫu có dùng ("Crucially", "Notably", "not merely … but").

## Phong cách lấy từ bài mẫu

Bài mẫu đã đọc toàn văn (PDF): *First-Token Attraction in Mamba Dynamics* (arXiv 2611.08303, NeurIPS 2026),
*Kernelized Activation Steering* (2610.01062, NeurIPS 2026), *Functional Equivalence in Attention* (2606.17830,
ICML 2026), *Sigmoid Gating is More Sample Efficient than Softmax Gating in MoE* (2405.13997, NeurIPS 2024).

### Bài B (NeurIPS), theo Mamba và KAS

1. **Mở đầu** đi từ bối cảnh của lĩnh vực (2–3 câu), rồi một câu nêu khoảng trống ("In contrast, …"). Sau đó là một
   đoạn có tiêu đề in đậm nêu trở ngại chính, viết thẳng và dứt khoát (Mamba: "*Mamba dynamics is far more complicated
   than causal attention dynamics.*"), tiếp theo là một đoạn "Our approach.".
2. **Đóng góp**: mở bằng "Our main contributions are summarized as follows:", các gạch đầu dòng mở bằng chính khẳng
   định, có trỏ tới định lý hoặc mục. Sau đó là một đoạn kết quả ngắn và một đoạn "Organization." một câu cho mỗi mục.
3. **Hình 1** là sơ đồ đặt phương pháp cũ cạnh phương pháp mới (KAS Fig. 1: (a) DiM đưa mọi điểm vào yên ngựa, (b) KAS
   đưa mỗi điểm về mode gần nhất). Chú thích tả bối cảnh, rồi nói (a) và (b) làm gì. Với B: (a) phép swap chỉ so với
   ảnh huấn luyện, (b) phép thử giữ lại (seen − unseen).
4. **Lý thuyết**: trước các phát biểu hình thức có một tóm tắt không hình thức ("Intuitively, we will prove the
   following:" kèm Observation (i), (ii)). Định lý có tiêu đề dạng khẳng định trong ngoặc ("Theorem 3.6 (All tokens are
   exponentially attracted by the first token)"). Sau định lý là một Remark một câu nói ý nghĩa, và một đoạn
   "Proof strategy." chia các bước có tên ("Step 1 (two-token reduction). …").
5. **Chứng minh ở phụ lục**: mở bằng "Outline of the proof." Dùng các bước có tên (Step 1: …, Claim 1 …), mỗi phương
   trình đi kèm một câu nói nó đến từ đâu ("Differentiation commutes with finite sums, so", "By hypothesis each summand
   is at most H, so"), và kết bằng "Combining Steps 1–3, we conclude …".
6. **Lời rào**: thân bài khẳng định thẳng; điều kiện nằm trong giả thiết của định lý; phần "không chứng minh được
   điều gì" gom về Limitations.

### Bài A (ICML), theo Functional Equivalence và Sigmoid-MoE

1. **Mở đầu** bằng một câu nêu nghịch lý ("The training of deep neural networks reveals a seeming paradox"), rồi các
   đoạn nền có tiêu đề in đậm, mỗi đoạn dày trích dẫn. Tiếp theo là đoạn "Technical challenges." gọi tên trở ngại.
2. **Đóng góp**: danh sách đánh số, mỗi mục là "In Section n, we …" kèm tham chiếu sống; hoặc kiểu MoE: "The
   contributions of our paper are three-fold:" với (C.1)–(C.3) và tiêu đề in đậm, mỗi mục trỏ tới định lý và bảng.
3. **Bảng 1 đặt ngay trong mở đầu** làm teaser (MoE đặt bảng so sánh tốc độ vào mở đầu). Bài A đã có
   `tab:interventions`, chỉ cần đưa lên.
4. **Sau mỗi định lý** có một đoạn "The above result indicates …"; nếu có nhiều hệ quả thì dùng (i), (ii), (iii)
   ("The following remarks regarding Theorem 2 are in order."). Định nghĩa đi kèm một đoạn "Example." với hai trường
   hợp tương phản.
5. **Ý chứng minh trong thân bài**: "It proceeds as follows. First, … Next, … Finally, …". Với chứng minh dài:
   "Although the proof is somewhat lengthy, the intuition behind Theorem 4.1 can be understood …".
6. **Phụ lục**: mục lộ trình (Appendix A, "Organization of the Paper and Appendix") tóm tắt từng chứng minh, kèm câu
   "readers not interested in the detailed proofs may safely skip …". Mỗi chứng minh dài mở bằng "To enhance clarity,
   we begin by outlining the main steps of the proof at a high level:" với các bước đánh số có tên, rồi "Step 1." …
   Các bổ đề dùng chung gom vào một phụ lục "Key lemmas" và được phát biểu độc lập.
7. **Ký hiệu**: một đoạn "Notation." ở cuối mở đầu, và một bảng ký hiệu ở phụ lục.

## Kế hoạch

| Bước | Bài | Phần | Trạng thái |
|---|---|---|---|
| 1 | A, B | Mở đầu và đóng góp | xong lượt 1 (2026-12-13); A vẫn 8 trang, B vẫn 9 trang |
| 2 | A | Bảng 1 đã nằm trong mở đầu; tiêu đề định lý đã ở dạng khẳng định. Đoạn phạm vi của Theorem 5.4 (spectral) dời xuống phụ lục C.7 (bản ICML), lấy chỗ cho hai đoạn "Proof idea" kiểu "First / Next / Finally" | xong lượt 3; vẫn 8 trang |
| 3 | B | Observation không hình thức, tiêu đề định lý dạng khẳng định, hai đoạn "Proof strategy." (ở bản NeurIPS các phần này nằm trong phụ lục A.4). Hình 1 hiện có đã là sơ đồ (a) swap kèm đối chứng / (b) ví dụ; chưa vẽ hình mới | xong lượt 2 |
| 4 | A, B | Cả hai bài đã có bảng ký hiệu, bảng lộ trình và chứng minh chia bước có tên. Thêm: câu "readers … may skip" (A, B) và "Outline of the proof." cho chứng minh spectral của A | xong lượt 2 |
| 5 | A, B | B: câu mở của Conclusion. Limitations của B đã chia đoạn có tiêu đề nên giữ nguyên. A: không đổi vì giới hạn trang. A 8 trang, B 9 trang | xong lượt 2 |

## Thay đổi cần tác giả duyệt

Mọi chỗ chạm vào chứng minh, phát biểu định lý hay lời rào trong thân bài.

| Bài | Vị trí | Thay đổi | Duyệt |
|---|---|---|---|
| A | §1, đoạn mở | Câu mở dạng nghịch lý: "The regression target of flow matching poses a tension. … yet practice rarely samples it as it is." | |
| A | §1, "Technical challenges." (mới) | Đoạn mới tóm tắt trở ngại, lấy từ các proof sketch hiện có: động năng hữu hạn và vết hiệp phương sai dương gần giới hạn ngoài support (§4); trường bị trừ có thể làm vết âm tại tie, nhưng profile vẫn có thể là điểm yên ngựa (§5.4). Cần tác giả xác nhận cách tóm tắt này đúng. | |
| A | §1, "Positive priors." | Bỏ câu "every fixed affine combination of two fields returns … while three fields … can give a blend positive probability"; ý này vẫn ở đóng góp 1 và 3. Bỏ câu "For memorisation theory the results characterise the regression target; with positive priors they mark which guidance and composition recipes can move the support of its endpoint law as $t\to1$." | |
| A | §1, "Interventions on the exact field." | Câu "a network with integrable Lipschitz bounds has no endpoint atoms at all (Proposition)" được thay bằng trỏ tới đóng góp 4, nơi ý này đã có. | |
| B | §1, đoạn có tiêu đề (mới) | "Readouts against the training images cannot tell memorisation from convergence." Lập luận lấy từ abstract và đoạn cũ; không có kết quả mới. | |
| B | §1, đóng góp | Đoạn kết quả cũ ("The test is informative on the models that memorise …") được gộp vào gạch đầu dòng 2 và 3; đoạn hai giao thức đã công bố thành gạch đầu dòng 4. Tiêu đề gạch 2 đổi thành dạng khẳng định: "On models trained on 500 to 2000 images, the training set matters from the highest swap level". | |
| B | §1, "Scope." (mới) | Gom các lời rào cũ (không phải detector tốt hơn, lý thuyết có điều kiện, inductive bias chưa kiểm) vào một đoạn; không xóa câu nào. | |
| B | Phụ lục A.4, Observation (mới) | Tóm tắt không hình thức ba ý (i) sai số tương đối quyết định việc landing, (ii) độ trượt của endpoint bị chặn bởi sai số đã scale, (iii) loss huấn luyện nhỏ không cho kiểm soát này; lấy từ các đoạn diễn giải có sẵn. | |
| B | Theorem `thm:relerr`, `thm:transfer` | Tiêu đề đổi: "Landing under relative field error" → "Landing is decided by the relative field error"; "Endpoint transfer" → "The endpoint misses its example by at most the scaled error". | |
| B | Sau hai định lý (mới) | Đoạn "Proof strategy." tóm tắt các bước có sẵn trong chứng minh ở Appendix C.1 và B.1. | |
| B | §6 Conclusion | Thêm câu mở "We introduced a held-out test for the denoiser swaps of hybrid samplers." | |
| A | Phụ lục, chứng minh Theorem `thm:spectral` (mới) | Đoạn "Outline of the proof." chia 10 bước có sẵn thành bốn nhóm; viết từ tên các bước. | |
| A, B | "Organization of the appendix" | Thêm câu cho biết các phát biểu tự đủ, người đọc có thể bỏ qua chứng minh chi tiết. | |
| A | §5.4, đoạn phạm vi của Theorem `thm:spectral` | Bản ICML: dời xuống đầu chứng minh ở Appendix C.7 dưới tiêu đề "Scope of Theorem 5.4." (`\icmlmoveblock{spectralscope}`); thân bài còn câu trỏ "The scope of the theorem is discussed in Appendix C.7". Nội dung đoạn không đổi; bỏ "in Appendix C.7" sau Remark vì đoạn đã ở đó. TMLR/arXiv giữ nguyên văn bản cũ. | |
| A | "Proof idea" của Theorem `thm:composition` và `thm:spectral` | Chèn "First, / Next, / Finally," trước các câu có sẵn; không đổi nội dung. | |
| A | §1, đồng bộ 2026-12-14 | Đoạn "Technical challenges." in ở phụ lục trong bản ICML; câu mở gộp với đoạn can thiệp; bỏ tiêu đề "Interventions on the exact field." và "Positive priors."; bỏ "three-fold". Lý do: giữ 8 trang sau khi gộp các thay đổi của panel. | |
| A | Phụ lục, Outline of the proof của `thm:spectral` | Nhóm bước sửa thành "Step 4 … Lyapunov–Perron graph theorem, Step 5 … to the form", khớp câu Setup của `paper_theory`. | |
