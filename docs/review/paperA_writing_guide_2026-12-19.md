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
