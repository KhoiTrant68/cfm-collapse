# Paper A (ICML) đối chiếu với writing guide của zlab-princeton (2026-12-19)

Nguồn guide: https://github.com/zlab-princeton-internal/writing-guide (README, CC-BY-4.0).
Bản được kiểm: `submit/pdf/A_icml_conf.pdf` (build từ `paper_theory/main_conf.tex` tại `62e24c4`),
93 trang, thân bài trang 1-8. Số dòng `main_conf.tex` ghi là `L…`.

Theo quy tắc LLM.1 của guide và nguyên tắc của tác giả, đây chỉ là danh sách đề xuất. Không
có chỗ nào trong file `.tex` bị sửa.

Lưu ý ràng buộc: thân bài đang kín đúng 8 trang (Conclusion kết thúc ở trang 8). Mọi đề xuất
làm tăng số dòng (tách đoạn, thêm câu) cần đi kèm một chỗ cắt tương ứng.

## 1. Đạt, không cần làm gì

| Quy tắc | Kết quả |
|---|---|
| L.2 tự khen, L.6 từ "kiểu AI", L.8 contraction | Thân bài: 0. Phụ lục: "critical" chỉ là thuật ngữ (critical guidance), "Moreover" ×4, "essentially" ×2, "additionally" ×1 |
| L.5 "widely believed" không trích dẫn | 0 |
| F.2 em dash trong văn | 0 |
| S.7 Limitations, S.6 trường hợp thất bại | Có §8; mạng học trượt blend được báo ở §7 và Table 2 |
| S.9 Related work 2-4 đoạn dùng `\paragraph` | 3 đoạn |
| S.12 không subsubsection, không section chỉ có 1 subsection | Đạt |
| F.5 tiêu đề `\paragraph` chỉ viết hoa chữ đầu | Đạt (ngoại lệ "Scope of Theorem…" là tên riêng) |
| C.3 số tài liệu tham khảo | 85 (≥ 60) |
| C.10 màu link | Xanh dương, không dùng đỏ/hồng |
| LLM.2 công bố dùng LLM | Có AI Use Statement |
| SUB.1 lấp đầy giới hạn trang | Thân bài kết thúc ở trang 8 |
| S.3 abstract < 18 dòng khổ 1 cột | 28 dòng ở cột hẹp của ICML, tương đương khoảng 15 dòng khổ 1 cột |

## 2. Đề xuất nên làm (không tốn trang hoặc tốn rất ít)

1. **S.10 Conclusion (L2117-2125).**
   - Conclusion hiện chỉ nhắc lại abstract, không có hàm ý hay hướng tiếp theo.
   - Guide đề xuất đặt tên "Conclusion and discussion" và thêm 1-2 câu nhìn về phía trước. Các
     câu hỏi mở đã có sẵn trong bài: trained compositional sampler có chạm tới blend không; kết
     quả toàn cục cho shared labels; sampler ngẫu nhiên.
   - **Nhất quán nội dung.** Câu "These blend results need strictly positive priors, which no
     known deployed pipeline produces" mâu thuẫn với §1 (L294-298). §1 nói noise augmentation
     của Ho et al. và nhánh text-embedding-noise của Somepalli et al. *có* tạo prior dương,
     cái chưa ai làm là average/guide/compose các nhãn đó qua nhiều record. Nên dùng lại mệnh
     đề của §1, như nhánh của Khang đã làm: "…and we know of no deployed pipeline that
     averages, guides or composes such labels across records."
2. **C.9 trích dẫn theo thứ tự thời gian.** Bốn nhóm sai thứ tự:
   - L271, L334: `gu2023memorization,gao2024flow,bertrand2025closed` in ra là (2025; 2024; 2025).
     Đổi thành `gao2024flow,gu2023memorization,bertrand2025closed`.
   - L634: (2025; 2024; 2025). Đổi thành `biroli2024dynamical,gu2023memorization,bertrand2025closed`.
   - L654: `pidstrigach2022, gu(2025), biroli2024, buchanan2025, gao2024, …`. Xếp lại theo năm.
   - L541: `dockhorn2023, dwork2014`. Đổi thành `dwork2014algorithmic,dockhorn2023differentially`.
