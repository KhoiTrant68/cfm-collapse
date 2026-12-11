# So sánh bản ICML của paper A: nhánh `docs/readme-in-short-2026-12` và bản đang sửa ở máy

Ngày 2026-12-11. Phần so sánh được làm trên mã nguồn đã đóng gói (đã bỏ comment) của từng bản build ICML và trên chữ trong PDF. Paper được chia làm 5 phần. Mỗi phần có một agent so sánh và một agent kiểm chứng độc lập: 131 khác biệt và 14 mục bổ sung đã được đối chiếu lại; các vấn đề nêu ở mục 4 đều đã được kiểm chứng xác nhận. Tôi tự kiểm lại thêm một số điểm trên file nguồn hiện tại. Dữ liệu chi tiết nằm ở `/tmp/claude-1006/-mnt-data-khoitm8-cfm-collapse/adafa26b-958a-49df-ae3f-884bf58d5f97/scratchpad/cmp_icml/` (`wf_result.json`, `diffs_digest.txt`).

## 1. Các bản được so sánh

| Bản | Nguồn | PDF ICML | Thân bài | Bảng / Hình | Tài liệu tham khảo |
|---|---|---|---|---|---|
| **nhánh** | `docs/readme-in-short-2026-12` = `main` e858c6d, `main.tex` | 86 trang | Conclusion kết thúc ở tr. 8 | 18 / 11 | 74 |
| **713** | commit 713fc98 (HEAD của nhánh đang làm, có đợt sửa 0a97ebf sau panel 08/12), `main.tex` | 89 trang | Conclusion và AI Use cùng ở tr. 8 (còn khoảng 8 dòng trống) | 19 / 11 | 79 |
| **local** | `main.tex` ở máy (chưa commit), target `A_icml` | 92 trang | **Limitations và Conclusion tràn sang tr. 9** | 20 / 11 | 79 |
| **conf** | `main_conf.tex` ở máy (chưa track), target `A_icml_conf`, **bản định nộp** | 85 trang | Conclusion kết thúc ở dòng cuối tr. 8 (hết sạch chỗ trống) | 19 / 9 | 79 |

Cả bốn bản đều không có tham chiếu undefined và có 1 overfull box. Thư mục tài liệu tham khảo của conf và local giống hệt nhau: so với nhánh, chúng thêm 5 mục (armandpour2023reimagine, ban2024negative, koulischer2025dynamic, ramsauer2021hopfield, zheng2023guided), không bỏ mục nào, và 74 mục chung không đổi. Mục 4 (The exact reference) và AI Use Statement giống nhau ở cả bốn bản.

Trong bảng dưới, cột "Nguồn gốc" phân biệt ba loại thay đổi:
- **commit**: đã nằm trong 0a97ebf/713fc98;
- **chưa commit**: chỉ có trong các sửa đổi ở máy (713 → local), gồm đợt 10/12 (S22/S23/S25 và các phần đi kèm);
- **chỉ conf**: chỉ có trong `main_conf.tex` (rút gọn phụ lục và cắt cho vừa 8 trang).

## 2. Những gì đã thay đổi (nhánh → conf)

### Abstract, §1, §2 (tr. 1–3)
- **Phát biểu được thu hẹp và sửa cho chính xác** (phần lớn từ commit, phần còn lại chưa commit):
  - Sign rule chỉ còn áp dụng cho hệ số hằng, và đòi hỏi có field bị trừ ("some subtracted").
  - Ngưỡng hai nguyên tử được viết lại theo các điều kiện có log-odds ±2B. Contributions trên nhánh ghi "log-odds B,0,−B" (tức half log-odds).
  - "Some negative-prompt recipes qualify" chuyển thành "chỉ trên một khoảng bị chặn của s_neg", dựa trên Proposition negprompt mới.
  - Tính chính xác của ngưỡng ma trận chỉ còn khẳng định cho profile trung tâm ξ=0.
  - Kết quả spectral có thêm phần toàn cục, kèm điều kiện mặt.
  - Kết quả mạng đã huấn luyện chuyển thành "in more than one seed … not in every seed" (713 ghi "reliably").
  - Câu về luật endpoint không có nguyên tử (Prop. regular) bị bỏ khỏi abstract.
