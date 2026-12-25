# Danh sách cần tác giả kiểm: ghi chú sinh viên (notes_student), bản 15/12/2026

Ghi chú (`notes_student/main.tex`, 245 trang) trình bày lại bài A (`paper_theory/main.tex`) và bài B
(`paper_mechanism/main.tex`). Các định lý và chứng minh là của tác giả; ghi chú chỉ diễn giải và khai triển.
Mọi nội dung không có trong bài đều nằm trong hộp màu cam "Giải thích thêm (không có trong bài)". Danh sách
các hộp đó theo từng chương nằm ở phần 2; tác giả cần duyệt trước khi phát cho sinh viên.

Trong lúc viết, người soạn đã đọc kỹ từng bước của hai bài. Phần 1 ghi những chỗ **trong bài** đáng xem lại.
Ghi chú KHÔNG sửa bài.

## 1. Chỗ trong bài nên xem (ưu tiên trước)

Đã đối chiếu, nhiều khả năng cần sửa câu chữ:
- **Bài A ~3076–3079 (sau thm:hardconj-class):** câu "at each w∈{0,0.5,2} ... the second ends 25 at 0.8 and 56 at 4"
  sai phạm vi. `scripts/theory/paperA_hard_conjunction_check.py` dòng 192–193 chỉ chạy ví dụ thứ hai tại w=0.5;
  điểm 0.8 = v_J = 1−0.4w cũng chỉ đúng tại w=0.5. Tái lập tại w=0: 26 nguồn về 1.0, 55 về 4; tại w=2: 24 nguồn về
  0.7 (điểm hòa của 0 và 1.4), 57 về 4. Đề xuất: "...the first ends ... at each w∈{0,0.5,2}, and the second, at
  w=1/2, ends 25 at 0.8 and 56 at 4".
- **Bài A 5172:** "For B≠0, m≠0 and D≻0" trong bước đơn hình của chứng minh thm:spectral(d); tham số ở đó là κ, nên
  phải là "κ≠0".
- **Bài A 5873:** s.d. mẫu 0.012 và 0.008 so với s.d. quần thể 0.010 và 0.006. Với n=3, hệ số √(3/2), nên 0.006
  cho 0.0073 → 0.007; chỉ ra 0.008 nếu s.d. quần thể gốc ≥ 0.00653. Nên kiểm lại giá trị gốc.
- **Bài B ~3530:** "about 78%" không kèm công thức; khớp 0.121²/(0.064²+0.121²). Nên ghi công thức.

Các điểm còn lại (chứng minh viết quá gọn, ký hiệu trùng, số làm tròn) liệt kê theo chương ở phần 2. Không có
điểm nào là lỗi toán.

## 2. Theo chương

## Chương 00 (bối cảnh), khoảng 17 trang

Các hộp "Giải thích thêm":
1. Bối cảnh diffusion/EDM: denoiser, 18 mức nhiễu (con số lấy từ bài B).
2. Monte Carlo: mất mát của v* ≈ 1.02, so với E|U|²=2, khớp E[(1−m²)/ε²] (đã kiểm số: 4·10⁶ mẫu, 3 seed).
3. Vì sao các hệ số có tổng bằng 1; khi có hệ số âm, điểm đích có thể nằm ngoài bao lồi.
4. Trực giác cho ngưỡng qua dấu của F_w'(0)=2(1−w sinh²B)/(1+cosh2B).
Hình quỹ đạo do người soạn tính bằng ODE solver, có ghi trong chú thích. Các số trong ví dụ và bài tập đã kiểm bằng Python.

Điểm cần tác giả xem trong bài:
- Bài B, ngưỡng cho ảnh unseen: abstract (~dòng 186) viết "σ≈0.14 to 0.23", intro (~247–250) viết s≈0.15 (mô hình 500 ảnh) và s≈0.23 (mô hình 2000 ảnh). Đã đối chiếu: tab ở dòng 1230 cho mô hình 500 ảnh thứ hai mức 0.14, nên abstract gộp cả hai mô hình 500 ảnh. Không phải lỗi.
- Ghi chú viết lại Bước 1 của chứng minh thm:endpoint cho trường hợp không điều kiện (p đều). Bài A chỉ ghi "as in the proof of Theorem thm:endpoint" ở prop:uncond. Không mâu thuẫn.