3. **L.10 "e.g.,".** Năm chỗ dùng `e.g.\ ` không có dấu phẩy (L435, L437, L441, L443, L1326).
   Bốn chỗ đầu nằm trong Table 1, thêm dấu phẩy không tốn dòng.
4. **L.9 viết tắt chưa định nghĩa trong thân bài.**
   - "MLP" (L491, L1857) và "CFM network" (caption Table 2, L1570/1578).
   - "RK4" (L588, L1889) và "U-Net" phổ biến, có thể để nguyên.
   - Đề xuất tối thiểu: viết "conditional flow matching (CFM)" ở lần đầu, hoặc thay "standard CFM
     network" bằng "standard velocity network".
5. **C.6 / F.1 BibTeX không đồng nhất.**
   - 4 mục NeurIPS thiếu "(NeurIPS)" trong booktitle (12 mục còn lại có).
   - 1 mục CVPR có "Proceedings of the …", 2 mục còn lại không có.
   - 23 mục có `volume`, 18 mục có `pages`. Guide khuyên bỏ hai trường này cho bài hội nghị.
     Làm vậy chỉ rút ngắn phần References, không ảnh hưởng 8 trang thân bài.
6. **F.1 chính tả.** Bài dùng chính tả Anh (centre ×43, minimis-, normalis-). Còn một chỗ
   "neighborhood" kiểu Mỹ ở phụ lục (L4865). Các chữ "memorization/generalize" khác chỉ nằm
   trong tên bài báo được trích, giữ nguyên.
7. **AP.7 / AP.8 phụ lục.**
   - Phụ lục dài khoảng 84 trang mà không có mục lục. Hiện chỉ có đoạn văn "Organization of
     the appendix".
   - Guide yêu cầu có mục lục khi phụ lục dài hơn 5 trang. Có thể thêm một mục lục riêng cho
     phụ lục (ví dụ gói `etoc`, `\localtableofcontents`) ngay dưới tiêu đề. Việc này không
     tốn trang thân bài.

## 3. Đề xuất về cấu trúc (tốn trang hoặc thay đổi lớn, tác giả quyết)

8. **S.2 / S.1 đoạn văn dài.** Guide giới hạn khoảng 14 dòng cho khổ 2 cột. Đo trên PDF, các
   đoạn sau vượt mức:

   | Trang | Đoạn | Số dòng (ước tính) |
   |---|---|---|
   | 1 | Intro đoạn 1 ("Flow matching… Little of it transfers…") | khoảng 27 |
   | 1-2 | Intro đoạn 2 ("We consider interventions…") | khoảng 33 |
   | 2 | "What the answer changes." | khoảng 25 |
   | 2 | Contribution 1 | 21 |
   | 4 | "Notation and template." | 21 |
   | 4 | "The exact field minimises (2)…" | 18 |
   | 6 | "The rescaled position ξ…" | 16 |
   | 8 | Limitations "Hard conditioning beyond the conjunction…" | 19 |

   Mỗi đoạn đang mang nhiều ý (S.1). Ví dụ, Intro đoạn 2 gồm: kết quả theo số trường và dấu;
   nguồn của prior dương; noise augmentation/Somepalli; "không phải dự đoán cho sampler thực";
   không phải chế độ CFG; Table 1 và hard conditioning; giới hạn h→0. Tách đoạn sẽ tốn dòng,
   nên muốn tách thì phải cắt chữ ở chỗ khác.
9. **S.4 chi tiết kỹ thuật trong Intro.**
   - Đoạn 1 có kết quả phạm vi kèm số hiệu: "Proposition D.1", "integrable Lipschitz bounds",
     "input centred at a tie". Đoạn "What the answer changes" có Table 9, Theorems B.5, B.7.
   - Guide khuyên không đưa chi tiết phương pháp vào Intro. Có thể chuyển phần "Little of it
     transfers…" sang §7 hoặc §8 và giữ lại một câu ở Intro.
10. **S.8 vị trí Related work.**
    - Guide mặc định đặt Related work ngay trước Conclusion. Bài A đặt ở §2.
    - Với bài lý thuyết, so sánh với Liu & Zuazua cần đến sớm, nên để §2 vẫn hợp lý. Nếu muốn
      theo guide, có thể chuyển nguyên §2 xuống trước §9 mà không thay đổi số trang. Cần build
      lại để kiểm tra vị trí float.