- **Table 1** được dựng lại thành 3 cột chế độ: positive priors, hard identifying, hard shared (commit). Các ô "hard shared" trích Thm hardconj-class(c) và Liu & Zuazua; phần giải thích mới cho các ô này nằm ở App. C.1 (chưa commit).
- **Đoạn chỉ có ở bản ICML** "What transfers to trained samplers" được thay bằng "What the answer changes":
  - Thêm con số cutoff hữu hạn 0.32 (ε=10⁻³, h=0.05; khớp Table 15: 0.3235; chưa commit).
  - Bỏ khỏi thân bài: dữ kiện 97% (trung bình pixel của một cặp đã là SSCD copy), câu "ratio criterion không bao giờ gắn cờ midpoint", và các cảnh báo về RK4 và label-kernel.
- **Phần §1 chuyển xuống App. A.1** có thêm dữ liệu mới của đợt 10/12 (chưa commit):
  - n_eff (2.6 tại h=4, 74.9 tại h=6);
  - near-duplicate (0.125 và 0.357; cosine > 0.94; 6/8 cặp);
  - cách gọi "memorisation test";
  - phân tích Somepalli và Jain.
  
  Câu về ratio criterion được sửa thành "copy của cả hai hoặc không của cái nào" (commit).
- **§2 / App. A.2**:
  - Thêm Zheng et al., Ban et al., Perp-Neg, dynamic negative guidance, và liên hệ với modern Hopfield (Ramsauer) (commit).
  - Chỉ conf: thu gọn các đoạn "Convergence of the flow" và "Guidance and composition", chuyển lập luận product-of-experts xuống App. A.2, rút gọn đoạn Hopfield.

### §3–§9 và các statement (tr. 3–8)
- **Commit**:
  - Bỏ Table 3 trong thân bài (trích bảng spectral), nên mọi bảng sau đó lùi số đi 1.
  - Thêm câu về hard conditioning với class label: hợp liên kết đặt khối lượng lên tie hai class với mọi w ≥ 0. Câu này được đánh dấu là kết quả địa phương.
  - Câu 0.316 về negative prompt thành đoạn "Negative prompts".
  - Thêm lập luận cho vùng dưới w_c.
  - §7 bị thu hẹp: hàng source/saddle chỉ "agree without testing"; độ chính xác theo seed được ghi rõ.
  - Limitations thêm sampler ngẫu nhiên và cutoff hữu hạn; Conclusion và Impact viết lại.
- **Chưa commit**:
  - Table 2 thêm 5 hàng: B=2 tại 2w_c; B=3 tại 2w_c và 5w_c; tâm tam giác tại 5w_c và 10w_c. Tiêu đề chuyển thành "in more than one seed … not in every seed". Mọi ô khớp Table 18/19.
  - Phác thảo chứng minh tại w_c: F_w ≥ κ·min{ζ³,1} cộng với ước lượng nón. Agent đã tự kiểm lại công thức F_w tại w_c.
  - Negative prompt: điều kiện 1−s+s_neg > 0 và Proposition negprompt (một khoảng bị chặn).
  - §7 thêm các artefact của velocity MLP (0.048 tại B=3, w=0; 0.70 và 0.79 trên tam giác), memorisation test 1/3, đối chứng exact-RK4 và step doubling, baseline ảnh test (0.002).
  - Phạm vi schedule ở Limitations được vẽ lại; Impact thêm phần replication/exposure.
- **Chỉ conf** (để vừa 8 trang):
  - Bỏ phép so sánh với spurious attractor, nhận xét null-set/siêu phẳng, câu tóm tắt §5.2, một số chi tiết negative prompt, các cảnh báo CIFAR/SSCD, và các con số cutoff (thay bằng con trỏ).
  - Thu nhỏ Fig. 1 còn 0.94\textwidth và Fig. 2 còn 0.86\textwidth; gộp hai hàng edge-midpoint của Table 2.
  - Chuyển lưới d=8/32 sang supplementary.