## Chương 01 (bài A: trường chính xác, ba bổ đề, điều kiện cứng, nhiễu nhãn, nhiễu điểm cuối), khoảng 21 trang

Các hộp "Giải thích thêm" (số liệu tính bằng numpy/scipy):
1. Vì sao phải cố định phiên bản liên tục của cực tiểu (lời giải thích).
2. Điều kiện cứng trong thời gian τ: x−a_i=e^{-τ}(x_0−a_i).
3. Ví dụ 1.7 (nguyên tử −1, 0, 2; x=0.5, t=0.5): q=(0.1004, 0.4498, 0.4498), kiểm bằng hai công thức.
4. Ý tưởng đối ngẫu ở Bước 4 của lem:wellposed.
5. Var(U|x)≈5.043 cho ví dụ không điều kiện.
6. thm:endpoint(a) chỉ nói về luật điểm cuối, không nói từng quỹ đạo.
7. Các bất đẳng thức nhỏ ở Bước 4 của thm:endpoint(c).
8. Sàn W_2: 1/12 cho hai nguyên tử, 1/(12N²) cho N nguyên tử cách đều.
9. Mục 1.7: p^{(0.5)}(0.8)=(0.2211, 0.7342, 0.0446); Monte Carlo 4000 điểm cho (0.2278, 0.7280, 0.04425); ba hình đều do người soạn tính.
10. Lưu vực 1 chiều là các khoảng với ngưỡng phân vị Gauss z_1≈−0.768, z_2≈1.699 (chỉ kiểm số; dựa trên giả định mọi quỹ đạo về một nguyên tử).
11. Ba kiểm tra cho nhiễu điểm cuối: ρ=0 cho lại trường cũ; v*(x,1,y)=x; với ρ=0.3, phương sai 0.4723 so với Monte Carlo 0.4713.

Điểm cần tác giả xem trong bài A (paper_theory/main.tex):
- 2670 (lem:wellposed, Bước 3): tiêu đề bước nói "narrowly continuous" nhưng bài không chứng minh; ghi chú bổ sung một câu bằng hội tụ trội.
- ~2690 (Bước 4): "ψ is C^1" ngầm dựa vào sự phụ thuộc trơn của flow vào dữ kiện đầu; việc mở rộng dạng yếu sang hàm thử phụ thuộc thời gian chỉ trích AGS Ch. 8.
- ~5730 (prop:tgtnoise): mệnh đề giả thiết h>0 nhưng chứng minh có vẻ không cần.

## Chương 02 (bài A: khuôn hai bước, hỗn hợp dương, dẫn hướng, so sánh với các định lý hội tụ), khoảng 30 trang

Các hộp "Giải thích thêm":
1. Tập ứng viên của tam giác nhọn và tam giác tù, có hình (đã kiểm số).
2. Hỗn hợp trường khác trường của prior hỗn hợp, ví dụ 1 chiều: P(a₁)≈0.723 so với 0.700; ngưỡng −0.5927 và −0.5244 (Radau).
3. Chỗ (S2) hỏng khi prior không dương (p=e_i làm κ_δ mất).
4. Hình siêu phẳng: quỹ đạo từ ±0.05 tách gần t≈0.5; tích phân số từ x₀=0 trôi khỏi x_t=t ở t≈0.85; Θ=|ν|² sech².
5. Vì sao lem:signedconv cần p_min>0: |α̇|/α→2, không khả tích.
6. Dẫn hướng 1 chiều: ngưỡng và P(a₁) cho w=0, 1, 2, 4 (0.700/0.846/0.926/0.984); kiểm eq:guided-hard-rate với nguyên tử {−1, 1, 3}, w=3.
Hai hình quỹ đạo (siêu phẳng, dẫn hướng w=2) do người soạn vẽ.
Phần apx:comparison (đổi biến sang ODE nhiệt, Tweedie, VP, CFG) được khai triển đầy đủ hơn bài.