11. **F.1 viết tắt tham chiếu.**
    - Bài dùng "Theorem" ×224 và "Thm." ×42; "Section" ×72 và "Sec." ×2; "Appendix" ×88 và
      "App." ×2.
    - Dạng viết tắt hiện tập trung ở Contributions và Table 1, có lẽ để tiết kiệm chỗ. Nếu giữ,
      nên thống nhất quy ước: chỉ viết tắt trong bảng và trong ngoặc đơn. "Sec. 5.5" và
      "App. F.2" ở Contributions là hai trường hợp lẻ.

## 4. Không áp dụng hoặc không kiểm được

- **P.1, P.5, CR.\*, D.\*** (Overleaf, Grammarly, phát hành code, quảng bá): ngoài phạm vi bản nộp.
- **L.3 lỗi chính tả và ngữ pháp:** guide đề xuất Grammarly. Không chạy được trên server này.
- **LA.\* bố cục:** làm ở bước cuối, sau khi chốt nội dung.
- **AP.2 trang phụ lục thưa:** các trang 26, 90, 92, 93 có dưới 35 dòng chữ. Trang 26 là trang
  hình; 90-93 là bảng ở cuối, nên kiểm bằng mắt.

## 5. Trạng thái sau khi áp dụng mục 2 (2026-12-19)

Đã sửa trong `paper_theory/main_conf.tex` và `paper_theory/refs.bib`, chưa commit. `A_icml_conf`
build ra 94 trang (thêm 1 trang do mục lục phụ lục), thân bài vẫn kết thúc ở trang 8, không có `??`,
số hiệu mọi label giữ nguyên. Kiểm tra concordance vẫn đạt, `A_icml` build lại được 96 trang.

1. **Conclusion:** câu mâu thuẫn với §1 đã được sửa thành "These blends need strictly positive priors
   on labels combined across records, which no known pipeline uses." Để không tràn trang, em bỏ
   "deployed" và bỏ vế "and no global one" sau "(Theorem B.7)", vì "only local results" đã hàm ý
   điều đó. Em đã thử thêm câu hàm ý và câu "Whether trained compositional samplers reach the
   blends is open." nhưng chúng đẩy thân bài sang trang 9 nên phải bỏ. **Phần nhìn về phía trước của
   S.10 vẫn chưa làm được**, nếu muốn thêm thì cần cắt chữ ở chỗ khác.
2. **Thứ tự trích dẫn:** đã xếp lại cả bốn nhóm (L271, L334, L634, L654, L541).
3. **"e.g.,":** đã thêm dấu phẩy ở cả năm chỗ.
4. **Viết tắt:** caption Table 2 đổi "standard CFM network" thành "standard network". "MLP" vẫn
   chưa được định nghĩa: hai cách định nghĩa đã thử đều làm tràn trang 8, nên em để lại cho tác giả.
5. **BibTeX:** với `@inproceedings`, đã bỏ `volume`/`pages`, thêm "(NeurIPS)" cho 5 mục còn thiếu,
   bỏ "Proceedings of the" ở mục CVPR. Mục `@article` giữ nguyên volume/pages.
6. **Chính tả:** "neighborhood" đổi thành "neighbourhood".
7. **Mục lục phụ lục:** thêm gói `titletoc`, mục lục nằm cuối phần "Organization of the appendix".

## 6. Trạng thái sau khi làm mục 3 (2026-12-19)

Đã sửa trong `paper_theory/main_conf.tex`, chỉ ở nhánh `\ificlr` (bản ICML), chưa commit. `A_icml_conf`
build ra 94 trang, thân bài kết thúc ở trang 8 và cột phải trang 8 còn trống khoảng 5 dòng (trước đó gần
như không còn chỗ). Không có `??`, số hiệu của mọi label giữ nguyên so với trước đợt writing-guide,
concordance vẫn đạt.

