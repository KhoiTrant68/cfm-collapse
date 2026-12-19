# Paper A (A_icml_conf) đối chiếu với Best-Paper-Writing-Skill (2026-12-20)

**Nguồn:** github.com/gulucaptain/Best-Paper-Writing-Skill, v1.2, CC BY 4.0. Đây là skill dùng để soạn bản nháp
cho bài ML/CV. Quy tắc được rút từ 60 bài best paper (CVPR/ICCV/NeurIPS), với các số liệu tham chiếu là trung
vị và khoảng p10–p90 của nhóm bài đó.

**Phạm vi đối chiếu:**
- Chỉ đối chiếu title, abstract, Intro (gồm cả Contributions và "What the answer changes") và caption của
  4 float trong thân bài. Lấy theo nhánh ICML của `paper_theory/main_conf.tex` tại `46c53b8`.
- Không đối chiếu phần Method/Experiments, vì A là bài lý thuyết, và em không đọc các file `method.md`,
  `experiments.md`.
- Các con số dưới đây do em tự đo bằng script trong scratchpad, theo định nghĩa của skill. Em không chạy
  `check_draft.py` của skill, nên có thể lệch vài đơn vị so với script đó.

## 1. Đạt

| Quy tắc | Skill | Paper A |
|---|---|---|
| Độ dài abstract | trung vị 174 từ (132–219), 6–9 câu, một đoạn | 194 từ, 6 câu, một đoạn |
| Dash trong title/abstract/intro | không có | 0. Dấu "–" chỉ có trong ô của Table 1 |
| Câu kết bằng mệnh đề phân từ ("…, making X possible") | trung vị 8% | 0 |
| Cụm từ sáo rỗng (crucial, delve, novel, extensive experiments, in order to…) | tránh | không có |
| Từ rào đón / từ nhấn | trung vị 1 / 1 | intro: 0 / 0; abstract: 1 từ nhấn ("exactly", đúng nghĩa toán học) |
| Độ dài Intro | trung vị 610 từ (430–900) | khoảng 700 từ văn xuôi, cộng khoảng 240 từ Contributions |
| Contributions | 2–4 mục, kiểm chứng được, trỏ tới mục/định lý | 3 mục, mỗi mục trỏ tới định lý |
| So sánh với công trình gần nhất sau phần phương pháp, nêu một điểm khác kiểm chứng được | có | có: Liu & Zuazua ở "What the answer changes" và §2 |
| Không mở hai đoạn trở lên bằng cùng một từ | tối đa 2 | "We" mở 2 đoạn |

## 2. Không áp dụng hoặc mâu thuẫn với quyết định đã chốt