### Phụ lục
- **App. A**:
  - Conf đổi tên thành "Additional discussion, known results and figures".
  - Không còn đặt khung Template đầy đủ (S1)/(S2), nên chỉ còn khung rút gọn trong thân bài.
  - Bỏ hai hình: sơ đồ cơ chế tie và giản đồ pha w–B. Vì vậy Hình 4–9 của conf ứng với Hình 6–11 của nhánh và local.
  - Thu gọn A.4.
- **App. B–E (chứng minh)**:
  - Giữa nhánh và 713 không có khác biệt nào.
  - Chưa commit: C.1 thêm đoạn về hard conditioning với class label (Liu & Zuazua); dòng "This paper" của bảng so sánh thành "bounded nonnegative guidance"; Prop. twoatom(b) thêm chữ "or" để hết mơ hồ.
  - Chỉ conf:
    - Prop. negprompt chuyển lên thành Prop. C.8, có chứng minh đầy đủ. Agent đã kiểm lại đại số.
    - Lemma handoff-profile thành Lemma C.9, nên C.8–C.13 cũ lùi thành C.10–C.15.
    - Rút gọn kiểm tra số ở B.3, chứng minh Prop. C.5, đạo hàm định luật gần ngưỡng ở C.6, và đoạn Azangulov/Cao ở C.1.
- **App. F**:
  - Commit: thêm Table 14 (negative prompt), Table 15 (cutoff hữu hạn), Table 19 (theo seed).
  - Chưa commit: các đoạn non-member controls, exact field ở cùng cutoff, near-duplicate pair, chi tiết RK4.
  - Chỉ conf: bỏ toàn bộ phần lý thuyết sau handoff (Lemma logit-dynamics, handoff-prior, handoff-odds, Prop. handoff, Cor. handoff, Prop. retention, phần Checks), Lemma sym-equilibrium, Prop. certsink, đoạn sweep ngưỡng SSCD, chi tiết orientation, và lưới d=8/32. Conf trỏ sang "extended version" bằng các số viết cứng (`\SUPPTRAP` = F.4, `\SUPPENVELOPE` = F.10/F.11, `\SUPPRETAIN` = F.12, `\SUPPHANDOFFLEMMAS` = F.6/F.8/F.9). Hiện các số này khớp với PDF `A_icml`.

## 3. Bảng đối chiếu số hiệu (conf → nhánh/local)

| conf | nhánh | local |
|---|---|---|
| Prop. C.8 (negative prompts) | không có | Prop. F.1 |
| Lemma C.9 (handoff profile) | Lemma F.6 | Lemma F.7 |
| Lemma C.10–C.12, Thm C.13–C.14, Cor. C.15 | C.8–C.10, C.11–C.12, C.13 | như nhánh |
| Hình 4–9 | Hình 6–11 | Hình 6–11 |
| Bảng sau Table 2 | lùi 1 số (Table 3 trong thân bài đã bị bỏ) | như conf, cộng thêm Table 20 (d=8/32) |

Đoạn "Numbering of the submitted paper" của local liệt kê đúng 17 nhãn có số hiệu khác giữa hai bản. Cả 17 ánh xạ đều đúng (đã kiểm với file `.aux`).

## 4. Vấn đề phát hiện (đã kiểm chứng)

### Mức cao / trung bình
1. **Thân bài `A_icml` (local, từ `main.tex`) tràn sang trang 9.** 5 dòng cuối của §7 và toàn bộ §8–§9 nằm ở tr. 9.
   - Bản 713 vẫn vừa 8 trang. Phần dài thêm đến từ các sửa đổi chưa commit: đoạn "Learned fields" +17 dòng, Table 2 khoảng +4 dòng toàn bề rộng, phác thảo w_c +4, Negative prompts +2, Limitations +4, Conclusion +1, và §1–§2 đẩy §3 xuống khoảng 16 dòng.
   - Bản conf (bản nộp) vẫn vừa, nhưng không còn dòng trống nào.
   - PDF `A_icml` này chính là "extended version" trong `supp_A` (giống hệt từng byte). Bản mở rộng nằm trong supplementary nên không bị giới hạn trang. Tuy vậy, cần quyết định có chấp nhận việc nó dùng layout ICML với thân bài 9 trang hay không.