8. **Đoạn dài.** Đã tách năm đoạn:
   - Intro đoạn 1: tách thành bối cảnh và câu hỏi nghiên cứu, đoạn sau bắt đầu từ "We ask a question about
     the regression target…".
   - Intro đoạn 2: tách thành ba đoạn: (i) kết quả theo số trường và dấu; (ii) nguồn của prior dương và phạm
     vi áp dụng ("Such priors arise…"); (iii) Table 1 và hard conditioning ("Table 1 sets…").
   - "What the answer changes": tách tại "For guidance and composition…".
   - "The exact field minimises (2)…": tách tại "Under hard conditioning…".
   - Limitations: tách phần phạm vi lý thuyết và phần numerics ("Outside one dimension…").

   Không tách hộp "Notation and template" (nó là hộp định nghĩa, đã chia S1/S2), đoạn "The rescaled
   position ξ" (đoạn thiết lập ký hiệu chạy liền vào phương trình) và các mục Contributions (là mục liệt
   kê, không phải đoạn văn).
9. **Chi tiết kỹ thuật trong Intro.**
   - Ở Intro đoạn 1, câu "Little of it transfers…" chỉ còn một câu, trỏ tới Proposition D.1 và §6–§7. Phần
     chi tiết đã bỏ khỏi Intro gồm "integrable Lipschitz bounds", "attracting fixed points" và "input
     centred at a tie… not in every seed". Phần này đã có sẵn ở §6 (Proposition D.1 và đoạn kế tiếp) và §7
     ("Learned fields"), nên không mất nội dung.
   - Ở "What the answer changes", vế "under hard conditioning the operative results are Theorems B.5 and
     B.7…" lặp lại Intro đoạn 2. Em đã thay vế đó bằng "under hard conditioning the conjunction blends at
     every w≥0, locally for shared labels (Table 1)", vẫn giữ giới hạn "locally for shared labels".
     "(Table 9)" vẫn được giữ.
10. **Related work: giữ ở §2, không chuyển.** Nếu chuyển §2 xuống trước Conclusion thì §3–§9 đều đổi số.
    Như vậy bảng concordance với bản mở rộng (`A_icml`) và mọi tham chiếu "Section N" trong phụ lục
    cũng phải đổi theo. Ngoài ra, phần so sánh với Liu & Zuazua cần đến sớm. Nếu anh/chị vẫn muốn
    chuyển, em sẽ làm riêng một đợt.
11. **Viết tắt: không đổi.** Trong phần văn bản ICML, dạng viết tắt (Thm./Prop./Cor./Sec./App.) chỉ xuất hiện
    trong các bảng và trong danh sách Contributions. Trong Contributions, mọi tham chiếu nằm trong ngoặc
    đơn đều viết tắt, nên bài đã theo một quy ước nhất quán: chỉ viết tắt trong bảng và trong
    Contributions. "Sec." và "App." ít xuất hiện chỉ vì Contributions ít khi tham chiếu tới section hay
    appendix. Nếu viết đầy đủ các tham chiếu trong Contributions thì tốn khoảng 1–2 dòng.

**Hai mục còn để ngỏ từ mục 5 (đã làm theo duyệt của tác giả):**
- MLP được định nghĩa ở lần dùng đầu tiên trong thân bài (§6, sau Proposition D.1): "A velocity multilayer
  perceptron (MLP) with Lipschitz activations…".
- Câu cuối Conclusion giờ là "It all concerns the deterministic exact flow, not a network; whether trained
  compositional samplers reach the blends is open."

Build lại: thân bài vẫn kết thúc ở trang 8 (cột phải còn khoảng 3 dòng), không có `??`, số hiệu label giữ
nguyên, concordance đạt.

## 7. Đồng bộ bản mở rộng `main.tex` (2026-12-19)

Khi kiểm tra, em thấy `main.tex` (target `A_icml`, nộp kèm dưới tên `extended_version.pdf`) không chỉ
thiếu các sửa của writing guide. Nó còn thiếu cả bốn commit sửa của panel ICML 12-18 (`2825854`,
`7c5a681`, `e4bebfd`, `7610984`), vì các đợt đó chỉ sửa `main_conf.tex`. Ví dụ, Conclusion của bản mở
rộng vẫn còn câu sai "none for three or more fields".