Điểm cần tác giả xem trong bài A (paper_theory/main.tex), đều không phải lỗi:
- 3240–3300 (apx:comparison): đồng nhất thức ∂_s H+∇·(Hb)=… "dùng phương trình nhiệt", không khai triển; ghi chú khai triển và thấy đúng. Bước "μ^w ≤ M^{w₊} μ^q" ngầm dùng exp(…)≤1 khi w₊≥1.
- 3998–4003 (Bước 3 của lem:signedconv): sửa c_k trên tập điểm gián đoạn không đổi quỹ đạo Carathéodory; bài không nói lý do (tập thời gian độ đo 0).
- 3720–3735 (Bước 6 của thm:posmix): ngầm cần K_{r₀/2}≠∅ (hiển nhiên).
- 1146–1150: ví dụ siêu phẳng "passes through the source mean" được mô phỏng xác nhận với a₁=2, a₂=0 (điểm ngoại lệ là x₀=0).
- Template (~1010) và lem:volume: giả thiết |m̄|≤M̄ nằm ở câu mở đầu của khung; nhất quán.

## Chương 03 (bài A: ghép hai can thiệp, tiêu chí phổ, điểm hòa hai nguyên tử), khoảng 31 trang
Chứng minh prop:twoatom và ví dụ "opposing" để ở chương 04, không lặp lại ở đây.

Các hộp "Giải thích thêm" (script ở scratchpad/ch03/):
1. Định luật phương sai toàn phần giải thích F_w'(0)=1−(1+w)tanh²B.
2. Bề rộng "hành lang" |x|~ε² tới điểm trộn (bình luận).
3. Trường hợp w=w_c: lực đẩy chỉ còn bậc ba, β³ đủ bù (bình luận).
4. Kiểm P₀ cho B=1,2,3 và w/w_c=1.1, 2, 10: khớp mọi ô của tab:composition (ví dụ 0.4059 so với 0.406).
5. Nghiệm Bernoulli và tỉ số với luật gần ngưỡng tại g=0.1 và 0.01 (0.9753, 0.9975), khớp tab:threshold-scaling.
6. Ví dụ ℝ² mới: a₁=(1.5,1), a₂=(−0.5,−1); lưu vực là dải |⟨x₀,e⟩|<0.5329 (tích phân flow 2D xác nhận).
7. Ý tưởng Lyapunov–Perron trong một dòng.
8. Vì sao cần điều kiện về mặt: ví dụ tam giác vuông với z là trung điểm cạnh huyền (ví dụ của người soạn).
9. Lỗi đánh máy κ/B (xem bên dưới).
10. Làm rõ Bước 1 trong lập luận tính tổng quát.
11. Tâm tam giác tại 2w_c: ba yên ngựa |ξ|≈0.950, ba nguồn |ξ|≈1.496; w_c=1.160 và các trΓ khớp bảng.
12. Hình chữ nhật: Γ(0)=diag(−0.687, 0.115) tại w=1, diag(−3.661, −0.056) tại w=5; hai vết khớp bảng. Nửa cạnh υ=(2,1) lấy từ scripts/theory/spectral_criterion_check.py, không có trong văn bản bài.

Điểm cần tác giả xem trong bài A (paper_theory/main.tex):
- **5172, lỗi đánh máy (đã đối chiếu):** "For B≠0, m≠0 and D≻0" trong bước đơn hình; tham số ở đó là κ, nên phải là "κ≠0".
- 4891 (Lyapunov–Perron): cận điểm bất động |s₀|+|η₀|+2C_N K₀δϱ không có hệ số C_N cho các số hạng thuần nhất, trong khi phần Lipschitz (~4920) chặn chính các số hạng này bằng C_N·max. Vô hại, nhưng nên thống nhất.
- 1514 (chỉ có trong bản ICLR): "elsewhere the w_c of (d) is sufficient for that, not exact" khó hiểu, vì Bước 2 của chứng minh (d) cho tương đương Γ_w(ξ⋆)≺0 ⇔ w>w_c. Có lẽ câu này nói về xác suất dương của z; ghi chú bỏ câu này.
- 4381 (Bước 9 phần (b)): "By Step 8, there is τ₂…" thực ra dùng cận dưới x ≥ x(τ₀)e^{−(τ−τ₀)} cùng b₀e^τ→0. Viết quá gọn.