2. **Conf, §7 và numA: đặt 0.170 cạnh 0.002 mà không có cảnh báo.** Conf nêu "0.170 mẫu off-support gần trung bình cặp hơn, so với 0.002 ảnh held-out", nhưng không kèm câu "điều này không cho thấy ảnh ghép từ hai bản ghi". Câu đó chỉ còn ở App. F.1. Bản nhánh ít nhất còn câu "whether these samples leak … is not assessed"; conf không còn câu nào tương đương. Đây là mục 10 trong danh sách chờ tác giả kiểm tra.
3. **Conf, App. A.2 "Convergence of the flow".** Câu rút gọn bỏ "for two positive priors on a common finite support" và "for almost every initial point". Vì vậy câu đọc như thể endpoint luôn là nguyên tử với guidance tất định ở w ≥ 0 cố định, mâu thuẫn với Table 1 của chính conf (hard shared labels: có thể là tie, khối lượng tại tie còn mở). Phần tóm tắt Azangulov et al. cũng mất chữ "uniformly" và phần bối cảnh.

### Mức thấp: nội dung
4. **Conf, numA.** Kết luận "reflect the networks' fit, not truncation or discretisation" bị mở rộng sang cả copy share SSCD của lần tích phân thứ hai. Nhưng step doubling chỉ được kiểm cho tỉ lệ off-support. Local chỉ nói về "these fractions".
5. **Conf mất câu cảnh báo** "combinations of two images with unequal weights fall in the hull column and were not tested separately". Câu này có ở nhánh, 713 và local.
6. **Chú thích Hình learned-composition (cả bốn bản).** Câu "The velocity model (c) follows the diagonal in most seeds" và tiêu đề "Only networks given the rescaled input … recover the exact midpoint probability" chưa được cập nhật. Chúng lệch với phần chữ đã sửa ("only in some seeds") và với Table 2: data predictor không có oracle blend ở một seed tại B=1, 2w_c.
7. **Tham chiếu cũ ở §6 (conf và local).** Câu "the atom-versus-blend dichotomy does not survive regular approximation (Section 1)" trỏ về §1, nhưng câu tương ứng ở §1 đã bị bỏ khỏi bản ICML trong đợt chưa commit.
8. **Abstract lệch với Contributions.** Abstract ghi "some subtracted … some subtracted field", còn Contributions mục 1 vẫn ghi "one of them subtracted; … the subtracted field". Abstract dùng "nondegenerate profile", còn Contributions mục 2 dùng "hyperbolic".
9. **Phạm vi schedule ở Limitations** (agent đánh giá là chưa chắc chắn). Câu viết lại hàm ý rằng schedule có w(t) ≤ −1 gần t=1 cũng được phủ, nhưng phép hoán đổi p↔q cho trường hợp w phụ thuộc thời gian chưa được viết ra. Các bước còn lại đã có trong bài. **Cần tác giả xem.**

### Mức thấp: chỉ ở conf, do rút gọn phụ lục
10. App. A.3: câu trước Table 5 bình luận "lim inf Θ > 0" của (S2), nhưng khung template ICML không có điều kiện này (nó nằm trong khung Template đầy đủ mà conf không đặt).
11. App. A.2, đoạn Hopfield: câu "here that temperature grows without bound" sai, vì đại lượng tăng là inverse temperature t/ε². Câu "There, metastable states …" dùng làm đối chiếu cũng đã bị bỏ.
12. App. F.2, Negative prompts: dùng G, g_s, Q_s mà không định nghĩa tại chỗ (định nghĩa nằm ở C.8, cách khoảng 10 trang). Thân bài trích khoảng (3.41, 6.06) tại s=0.91 kèm "Proposition C.8", nhưng con số này chỉ có trong Table 14 (App. F.2).
13. App. F.2, certified sink:
    - Câu "a ball on which Γ<0 is forward invariant" bỏ mất điều kiện ε²/t² < λ₁ của Prop. certsink.
    - M(0)=0 chỉ còn được biện minh bằng "by symmetry", trong khi checklist ghi rằng mọi lemma đều được chứng minh đầy đủ.
    - Các cận đã certify không bị ảnh hưởng.