- **"Không có câu về hạn chế hay câu rào đón trong Abstract/Intro" (hard rule).** Quy tắc này mâu thuẫn với các
  sửa R1/R4 của panel ICML 12-18. Các sửa đó cố ý thêm câu giới hạn phạm vi ("properties of the regression
  target", "our velocity networks miss them, and whether trained compositional samplers reach them is open"),
  vì reviewer đã phản đối việc đọc kết quả như dự đoán cho sampler thực. Em đề nghị giữ nguyên.
- **"Kết abstract bằng bằng chứng mạnh nhất".** Câu cuối của abstract hiện là câu giới hạn phạm vi, cũng do R1/R4.
  Vì vậy không áp dụng.
- **Thống kê hình/bảng, Figure 1 ở trang 1, cách bố trí hình kết quả.** Các quy tắc này dành cho bài CV
  thực nghiệm, không áp dụng cho A.
- **Định lý/chứng minh, độ dài phụ lục, vị trí Related work.** Skill không có quy tắc cho các mục này.

## 3. Đề xuất không tốn trang (chưa áp)

1. **Câu có dấu hai chấm quá nhiều.** Skill: dưới khoảng 1/6 số câu (nhóm bài tham chiếu: trung vị 10%, p90 23%).
   A: abstract 2/6 câu (33%), intro khoảng 7/24 câu (29%). Có thể viết lại không có dấu hai chấm, độ dài gần như
   không đổi, ở các câu sau:
   - "Practice modifies this field: training can noise…" → "In practice, training can noise the conditioning
     input, sampling adds classifier-free guidance…, and compositional generation adds…".
   - "For memorisation and generalisation theory: with positive priors, label noise … keep …" → "For memorisation
     and generalisation theory, positive priors mean that label noise … keep …".
   - "For guidance and composition, in the same limit: with positive priors a conjunction…" → "For guidance and
     composition, in the same limit and with positive priors, a conjunction…".
   - Câu hỏi nghiên cứu ("We ask a question …: which of these interventions…?") và câu định nghĩa "blend" của
     abstract nên giữ dấu hai chấm. Skill cho phép dùng dấu hai chấm cho câu luận đề.
2. **"Table 1 sets each intervention against the three regimes: …".** Skill không cho dùng "Table k" làm chủ ngữ.
   Đề xuất: "Across the three regimes of Table~1, a fixed average of two fields already blends under hard
   conditioning ($h=0$), and with shared labels…". Cách này bỏ luôn được một dấu hai chấm.
3. **Câu đầu của caption.** Skill: câu đầu là kết luận, dài 3–10 từ (trung vị 7). A:
   - Figure 1: 19 từ ("A single field and guidance send almost every source to a training atom as t→1; composition
     also reaches blends."). Có thể tách ở dấu ";" thành hai câu ngắn.
   - Figure 2: 18 từ; Table 2: 28 từ ("Learned guided label averages reproduce a blend in more than one seed only
     with the input … centred at the tie, and even then not in every seed."). Có thể mở bằng một câu ngắn như
     "Learned fields rarely reach the blend." rồi giữ phần còn lại làm câu thứ hai. Cách này có thể tốn 1 dòng,
     cần build lại để kiểm.
   - Table 1: 8 từ, đạt.
4. **Câu dài.** Skill: trung bình 20–24 từ mỗi câu. A: abstract 32, intro 29. Câu dài nhất là câu thứ hai của đoạn
   "We consider interventions…" (66 từ), có thể tách tại dấu hai chấm thành hai câu: "…and with which signs
   (Figure 1 on three atoms). Every fixed affine combination of two fields returns…, while three fields…".

## 4. Đề xuất về cấu trúc (tác giả quyết)

5. **Nói mỗi ý một lần.** Skill coi việc Contributions lặp lại đoạn kết quả là "điểm yếu hay gặp nhất" mà reviewer
   mù nêu ra. Trong A, hai kết quả chính được nói lại nhiều lần ngay trong phần mở đầu:
   - quy tắc dấu ("ba field trở lên, có field bị trừ"): abstract, đoạn "We consider…", Contribution 1, "What the
     answer changes" và Conclusion;
   - "chỉ reweight": abstract, đoạn "We consider…", Contribution 3 và "What the answer changes".

   "What the answer changes" có thể bỏ phần nhắc lại kết quả và chỉ giữ hệ quả: với lý thuyết memorisation, tỷ
   lệ copy tiến tới 1; phần giảm ở sampler thực đến từ fit, cutoff hay discretisation; mạng học được chỉ tái tạo
   blend khi có oracle input. Như vậy có thể dôi ra khoảng 3–4 dòng ở trang 2. Cần cẩn thận vì một số câu ở đây
   là sửa của panel (R4, R5).
6. **Ví dụ cụ thể ở đoạn 1–2.** Skill muốn có một ví dụ cụ thể sớm. Ví dụ cụ thể đầu tiên của A (CIFAR-10
   inpainting) nằm ở đoạn 4, còn Figure 1 (tam giác ba atom) được nhắc ở đoạn 3. Có thể dẫn Figure 1 ngay ở
   đoạn câu hỏi.
7. **Câu đầu đoạn là thông điệp.** Hầu hết các đoạn đạt. Riêng đoạn "We consider interventions…": câu đầu chỉ
   nêu phạm vi, còn thông điệp (kết quả theo số field và dấu) nằm ở câu thứ hai. Nếu làm mục 4 (tách câu 66 từ),
   có thể đảo hai câu này.

## 5. Đã áp mục 3 (2026-12-20)

Áp vào nhánh ICML/ICLR của `main_conf.tex` và cùng đoạn văn trong `main.tex`:

- Dấu hai chấm: "In practice, training can noise…", "For memorisation and generalisation theory, positive
  priors mean that label noise…", "For guidance and composition, in the same limit and with positive priors,
  a conjunction…". Tỷ lệ câu có dấu hai chấm ở intro giảm từ 8/24 xuống 3/25 (12%, cùng script đo).
- Table 1 không còn làm chủ ngữ: "In the two hard-conditioning regimes of Table~1 ($h=0$), a fixed average of
  two fields already blends, …". Câu này chỉ nói về hai chế độ hard, đúng với nội dung của nó; phần giới thiệu
  ba chế độ đã có trong caption của Table 1.
- Câu 66 từ được tách ở "(Figure~1 on three atoms). Every fixed affine combination…".
- Caption Figure 1: tách ở dấu ";" thành hai câu. Caption Table 2 (bảng trong thân bài) mở bằng
  "Learned fields rarely reach the blend." Hình cùng nội dung ở phụ lục (`fig:learned-composition`) giữ nguyên.
- Caption Figure 2 giữ nguyên: câu đầu (18 từ) là phát biểu của Theorem 1 và không có cách rút ngắn mà giữ đủ
  điều kiện.

Kiểm tra sau khi sửa: A_icml_conf 67 trang, thân bài vẫn kết thúc ở trang 8 (y≈683, như trước), 0 `??`;
A_icml 97 trang, 0 `??`; concordance và các kiểm tra trước khi đóng gói supp_A đạt; `verify_paper_numbers.py`
1729/1729 (bản hội nghị) và 1732/1732 (bản mở rộng). `supp_A.zip` đã được build lại sau các sửa này.