## Chương 04 (bài A: ghép điều kiện, phép hội, negative prompt, điều kiện cứng, w=w_c), khoảng 27 trang

Các hộp "Giải thích thêm" (số đã kiểm bằng Python, trừ hộp 2 chỉ kiểm đại số; script ở scratchpad/ch04/chk1–5.py):
1. w_c so với 4e^{-2B} tại B=1,2,3, kèm sai số tương đối.
2. Ví dụ "opposing": sympy xác nhận tử số bằng 10P(x); kèm diễn giải heuristic.
3. Ví dụ mới: ba trường tại B=3,2,1 với hệ số (1,−1,1) có profile hút tại ζ=−2, F'=2sech²1−1≈−0.160 (là phép hội B=1, w=1 tịnh tiến đi 2).
4. Dòng đơn hình trong bảng: ngưỡng N/(2tanh²(κ/2))−1; tỉ số 1.3678 khớp 1.368.
5. Negative prompt: sympy xác nhận Q_s và G=g_s; tái tạo mọi ô của tab:negprompt; ba ngưỡng 0.5255, 0.5905, 0.5047; thang bằng nhau tại (3,2) cho khoảng ≈(1.067, 5.695). Số 0.316 chưa kiểm lại.
6. Tái lập phép hội cứng bằng Radau tới τ=12.
7. Kiểm lem:wc-mono bằng số tại B∈{0.3, 1, 2.5}.

Điểm cần tác giả xem trong bài A (paper_theory/main.tex):
- **~3067–3071 (sau thm:hardconj-class), có thể sai câu chữ:** câu "at each w∈{0,0.5,2} ... and the second ends 25 at 0.8 and 56 at 4" chỉ đúng tại w=1/2. Khi tái lập: w=0 cho 26 nguồn về 1.0 và 55 về 4; w=2 cho 24 nguồn về 0.7 (điểm hòa của 0 và 1.4, vì v_J=0.2 rơi ra ngoài ô Voronoi của 1.4) và 57 về 4. Ví dụ thứ nhất khớp ở cả ba giá trị w. Đề xuất: "the second, at w=1/2, ends ...". Đã đối chiếu: scripts/theory/paperA_hard_conjunction_check.py dòng 192–193 chỉ chạy ví dụ thứ hai tại w=0.5 (ví dụ thứ nhất chạy tại 0, 0.5, 2). Như vậy câu trong bài mô tả sai phạm vi của lần chạy.
- ~5296–5305 (lem:wc-pin, Setup): cận μ_k ≤ Ne^Λ e^{−βδ_min/8} dựa vào Bước 3 của thm:spectral, mà bước đó chỉ cho o(β) định tính; τ_x phụ thuộc quỹ đạo như bài ghi. Không phải lỗi.
- ~1757 và ~6375: (1.07, 5.70) là giá trị làm tròn; ô s=10, cặp (3,1/2) in 1410, giá trị thật 1413.8. Vẫn nhất quán khi làm tròn ba chữ số.

## Chương 05 (bài A: trường học được, giới hạn, kết luận), khoảng 14 trang