14. App. B.3: kiểm tra số của hard conjunction chỉ nói kiểm cái gì, không nói kết quả (sai số 2.6e-4, hệ số 0.2501, số endpoint 25/56).
15. App. C.5: chứng minh Prop. C.5 mất hai lý do: tính duy nhất cần X_t có mật độ dương, và tính độc lập của X_0 với (I, Ỹ).
16. App. C.9 Setting: ω được dùng trước khi Lemma C.9 định nghĩa nó.
17. App. F.2, stress test: câu tóm tắt ghi "ejects" các quỹ đạo, trong khi thực tế là scheme "miss the tie" (đúng như cách thân bài viết). Conf cũng bỏ ngoại lệ tọa độ blow-up (0.049 tại 1.1w_c).
18. App. F.2, near-duplicate: câu "at the 95% and 99% quantiles of Appendix F.1" nhắc tới ngưỡng 95% (0.503), nhưng F.1 của conf không còn nêu con số này vì đoạn "The copy threshold" đã bị bỏ.
19. App. F.1: conf bỏ cảnh báo rằng ở quantile 99.9% (0.874) chỉ 0.80–0.83 bản copy on-support vượt ngưỡng. Thân bài vẫn nói "most off-support samples remain SSCD copies" ở hai chỗ mà không giới hạn ngưỡng.
20. Dữ kiện 97% (trung bình pixel của một cặp là copy của endpoint gần hơn) biến mất hoàn toàn khỏi conf; local vẫn giữ ở phụ lục.
21. Các macro `\SUPP*` viết cứng số hiệu. Hiện chúng đúng, nhưng sẽ sai lặng lẽ nếu App. F của bản mở rộng bị đánh số lại.

## 5. Ghi chú
- Các phát hiện bị bác khi kiểm chứng không được liệt kê. Ví dụ: "Hopfield networks have stable mixed-pattern states" vẫn đúng; lập luận phủ "opposite guidance before t0" vẫn hợp lệ.
- Phần lớn thay đổi về nội dung toán học (sign rule, ngưỡng, negative prompt, spectral) đến từ commit 0a97ebf hoặc từ đợt chưa commit. Phần chỉ có ở conf chủ yếu là rút gọn, và các vấn đề 3, 10–21 đều phát sinh từ việc rút gọn đó.

## 6. Đã sửa (2026-12-11)

Đã sửa mọi mục ở phần 4, trừ mục 9 (cần tác giả). Nguyên tắc: những chỗ conf bỏ đi khi rút gọn đều được khôi phục bằng nguyên văn câu của tác giả trong `main.tex`; không thêm lập luận toán học mới. Một vòng agent đề xuất bản sửa, một vòng agent khác kiểm chứng độc lập từng bản sửa. Sau khi áp dụng có thêm một vòng kiểm chứng: 4 agent xem lại phần đưa vào `\ificml`, thân bài conf, code và toàn bộ danh sách.

**Mục 1: thân bài của bản mở rộng.**
- 14 chỗ rút gọn thân bài của conf được đưa vào `main.tex` dưới `\ificml … \else <câu cũ> \fi`.
- Kết quả: thân bài `A_icml` (cũng là `supp_A/extended_version.pdf`) kết thúc ở tr. 8. Chữ trên tr. 1–8 giống hệt bản nộp, chỉ khác số hiệu phụ lục, và các số này đã có trong đoạn "Numbering of the submitted paper".
- TMLR, arXiv và ICLR không đổi: chữ trong PDF của `A_iclr` khớp với bản build trước khi đưa vào.
- Những câu không còn trong thân bài ICML của bản mở rộng vẫn có trong TMLR/arXiv; chi tiết về learned fields nằm ở App. A (numA). Đó là: câu gu2023, so sánh với spurious attractor, nhận xét null-set/siêu phẳng, câu "three fields can", chi tiết về các cặp CIFAR, và các con số cutoff trong Limitations.