Em đã áp toàn bộ diff của `main_conf.tex` từ 9a75c86 đến hiện tại (31 hunk) lên `main.tex`:
- 22 hunk khớp đúng ngữ cảnh, không cần fuzz.
- 9 hunk lệch vì bản mở rộng diễn đạt khác. Em sửa tay từng hunk, giữ lời văn dài hơn của bản mở rộng ở
  những chỗ đó:
  - Intro đoạn 2: giữ nhánh `\ificml…\else` cũ.
  - "What the answer changes": giữ câu spectral đầy đủ, chuyển vế hard conditioning xuống cuối đoạn,
    kèm Theorems B.5, B.7 và Table 1.
  - Câu Liu & Zuazua: thêm vế "for guidance between nested supports…" vào cả hai nhánh.
  - Câu (S2): đổi thành "Θ ≥ c > 0 … measure at least δ > 0".
  - Đoạn spectral scope: áp câu R7.
  - Tách đoạn Limitations.
  - Conclusion: giữ vế "not a trained sampler" của bản mở rộng, thêm vế "whether trained compositional
    samplers reach the blends is open".
  - Thêm mục lục phụ lục, đặt trước khối concordance tự sinh.
  - Chứng minh Cor. 5.6(a), trường hợp w<0 (R10).

Kiểm tra:
- `A_icml` build ra 97 trang (thêm 1 trang mục lục). Conclusion vẫn ở trang 9 như bản đã commit.
- Không có `??`, số hiệu mọi label giữ nguyên, concordance đạt.
- "e.g.\ ", "neighborhood", "standard CFM network" và "none for three or more" không còn trong `main.tex`.
- MLP được định nghĩa ở lần dùng đầu tiên.

**Giới hạn:** em chỉ đồng bộ những chỗ mà hai đợt sửa đã chạm tới. Phần văn bản chỉ có ở bản mở rộng
chưa được rà lại theo panel hay writing guide.

## 8. Rút gọn phụ lục bản hội nghị (2026-12-19)

**Lý do.** Em so với 16 bài lý thuyết diffusion/flow matching ở ICML/NeurIPS (bản arXiv). Các bài đó dài
14–79 trang, trung vị khoảng 40 trang và 19 nghìn từ. Bản hội nghị của A dài 94 trang, khoảng 77 nghìn từ,
trong khi bản mở rộng 97 trang đã được nộp kèm làm supplement.

**Đã cắt khỏi `main_conf.tex`** (bản mở rộng `main.tex` vẫn giữ đủ):
- A.1: hình tổng quan và danh sách "What this means in practice".
- A.2: related work đầy đủ.
- A.4: bản đầy đủ của §7.
- F: toàn bộ giao thức số liệu, bảng thí nghiệm, certified sink test và bound sau handoff.

**Giữ nguyên:** A.3 (phát biểu của Fact A.1, Theorem A.2, Theorem 5.1, 5.2, Table 6 và các ví dụ của §5) và
B–E (chứng minh của mọi kết quả phát biểu trong thân bài).

**Tham chiếu tới phần đã cắt:**
- In bằng số của bản mở rộng kèm tiền tố S, ví dụ Table S9, Appendix SF.2.
- Macro `\extref{label}` lấy số từ khối `BEGIN-SNUMBERS`. Khối này do `scripts/checks/make_concordance_A.py`
  sinh từ `submit/aux/A_icml.aux`. `--check` và kiểm tra gói `supp_A` sẽ báo lỗi khi số lệch.
- Có 31 label đổi sang `\extref`.
- Quy ước S được giải thích ở chú thích Hình 1 (lần dùng đầu tiên) và trong "Organization of the
  appendix". Em đã thử đặt lời giải thích ở footnote và ở dòng Contributions, nhưng cả hai đều đẩy
  3 dòng sang trang 9.

**Kết quả:**
- `A_icml_conf` còn 67 trang (trước là 94). References giảm từ khoảng 100 xuống 57 mục, vì các trích dẫn
  chỉ có trong A.2 và F đã biến mất.
- Thân bài vẫn kết thúc ở trang 8, không có `??`.
- Số hiệu thân bài không đổi. Trong phụ lục, A.3 thành A.1 và ba hình/bảng của phụ lục lùi số (Figure 4→3,
  5→4, Table 8→7); bảng concordance in trong bản mở rộng đã được cập nhật.
- Kiểm tra trước khi đóng gói `supp_A` (build hiện hành và concordance) đạt.

**Cần tác giả xem:** bằng chứng số của §7 (Table S9, S20, S21…) và certified sink test (được Limitations
trích) giờ chỉ nằm trong bản mở rộng.