Các hộp "Giải thích thêm":
1. Chứng minh ngắn của Grönwall với nhân khả tích (lập luận chuẩn).
2. Ví dụ v_δ=(a-x)/(ε+δ): ánh xạ điểm cuối là phép co tỉ số e^{-Λ}, nên cận ở Bước 2 là chặt. Khối lượng trong bán kính 0.05: 0.418 khi δ=0.1, >0.999999 khi δ=0.01 (đã kiểm số).
3. Đổi thời gian s=-log ε để giải thích ngưỡng g'(z)=1 (heuristic).
4. Kiểm từng chi tiết của phản ví dụ χ, và của ví dụ m = g − ε·tanh(tx/ε²) (giải tích, đã kiểm số).
5. g_w có hữu hạn điểm bất động. Ví dụ B=1: w_c=0.7241; tại w=2w_c, điểm bất động 0.8488 (đẩy) và 2.0934 (hút); lưu vực trung điểm 0.604, so với 0.406 của trường chính xác (đã kiểm số).
6. Độ dốc ε^{-2}: F_w'(0)=-1/cosh²1≈-0.420, nên ∂_x x̂_1≈-4.2e5 tại ε=1e-3 (đã kiểm số).
7. Kiểm một ô của tab:finite-cutoff: 2Φ(0.4)-1=0.3108, khớp bảng.
Hình g_w do người soạn vẽ, có ghi rõ trong chú thích.

Điểm cần tác giả xem trong bài (agent không thấy lỗi toán):
- paper_theory/main.tex ~5695–5698 (predictor with the exact threshold): bài không kiểm g_w có hữu hạn điểm bất động, trong khi (b) của prop:regular cần điều này. Điều này đúng vì g_w giải tích và bị chặn.
- Cùng đoạn: "tại w=w_c trung điểm cũng đẩy" nằm ngoài (b) vì g'=1; lập luận dựa trên khai triển bậc ba 5/3 x^3, chỉ chặt cho bộ dự đoán không phụ thuộc thời gian. Bài có ghi điều kiện, nhưng có thể nói rõ (b) không áp dụng ở đây.
- ~5684–5690 (phản ví dụ cho (b)): cần 0≤χ≤1 thì tính liên tục tại (0,1) mới hiển nhiên; bài không ghi.

## Chương 06 (bài A: bằng chứng số), khoảng 28 trang

Phần handoff (4 bổ đề, prop:handoff, cor:handoff, prop:retention) chỉ phát biểu cô đọng kèm ý chính, không chép chứng minh đầy đủ. lem:sym-equilibrium, lem:gamma-lip, prop:certsink, prop:certbasin, prop:negprompt có chứng minh đầy đủ.

Các hộp "Giải thích thêm":
1. Khoảng Wilson [0.668, 0.757], [0.717, 0.785] và khoảng t [0.22, 0.51]; số đếm k do người soạn suy từ tỉ lệ (đã kiểm số).
2. Chặn Chernoff cho χ²_3072 (số mũ ≈ −1.62e8) và bước bất đẳng thức tam giác.
3. Vì sao quan tâm đỉnh bao lồi của các nhãn (truy vấn y=y^i+su cho p_i→1); động cơ do người soạn thêm.
4. Kiểm phép đổi biến Bernoulli trong luật gần ngưỡng (đại số).
5. Heuristic x⋆: sai lệch lớn nhất 1.35%; cột "tỉ lệ" bằng 2Φ(x⋆)−1.
6. Tính lại cột tr Γ của tam giác và simplex (đỉnh Helmert): khớp.
7. Chặn chứng nhận simplex 1.2579e−39, 1.4469e−29, 2.0247e−25 khớp bài, nhưng tính bằng dấu phẩy động, không phải số học khoảng. Quả cầu giải tích cho tam giác ra 7.7e−8, nhỏ hơn 7.415e−6 của bài (đúng như bài nói lưới ô cho ρ lớn hơn).
8. prop:negprompt: kiểm u'v−uv'=Q_s bằng sympy, −H/Δ=g_s, ba ngưỡng 0.525/0.591/0.505 và các ô s∈{0.91, 1, 2, 10}: khớp.
9. Bảng ghi nhớ ba câu hỏi cho người đọc.
Chi tiết "β tăng, 1+ε/t giảm" trong lời giải thích quy tắc dừng do người soạn thêm.