**Thân bài conf (vẫn đúng 8 trang).**
- Mục 2: §7 thêm "this does not show composites of two records".
- Để bù chỗ, phần "(probability below e^{-10^8})" được chuyển khỏi thân bài; con số này vẫn có ở App. F.1. Câu "integrated by RK4" thành "(RK4, same sources)".
- Mục 7: §6 trỏ tới "the dichotomy of Section 5".
- Mục 8: Contributions dùng "some subtracted … some subtracted field" và "nondegenerate"; ở định nghĩa trong §5, "hyperbolic" được ghi kèm "(nondegenerate)".
- Mục 12: khoảng (3.41, 6.06) trỏ tới Table 14.

**Phụ lục conf.**
- Mục 3: khôi phục đoạn Convergence ở A.2.
- Mục 4, 5: khôi phục đoạn numA, gồm phạm vi của step doubling, câu "unequal weights" và đoạn SSCD có cảnh báo về ảnh ghép.
- Mục 10: câu trước Table 5 nêu đúng điều kiện (S2) đã in.
- Mục 11: "inverse temperature" và câu đối chiếu "There, metastable states…".
- Mục 12: F.2 trỏ tới định nghĩa của G, g_s, Q_s.
- Mục 13:
  - khôi phục Lemma sym-equilibrium kèm chứng minh (nay là Lemma F.1 của conf);
  - phát biểu forward invariance có điều kiện ε²/t² < λ₁ và trỏ tới \SUPPTRAP;
  - sửa dòng roadmap.
- Mục 14: kết quả kiểm tra số ở B.3.
- Mục 15: hai lý do trong chứng minh Prop. C.5.
- Mục 16: ω được định nghĩa trước khi dùng.
- Mục 17: đoạn stress test, gồm ngoại lệ 0.049.
- Mục 18: ngưỡng 95% (0.503).
- Mục 19: cảnh báo về quantile 99.9%; "remain SSCD copies" thêm "at cosine 0.5".
- Mục 20: dữ kiện 97%.

**Cả hai file.**
- Mục 6: chú thích hình learned-composition viết lại từ chính các câu trong bài.
- Tiêu đề panel trong hình đổi thành nhãn trung tính ("plain input", "rescaled input"). Hình được vẽ lại bằng `scripts/figures/make_learned_composition_figure.py`; số liệu in ra không đổi.

**Mục 21.**
- `submit/build.py` (bước `supp_A`) gọi `make_concordance_A.check_packages`. Hàm này đối chiếu các số `\SUPP*` mà gói conf in ra, và đoạn concordance mà gói mở rộng in ra, với `.aux` của chính các bản build đó. Cặp ICML luôn được kiểm; cặp ICLR được kiểm khi đã build.
- Script bỏ qua `\ref` nằm trong comment, để bước ghi và bước kiểm thấy cùng một tập.

**Lỗi phát hiện thêm trong lúc sửa (cả hai file).**
- Kiểm tra hard-conjunction ghi "LSODA", nhưng script dùng Radau.
- Câu "neither do most exact pixel copies" mâu thuẫn với con số đi kèm (vẫn có 0.79–0.83 vượt ngưỡng). Đã sửa thành "exact pixel copies begin to fail as well".
- 0.80 sửa thành 0.79 vì `summary.json` cho 0.7949.

**Cần tác giả xem.**
- Mục 9.
- Các câu chữ mới ở trên: "begin to fail as well", "(nondegenerate)", câu (S2) ở A.3, dòng roadmap của certbasin, chú thích hình.
- Câu ở App. F "reliable across seeds at B=1,2 and on the triangle": không sai, nhưng chưa nhắc seed 0 của tam giác tại 5w_c và các seed 1, 4 tại B=3 ngay trên w_c.