Điểm cần tác giả xem trong bài A (paper_theory/main.tex):
- 5873: s.d. mẫu 0.012 và 0.008 so với s.d. quần thể 0.010 và 0.006. Với n=3, hệ số √(3/2)≈1.22, nên 0.006 cho 0.0073 → 0.007 chứ không phải 0.008 (chỉ đúng nếu s.d. quần thể gốc ≥ 0.00653). Nên kiểm.
- 6175 (quy tắc dừng) và alg:stiff: "each forward invariant" không nêu lý do (β tăng, 1+ε/t giảm theo τ). Nên thêm một câu.
- 5964–5976 ("exact field at the same cutoff"): "r<g/4 thì đạt ratio test" và "|Z|>1.8e4" ngầm dùng |Z−a_i| ≤ |Z|+|a_i|.

## Chương 07 (bài B: thiết lập, swap, chuyển giao điểm cuối), khoảng 20 trang

Các hộp "Giải thích thêm" (đều đã kiểm số):
1. Tọa độ EDM và flow matching: t=1/(1+σ), x=X_t/t, các trọng số q_j trùng nhau.
2. Kiểm nhanh prop:collapse (a)–(d).
3. Khai triển câu "đây là quy tắc Bayes" cho prop:kernel-field.
4. Vì sao điểm cuối là hỗn hợp Dirac (heuristic, không phải chứng minh).
5. Ba trường hợp với một nguyên tử: n=ε, n=ε^0.4, n→e^{-1.2}; Hình 3 do người soạn tính.
6. Hai ví dụ số cho thm:transfer(a).
7. Ví dụ số cho thm:transfer(b) với nguyên tử ±1, r=1/2: t_*≈0.5753.
8. Lớp sai số tuyến tính: m/r=e^{2T}, đồng nhất thức T(1−T).
9. Bảng L₀/d của phản ví dụ với δ=0.1, 0.01, 0.001, 1e-4: 1.0639, 0.3265, 0.0670, 0.0114.
10. So sánh lem:no-atom với trường hợp (c) của thm:relerr.

Điểm cần tác giả xem trong bài B (paper_mechanism/main.tex):
- ~2255, lem:no-atom Bước 3: hằng số a=(|z|+κ)e^Λ trùng ký hiệu với nguyên tử a; ghi chú đổi thành R_z.
- 592, 621: prop:collapse và thm:endpoint không có chứng minh trong bài (chỉ dẫn Baptista, Wan).
- 731–736: điều kiện ζ_t→0 của thm:relerr(b) phụ thuộc quỹ đạo, cần prop:trap để khép lại; bài có nói.
- 2196 và ~2211, prop:loss-no-certificate: "Lipschitz constant finite and uniform in time" và "not bounded uniformly as δ↓0" không mâu thuẫn (đều theo t, không đều theo δ) nhưng dễ đọc nhầm.

## Chương 08 (bài B: sai số tương đối, bẫy, Heun, measured transfer), khoảng 15 trang; chứng minh thm:relerr để ở chương 07

Các hộp "Giải thích thêm":
3. Kiểm phép đổi biến EDM ↔ flow matching (sympy); lưu ý |tx−a| ≠ |x−a|.
4. Dạng tích phân của đồng nhất thức xuyên tâm; lý do đo "độ co muộn" C.
5. Ví dụ hai nguyên tử cho prop:trap: σ⋆=0.849, ζ̄=1/64 (đã kiểm số).
6. Lịch EDM 18 bước: công thức ρ=7 lấy từ bài EDM gốc (bài B không viết ra), 35 lần gọi mạng, các r_k (đã kiểm số; khớp các mức σ và min r_k cho 36/64 bước trong bài).
7. Các số trên lịch 18 bước: κ_k, ϱ_crit khớp bảng; c khớp cột "bound"; c⋆<c, và c⋆>1 ở 2 bước cuối.
8. Ví dụ Heun overshoot với r=0.15: nghiệm 2/17 và 9/17, p=−0.088 (môi trường example, ghi là "ví dụ của ghi chú").
9. Vì sao denoiser nhất quán có ϱ→1 (heuristic).
10. Vì sao K ~ ε^{-2} (heuristic).

Điểm cần tác giả xem trong bài B (paper_mechanism/main.tex):
- 2313 (chứng minh thm:relerr, Setup; chứng minh này nằm ở chương 07): ký hiệu e=Z−a trùng với sai số e_t trong phát biểu.
- 2338 (Bước 3): "continuity gives n_T>0, contradicting the definition of T" ngầm dùng n>0 trên một lân cận phải của T. Đúng nhưng viết gọn.
- 2375 và 2401 (prop:trap (iii)): chứng minh thực ra cho ζ̄ ≤ (N−1)δ_i ϖ², chặt hơn "< (N−1)δ_i ϖ"; thừa số 4 trong σ⋆ lỏng (σ⋆⋆=√2σ⋆ cũng đủ). Không sai; ghi chú để thành bài tập.
- prop:heun: ngầm cần 0<r_k<1 (σ_{k+1}>0), đúng với k≤K−2.
- prop:heun (d): phát biểu cho d≥2, không nói trường hợp d=1.

## Chương 09 (bài B: thí nghiệm), khoảng 32 trang

Các hộp "Giải thích thêm" (13 hộp):
1. Nửa độ rộng Student-t bằng 1.39 lần SD quần thể (t_{0.975,4}=2.776).
2. Khoảng Wilson của bài ([0.180,0.252], [0.014,0.041], [0.001,0.014]) đã kiểm lại.
3. Nội suy log: các mức 0.506, 2.48, 0.95.
4. Hiệu ghép cặp −0.28 và −0.68 suy từ trung bình của tab:exp1.
5. Con số 78% phương sai do bài toán: ra 0.781 theo công thức người soạn giả định.
6. Đổi biến t=1/(1+σ), x=Z/t=a+σx_0, và bảng s↔t.
7. Lịch EDM 18 mức, 35 lần gọi denoiser, r_k<1/2 ở 5 bước cuối (công thức lịch lấy từ bài EDM gốc).
8. Nguồn gốc ngưỡng 2σ² ln 3 (lập luận với 2 ảnh) và giá trị 8.79e-6.
9. 379/431=87.9%, 11/431=2.6%, 431/500=1−0.138.
10. s̄=4.161 và 0.4165.
11. Tái dựng "sai số tương đối hiệu dụng 0.55–0.9": chỉ kiểm được một phần.
12. Độ giảm của log n bằng ∫(1−tỉ số xuyên tâm)du (đại số).
13. r+κ+κ̄=1, ϱ_crit(1/2)=1, ϱ_crit và c_k ở bước 13 và 14 (0.640, 1.011).

Điểm cần tác giả xem trong bài B (paper_mechanism/main.tex):
- ~2729–2737 (app:relerr-exp, "Exact→net on the non-memorising models"): dải "0.55 đến 0.9" không tái tạo chính xác được; đầu dưới ra 0.54. Bài không nói rõ hệ số nào ghép với độ dài nào; các hệ số 2–3 và 1.4–2.2 dựa trên giả định σ√d.
- ~2632–2640 (Swap protocol): ngưỡng off-atom 2σ² ln 3 phát biểu như điều kiện chính xác, nhưng chỉ chính xác khi trọng số tập trung trên hai ảnh.
- tab:edm-heun (~2865–2875): ϱ_crit tính từ r_k in trong bảng ra 0.925/0.826/0.721/0.607, bảng in 0.924/0.825/0.720/0.608. Lệch ở chữ số thứ ba, có lẽ do r_k đã làm tròn.
- ~3530 (Instance and training randomness): "about 78%" không kèm công thức; khớp 0.121²/(0.064²+0.121²). Nên ghi ra.
- Hai cặp số dễ bị đọc là mâu thuẫn (bài đã giải thích ở chỗ khác): =L tại s=5 là 0.928 (tab:swap) và 0.926 (tab:seen-unseen); mức nửa hạ cánh của mô hình công khai là 0.51 (tab:window-main) và 0.56 (tab:seen-unseen). Có thể thêm một câu dẫn vào chú thích tab:seen-unseen.

## Chương 10 (tra cứu)
Bảng ký hiệu, thuật ngữ và câu hỏi mở chép từ phần Conclusion của hai bài; không có nội dung mới.
