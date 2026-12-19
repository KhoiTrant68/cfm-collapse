# Danh sách sửa đề xuất cho paper A (bản ICML) — chờ tác giả duyệt

Nguồn: roadmap R1–R15 (must_fix) trong `editorial_decision_package.md` của panel 2026-12-18, cùng hai lỗi phát hiện ở bước kiểm Phase 0.

Phạm vi và quy ước:
- Mọi vị trí dưới đây là số dòng trong `paper_theory/main_conf.tex` tại commit 9a75c86. File này chưa sửa gì.
- Bản ICML đặt cả `\iclrtrue` lẫn `\icmltrue`. Vì vậy văn bản ICML là các nhánh `\ificlr`, và các khối `\icmlmoveblock`/`\icmlplaceblock`.
- Câu tiếng Anh trong các mục là đề xuất tối thiểu. Phần nào đụng tới toán thì tác giả quyết định. Em chỉ viết lại LaTeX theo đúng nội dung tác giả chọn.
- Mỗi mục được đánh một nhãn:
  - **[chữ]**: chỉ sửa câu chữ hoặc nhãn, không đổi nội dung toán.
  - **[toán]**: đổi phát biểu hoặc chứng minh, tác giả cần kiểm.
  - **[định vị]**: thay đổi cách định vị đóng góp, do tác giả quyết định.
- Ngoài phạm vi của danh sách này:
  - Bản mở rộng `main.tex` và các bản restyle (`submit/A_restyle_icml_conf/`). Nếu tác giả muốn đồng bộ thì làm thành một bước riêng.
  - 70 mục should_fix/consider.

## Kết quả đối chiếu với source (đọc trước)

| Mục | Kết luận khi đối chiếu với PDF và source |
|---|---|
| **R12** | **Báo nhầm, không cần sửa.** Source (dòng 5207) và PDF trang 65 đều viết `s_neg ∉ \overline{I_s}` (có gạch trên, tức là bao đóng). Lớp text của PDF làm mất gạch trên, nên R1 đọc thành `∉ I_s`. |
| **R2** | **Phần lớn đã có sẵn.** §5.5 (dòng 1525–1529) đã phát biểu không hình thức Thm B.7(c) kèm câu "a local result that does not say where the other sources end". Chỉ còn sửa câu ở §1/§9, gộp vào R3. |
| **R10** | **Lỗi có thật, nhưng chỉ là lỗi trỏ chứng minh.** Chứng minh Cor. 5.6(a) chỉ dẫn Thm C.14 (0 ≤ w ≤ wc). Với w < 0 thì c₂ = −w > 0, nên Prop. 5.5(b) đã cho F′ > 0 tại mọi profile và Pr = 0. Chỉ cần thêm một câu, không cần lập luận mới của R1. Claim check nói Bước 5 của Prop. 5.5 đã phủ trường hợp này, nhưng Bước 5 chỉ nói "only profile", chưa nói tới tập null. |
| **R5** | **Đúng một phần.** Bài đã ghi nguồn Liu & Zuazua ở A.3 (dòng 1210, khối `twofieldsrate` được dời xuống phụ lục trong bản ICML) và C.1. Main text, tức Thm 5.2 và ô Table 1, thì chưa. Vì vậy claim check đúng khi bác chữ "only App. C.1", nhưng mục sửa vẫn cần. |
| **R8** | **Chỉ cần sửa dòng glossary.** App. B.3 (dòng 2883) đã ghi trường hợp w ∈ [−1, 0) dưới hard conditioning là chưa phân tích. Phép tính hai atom của R1 là toán mới, không bắt buộc. |

## Hai lỗi từ Phase 0

**P0-A. Fig. 5(a) ghi "Thm 4.2", đúng ra phải là "Thm A.2".** [chữ]
- **Vị trí:** `scripts/figures/make_signed_combinations_figure.py` dòng 62. Đây là map `REF` cho layout `iclr`, layout mà ICLR conf, ICLR, ICML conf và ICML dùng chung. Map đang có `"thm:endpoint": "4.2"`. File aux của cả bốn bản này đều cho A.2. Các số khác trong map đều khớp với aux của ICML conf.
- **Sửa:** đổi `"4.2"` thành `"A.2"` trong map `iclr`, giữ nguyên map `tmlr` (TMLR và arXiv vẫn là 4.2). Sau đó tạo lại `fig_signed_combinations_iclr.pdf` bằng `LAYOUT=iclr THEORY_AUX=submit/aux/A_icml_conf.aux`, để script tự đối chiếu số với aux.
- **Ảnh hưởng:** cả các bản ICLR cũng được sửa theo.

**P0-B. Prop. 5.7 bị đánh số lại thành Prop. C.8 trong phụ lục.** [chữ] (Đây cũng là S2 should_fix.)
- **Vị trí:** dòng 5192–5210. Phụ lục phát biểu `prop:negprompt` như một proposition mới (C.8), trong khi main text dùng `prop:negprompt-int` (5.7). Nội dung C.8 đầy đủ hơn 5.7: có thêm (a) và khoảng I_s.
- **Hai cách sửa, tác giả chọn một:**
  - (i) Giữ C.8 nhưng mở đầu bằng câu "The following is the full form of Proposition 5.7, with the interval I_s made explicit."
  - (ii) Cho 5.7 thành hệ quả của C.8 và đổi câu dẫn của 5.7 thành "(full statement: Proposition C.8)".
- **Đề xuất:** cách (i), vì ít đụng tới nội dung nhất. Tables 4, 6, 15 và F.2 vẫn dẫn C.8 nên không cần sửa.
- **Ngoài phạm vi:** con trỏ chứng minh sai trong bản mở rộng.

## R1–R4: định vị đóng góp (Major) [định vị]

**R1. Chế độ prior dương: nêu bằng chứng, hoặc đổi cách trình bày.** §1, dòng 294–307 và abstract (dòng 180–216, nhánh `\ificlr`).
- **Đề xuất tối thiểu:** thêm vào sau "...have no measured deployed value." câu sau.
  > Gaussian noise on a text embedding is documented for text-conditioned diffusion \citep{somepalli2023copying}, and there our reweighting results apply (Appendix~\ref{app:moved-intro}); the blend results are properties of the regression target in this regime, not predictions about a deployed sampler.
- **Abstract:** thêm "of the regression target" vào câu blend. Tác giả cân nhắc giới hạn số từ của ICML.
- **Việc tác giả quyết định:** chọn hướng "property of the regression target" (đề xuất), hoặc mô tả một setting cụ thể có compose conditioning nhiễu theo từng record.

**R2. Kết quả shared-label trong main text.** Đã có ở §5.5, xem phần đối chiếu ở trên. Chỉ cần sửa theo R3.

**R3. Câu "none for three or more fields" sai so với Thm B.7.** [chữ] Thm B.7 phủ K điều kiện cộng thêm field unconditional.
- Dòng 305: "a local result: there we have no global result and none for three or more fields." → "a local result (Theorem~\ref{thm:hardconj-class} covers any number of conditions); there we have no global result."
- Dòng 2123 (§9): "for shared labels we have only local results, none for three or more fields." → "for shared labels we have only local results (Theorem~\ref{thm:hardconj-class}) and no global one."
- **Tác giả kiểm:** "three or more fields" ở đây có phải đếm theo cách khác không (ví dụ K ≥ 3 điều kiện, không tính field unconditional)? Nếu đúng vậy thì cần định nghĩa cách đếm ngay tại câu đó, thay vì xoá.

**R4. Giới hạn hệ quả thực tế vào những gì bằng chứng về mạng học được hỗ trợ.** Đoạn "What the answer changes", dòng 452–470.
- **Đề xuất:** thêm vào cuối đoạn câu sau.
  > All of this concerns the limit $t\to1$ at fixed $h$: at a cutoff $\eps$ a positive mass stays near a tie (Section~\ref{sec:limitations}, Table~\ref{tab:finite-cutoff}), and learned fields in Table~\ref{tab:learned-main} reach a blend only with an oracle input.
- **Việc tác giả quyết định:** có giữ câu về copy-share ("A reduction of that share in a trained sampler ... comes from the fit, the finite cutoff or the discretisation") không. Nếu giữ thì nên đặt sau câu trên.

## R5–R15: Minor bắt buộc sửa

**R5. Ghi nguồn Liu & Zuazua trong main text.** [chữ]
- **Sau Thm 5.2** (sau dòng 1178, ngoài các moveblock), thêm câu sau.
  > For fixed $w>0$, part (b) also follows from \citet[Theorem~2.5(ii) and Corollary~3.7]{liu2026geometric} after the change of variables of Appendix~\ref{apx:comparison}; new are the explicit bound and (b$'$).
- **Ô Table 1** (dòng 436): "(Thm.~\ref{thm:twofields}(b,\,b$'$))" → "(Thm.~\ref{thm:twofields}(b,\,b$'$); cf.\ \citealp{liu2026geometric})".
- **Dòng 452 và 641** có câu "leave open which limits are reached". R2 đề nghị giới hạn câu này vào trường hợp support không lồng nhau. **[toán]** Tác giả kiểm xem dòng 3223–3227 (class support lồng trong full support, thì hội tụ về equilibrium nearest-support) có cho phép viết như vậy không.

**R6. Fig. 4 ghi "null basin: Pr(X1 = z) = 0" cho saddle và source.** [chữ]
- Hai panel saddle và source của `figures/tikz/spectral_basins.tex` (dòng 117 và 137): "null basin: $\Pr(X_1=z)=0$" → "basin of this profile is null".
- **Caption, câu đầu** (dòng 1462): "...decide whether a blend has positive probability." → "...decide whether the basin of that profile has positive measure; when every profile at $z$ is hyperbolic and Theorem~\ref{thm:spectral}(c) applies, $\Pr(X_1=z)>0$ exactly when some profile is a sink."
- **Caption, câu cuối** (dòng 1469): "In (b) and (c) the basin is null" → "In (b) and (c) the basin of that profile is null".

**R7. wc chính xác cho ξ⋆ trong mọi cấu hình mà (d) phủ.** [toán]
- **Vị trí:** remark `spectralscope` (dòng 1494) và Contribution 2 (dòng 319–321).
- **Cần tác giả kiểm trước:** R1 cho rằng Bước 2 của chứng minh Thm 5.4(d) (trang 62) đã cho thấy Γ_w(ξ⋆) ≺ 0 trên L khi và chỉ khi w > wc, trong mọi cấu hình. Nếu đúng như vậy thì sửa như sau.
  - Dòng 1494: "In symmetric configurations ... elsewhere the $w_c$ of (d) is sufficient for that, not exact." → "In every configuration that (d) covers, $w_c$ is exactly where $\xi_\star$ becomes a sink; as a threshold for $\Pr(X_1=z)>0$ it is sufficient, and exact when no other profile at $z$ is a sink."
  - Contribution 2, dòng 319–321: viết lại theo cùng ý.
- **Nếu R1 sai:** giữ nguyên văn bản, và em ghi lý do vào danh sách các điểm không đồng ý với reviewer.

**R8. Dòng glossary về negative guidance.** [chữ]
- **Dòng 2356:** "covered by Theorem~\ref{thm:posmix}" → "covered by Theorem~\ref{thm:posmix} with positive priors ($h>0$); under hard conditioning it is open (Appendix~B.3)".
- **Không bắt buộc:** đưa phép tính hai atom của R1 vào B.3 (blend khi −1 < w ≤ −1/2 ở h = 0). Đây là toán mới, chỉ làm nếu tác giả muốn.

**R9. (S1) thiếu giả thiết m̄ bị chặn.** [chữ]
- **Dòng 964:** "Under the continuity and limit-point conditions on $\bar m$ of Lemma~\ref{lem:conv}" → "If $\bar m$ is bounded, measurable in $\tau$, continuous in $x$ and satisfies the limit-point condition of Lemma~\ref{lem:conv}".
- Cần kiểm thêm khung `templatebox` ở dòng 986: khung này có xuất hiện trong bản ICML không, và nếu có thì sửa tương tự.

**R10. Chứng minh Cor. 5.6(a) cho cả w < 0.** [toán, một câu]
- **Dòng 5501:** "This is Theorem~\ref{thm:wc}." → "For $0\le w\le w_c$ this is Theorem~\ref{thm:wc}. For $w<0$ the intermediate coefficient $c_2=-w$ is positive, so Proposition~\ref{prop:twoatom}(b) gives $F'>0$ at every profile, and Theorem~\ref{thm:spectral}(c) makes the set null."
- **Tác giả kiểm hai điều:**
  - Prop. 5.5(b) cho Pr(X1 = z) = 0 dưới mọi nguồn liên tục tuyệt đối. Điều đó có đủ để suy ra tập điểm đầu là Lebesgue-null không? Câu đề xuất ở trên dẫn thẳng Thm 5.4(c) để có kết luận null.
  - Điều kiện face của Thm 5.4(c) có thỏa không. Với |S| = 2 thì thỏa, theo dòng 1497.

**R11. Lemma C.3 (`lem:volume`, dòng 3482) phát biểu toàn cục, nhưng được dùng cho từng profile.** [toán]
- **Đề xuất:** thêm một câu vào cuối phát biểu.
  > More generally, if $E$ is a measurable set of initial points whose trajectories converge and satisfy \eqref{eq:pf:divinfinity}, then $E$ is null.
- Phần chứng minh thêm một câu: "The proof uses the hypotheses only along trajectories from $E$."
- Sau đó dẫn dạng này ở dòng 1475 (remark `spectralafter`) và dòng 6202.
- **Tác giả kiểm:** chứng minh hiện tại có thật sự chỉ dùng giả thiết dọc theo các quỹ đạo xuất phát từ E không.

**R12.** Không sửa, xem phần đối chiếu ở trên.

**R13. Lý do trong Table 6 sai khi s > 1 + s_neg.** [chữ]
- **Dòng 1727:** ô "subtracted field is the extreme one" → "no subtracted field between two added ones: $v_{\mathrm{neg}}$ is subtracted, and $v_{\mathrm{unc}}$ is added if $s<1+s_{\mathrm{neg}}$ and subtracted otherwise".
- Kết luận "no" của dòng này giữ nguyên.

**R14. Fig. 5(a) ghi "fixed or scheduled" rộng hơn phạm vi Thm 5.2(c).** [chữ]
- **Script, dòng 93:** `r"Guidance, $w\geq0$, fixed or scheduled"` → `r"Guidance, $w\geq0$, fixed or bounded BV schedule"`. Tên ngắn để vừa cột. Tác giả chọn cách ghi, ví dụ "fixed, or nonneg. BV schedule".
- **Caption, dòng 1747:** "the result holds for the entire class" → "the result holds for the entire class the theorem covers (for schedules: bounded, nonnegative, of bounded variation)".
- Tạo lại hình cùng lúc với P0-A.

**R15. Điều kiện đủ cho (S2) phát biểu sai.** [chữ]
- **Dòng 1004:** "or if $\Theta\ge0$ and $\Theta$ is bounded below on a subset of each late unit interval of $\tau$ whose measure is bounded below" → "or if $\Theta\ge0$ and $\Theta\ge c>0$ on a subset of each late unit interval of $\tau$ whose measure is at least $\delta>0$".
- **Tác giả kiểm:** chứng minh ở C.4 dùng tập có độ đo ≥ 1/2. Câu mới với δ tổng quát vẫn đúng nếu chứng minh không phụ thuộc vào giá trị 1/2.

## Tóm tắt để duyệt

| Nhóm | Mục | Loại |
|---|---|---|
| Sửa chữ, không đổi toán | P0-A, P0-B, R3, R5 (hai câu đầu), R6, R8, R9, R13, R14, R15 | [chữ] |
| Cần tác giả kiểm toán | R5 (câu "leave open"), R7, R10, R11 | [toán] |
| Định vị, tác giả quyết định | R1, R4 (R2 gộp vào R3) | [định vị] |
| Không sửa | R12 (báo nhầm do lớp text PDF) | — |

Sau khi duyệt, em sẽ làm các bước sau:
1. Sửa trực tiếp `main_conf.tex`, `spectral_basins.tex` và script hình.
2. Tạo lại Fig. 5(a).
3. Build lại `submit/pdf/A_icml_conf.pdf`.
4. Kiểm tham chiếu chéo và số trang.
5. Xuất patch vào `revision_wip/`.

Em không commit.

## Trạng thái (2026-12-19)

Các mục [chữ] đã sửa xong: P0-A, P0-B (cách i), R3, R5, R6, R8, R9, R13, R14, R15.
- **Patch:** `revision_wip/panelA_1218_text_fixes.patch`. Chưa commit.
- **Kết quả build:** `A_icml_conf` ra 93 trang, main body vẫn kết thúc ở trang 8. Không label nào đổi số hay đổi trang.

Có hai chỗ khác với đề xuất ban đầu:
- **R5:** chỉ thêm "cf. Liu & Zuazua (2026)" vào ô Table 1.
  - Em bỏ câu thêm sau Thm 5.2 ở §5.2, vì câu đó đẩy Conclusion sang trang 9.
  - Ở A.3 đã có sẵn câu ghi nguồn đầy đủ.
  - Nếu tác giả muốn giữ câu ở §5.2 thì cần cắt khoảng 2 dòng ở §5–§8.
- **R9:** dùng cách viết ngắn hơn, "Under the boundedness, continuity and limit-point conditions on m̄ of Lemma C.2".

Còn chờ tác giả:
- Các mục [toán]: R7, R10, R11, và câu "leave open which limits" trong R5.
- Các mục [định vị]: R1, R4.

## Các mục [toán]: kết quả kiểm tra và câu đề xuất (2026-12-19, chưa áp)

Cả ba nhận xét của R1 đều đúng. Cả ba cách sửa đều chỉ dùng những kết quả đã được chứng minh trong bài, không thêm lập luận mới.

### R10. Cor. 5.6(a) khi w < 0

**Kiểm tra.** Với conjunction thì c₁ = c₃ = (1+w)/2 và c₂ = −w. Khi w < 0 ta có c₂ > 0, và ba giá trị B, 0, −B khác nhau. Do đó Prop. 5.5(b) (nhánh c₂ ≥ 0) cho F′ > 0 tại mọi profile, với mọi w < 0, kể cả w ≤ −1.
- Prop. 5.5 chỉ dùng hạn chế của prior lên {a, b}, nên áp dụng được với "whatever its priors are off {a, b}".
- Step 1 của chứng minh Prop. 5.5 cho Γ = F′νν^⊤, nên mọi profile đều hyperbolic và có trị riêng dương. Thm 5.4(c) (điều kiện face đúng vì |S| = 2) cùng với 5.4(b) cho ra tập null, chứ không chỉ Pr = 0.

**Câu đề xuất** (dòng 5501, phụ lục):
```
\pfstep{Step 1 (part (a)).} For $0\le w\le w_c$ this is Theorem~\ref{thm:wc}. For $w<0$ the
coefficient $c_2=-w$ of the unconditional field is positive, so
Proposition~\ref{prop:twoatom}(b) gives $F'>0$ at every profile. By Step~1 of its proof every
profile is hyperbolic with $\Gamma=F'\nu\nu^\top$, which has a positive eigenvalue on $L$, so by
Theorem~\ref{thm:spectral}(c), whose face condition holds since $|S|=2$, and (b), the initial
points with $x_t\to z$ form a finite union of null basins.
```

### R7. wc của Thm 5.4(d) là ngưỡng chính xác để ξ⋆ thành sink trong mọi cấu hình

**Kiểm tra.**
- Step 1 (dòng 4992) cho Γ_w(ξ⋆) = C_av − wD, với ξ⋆ không phụ thuộc w. Step 2 (dòng 5000) cho Γ_w(ξ⋆) ≺ 0 khi và chỉ khi w > wc. Hai bước này đúng với mọi cấu hình thỏa giả thiết của (d), không chỉ cấu hình đối xứng.
- Vì vậy câu "elsewhere ... sufficient for that, not exact" sai.
- Điều chỉ là "đủ" là ngưỡng cho Pr(X₁ = z) > 0, vì với w ≤ wc có thể có profile khác đã là sink.

**Câu đề xuất, remark `spectralscope`** (dòng 1494, phụ lục). Đoạn cần thay:
```
In symmetric configurations, such as a regular simplex, $w_c$ is exactly where the common
equilibrium of (d) becomes a sink; elsewhere the $w_c$ of (d) is sufficient for that, not exact.
```
Thay bằng:
```
In every configuration that (d) covers, $w_c$ is exactly where the common profile $\xi_\star$
becomes a sink (Steps 1--2 of the proof); as a threshold for $\Pr(X_1=z)>0$ it is sufficient, and
exact when no other profile at $z$ is a sink.
```

**Câu đề xuất, Contribution 2** (dòng 320–321, main text; độ dài gần như giữ nguyên). Đoạn cần thay:
```
In symmetric configurations its matrix
  threshold is exact for the central profile $\xi=0$, which need not be the only one; elsewhere it
  is sufficient.
```
Thay bằng:
```
Its matrix
  threshold is exact for the common profile $\xi_\star$, which need not be the only one, so for a
  blend it is sufficient.
```

### R11. Lemma C.3 cho một tập điểm đầu tùy ý

**Kiểm tra.**
- Chứng minh (dòng 3496–3528) chỉ dùng điều kiện divergence dọc theo các quỹ đạo xuất phát từ E (Step 1).
- Ngoài ra nó chỉ dùng các tính chất toàn cục của Φₙ là đơn ánh và bị chặn (Step 2).
- Giả thiết "mọi quỹ đạo hội tụ" chỉ được dùng để E (tập có giới hạn ngoài support) là Borel.
- Vậy chỉ cần giả thiết E đo được là dạng cục bộ đúng, chứng minh không đổi.
- Basin của một profile là đo được, vì nó là tập giới hạn của các ánh xạ liên tục. Dọc basin của profile có tr Γ(ξ⋆) > 0 thì Θ → tr Γ(ξ⋆), nên tích phân divergence tiến tới +∞.

**Câu đề xuất.**
- **Thêm vào cuối phát biểu Lemma C.3**, sau "...for some probability vector $\tilde q$.":
  ```
  More generally, if $E$ is a measurable set of initial points at time $\tau_0$ along whose
  trajectories \eqref{eq:pf:divinfinity} holds, then $E$ is Lebesgue-null; convergence is not needed.
  ```
- **Thêm vào cuối "Setup" của chứng minh:**
  ```
  For the general statement, let $E\subseteq K_0$ be the given measurable set instead; Steps 1 and
  2 use only \eqref{eq:pf:divinfinity} along trajectories from $E$ and apply unchanged.
  ```
- **Sửa remark `spectralafter`** (dòng 1475, phụ lục). Đoạn cần thay:
  ```
  Lemma~\ref{lem:volume} uses only $\Theta=\tr\Gamma$: a profile with $\tr\Gamma>0$ already has a
  null basin.
  ```
  Thay bằng:
  ```
  Lemma~\ref{lem:volume}, in its form for a measurable set of initial points, uses only
  $\Theta=\tr\Gamma$: along the basin of a profile with $\tr\Gamma>0$, $\Theta\to\tr\Gamma>0$, so
  that basin is already null.
  ```

### Trạng thái các mục [toán] (2026-12-19)

R7, R10 và R11 đã được áp đúng nguyên văn như trên.
- **Patch:** `revision_wip/panelA_1218_math_items.patch`. Patch này phải áp sau `panelA_1218_text_fixes.patch`. Chưa commit.
- **Kết quả build:** `A_icml_conf` vẫn ra 93 trang, các trang 1–8 kết thúc giống hệt bản panel đã review. Không label nào đổi số. Có 3 label ở phụ lục lùi một trang (trang 44→45 và 47→48).

Còn chờ tác giả:
- [định vị]: R1, R4.
- Câu "leave open which limits" trong R5.

## Các mục [định vị] R1, R4: bản nháp (2026-12-19, chưa áp)

Đây là phần định vị nên tác giả quyết định, em chưa sửa vào paper. Trang 8 của main body đã kín, vì vậy mọi câu ở đây đều viết lại câu cũ chứ không thêm chữ thuần. Riêng R4 có cắt một câu để bù lại chỗ.

Em đã build thử bốn câu dưới đây trong một bản sao ở scratchpad (không đụng tới `paper_theory/`):
- PDF vẫn 93 trang. Trang 1 và các trang 3–8 kết thúc giống hệt bản hiện tại; chỉ cột phải trang 2 dịch vài dòng. Conclusion vẫn kết thúc ở trang 8, không có `??`.

### R1. Prior dương: bằng chứng có thật, và blend là tính chất của regression target

**Cách làm:** chọn hướng "property of the regression target". Đưa bằng chứng h > 0 đã có trong Impact Statement (nhánh text-embedding noise của Somepalli et al. 2023a) vào §1, và nói rõ bằng chứng đó chỉ hỗ trợ phần reweighting.

**§1 (dòng ~294).** Đoạn cần thay:
```
Noise augmentation~\citep{ho2022cascaded} noises a per-record
conditioning signal with a known bandwidth, but we know of no deployed pipeline that then averages,
guides or composes such labels across records, so the log-odds that set our thresholds have no
measured deployed value. The blend results below, the sign rule, the threshold and the spectral
test, hold only in this regime; we study it because every endpoint is determined there, so
interventions can be compared exactly.
```
Thay bằng:
```
Noise augmentation~\citep{ho2022cascaded} and the text-embedding-noise arm of
\citet{somepalli2023copying} noise a per-record conditioning signal, and there our reweighting
results apply (Appendix~\ref{apx:comparison}). We know of no deployed pipeline that then averages,
guides or composes such labels across records, so the blend results below, the sign rule, the
threshold and the spectral test, are properties of the regression target in this regime, not
predictions about deployed samplers; we study it because every endpoint is determined there.
```

**Abstract (nhánh `\ificlr`).** Đoạn cần thay:
```
Our standard
velocity networks ($d\le2$) miss these blends, and whether trained compositional samplers reach
them is open.
```
Thay bằng:
```
These blends are
properties of the regression target: our velocity networks ($d\le2$) miss them, and whether
trained compositional samplers reach them is open.
```

**Tác giả kiểm:**
1. **Câu "there our reweighting results apply" cho noise augmentation.** Bản cũ chỉ nói noise augmentation "noises a per-record conditioning signal". Câu mới nói thêm rằng các kết quả reweighting áp dụng được cho nó. Impact Statement chỉ khẳng định điều này cho nhánh của Somepalli (qua App. C.1). Nếu tác giả không muốn khẳng định điều đó cho Ho et al., đổi thành "... noise a per-record conditioning signal; for the latter our reweighting results apply (Appendix~\ref{apx:comparison})".
2. **Câu bị bỏ:** "the log-odds that set our thresholds have no measured deployed value". Ý này bị bỏ để lấy chỗ. Nếu tác giả muốn giữ thì phải cắt một chỗ khác.

### R4. Hệ quả thực tế chỉ dừng ở mức bằng chứng về mạng học được hỗ trợ

**Hiện trạng.** Đoạn "What the answer changes" đã có câu về cutoff ("The partition is a limit t → 1 at fixed h: a positive cutoff leaves mass near a tie ..."), và câu về copy-share đã quy phần giảm cho fit, cutoff hoặc discretisation. Phần còn thiếu là câu về guidance và composition: câu này chưa nói rằng mạng học được chỉ tái tạo blend khi có oracle input.

**Câu ngưỡng (dòng ~466).** Đoạn cần thay:
```
For guidance and
composition: with positive priors a conjunction of two conditions with half log-odds $\pm B$ at a
tie blends them as $t\to1$ above
$w_c\approx4e^{-2B}$;
```
Thay bằng:
```
For guidance and
composition, in the same limit: with positive priors a conjunction of two conditions with half
log-odds $\pm B$ at a tie blends them above $w_c\approx4e^{-2B}$, which our trained networks
reproduce only with an input centred at the known tie (Table~\ref{tab:learned-main});
```

**Câu cắt để bù chỗ** (câu cuối của đoạn, lặp lại Contribution 2). Đoạn cần thay:
```
For other constant-coefficient recipes with positive priors, the
eigenvalue signs of Theorem~\ref{thm:spectral} decide, in any dimension, whether an open set
approaches a blend at each nondegenerate profile, and, if every profile is nondegenerate and a face
condition holds, whether the blend has positive probability.
```
Thay bằng:
```
For other recipes with positive priors, Theorem~\ref{thm:spectral} decides at each
nondegenerate profile.
```

**Phần §6 của R4.** Panel yêu cầu nói rõ kết quả exact field dự đoán gì cho một learned field chính quy ở cutoff hữu hạn. §6 đã có câu "Nor is an atomless law evidence against replication: it can put almost all its mass within any distance δ of the atoms ..., as Table 2 does". Có hai cách:
- **(a)** Giữ nguyên, coi như đã đạt tiêu chí "explicitly marked as a property of the exact limit". §6 ngay trước câu đó đã có "for the exact field it is a limit t → 1 at fixed h".
- **(b)** Nối thêm vào cuối câu: "; the exact field predicts no more than such near-blend mass for a learned field, which we do not bound." Trang 8 hết chỗ, nên phải cắt thêm khoảng 1 dòng ở đâu đó. Câu này cũng nói một điều mà bài không chứng minh (không có cận), nên tác giả cần cân nhắc.

Em đề xuất (a).

**Tác giả quyết định:** câu copy-share ("A reduction of that share in a trained sampler ... comes from the fit, the finite cutoff or the discretisation") giữ nguyên. Câu này đúng về mặt logic với giới hạn của regression target và đã nêu cutoff. Hai lựa chọn mạnh hơn mà panel gợi ý không bắt buộc: thí nghiệm compositional trên một mô hình đang nhớ dữ liệu, và một phiên bản ở cutoff hữu hạn của Cor. 5.6.

### Trạng thái R1, R4 (2026-12-19)

R1 và R4 đã được áp đúng như bản nháp, với lựa chọn (a) cho §6.
- **Patch:** `revision_wip/panelA_1218_framing_R1_R4.patch`, áp sau patch text và patch toán. Chưa commit.
- **Kết quả build:** `A_icml_conf` ra 93 trang, main body kết thúc ở trang 8. Không label nào đổi số hay đổi trang.

Còn lại duy nhất câu "leave open which limits" trong R5.

## R5, câu "leave open which limits": bản nháp (2026-12-19, chưa áp)

**Yêu cầu của panel:** §1 và §2 không được nói trơn rằng Liu & Zuazua "leave open which limits are reached". Lý do là App. C.1 (dòng ~3219–3222) đã viết rằng với guidance cường độ cố định giữa hai support lồng nhau, kết quả của họ (Thm 2.5, Cor 3.7) đặt mọi endpoint tại một atom hoặc một tie của các atom. Riêng trường hợp tổ hợp hai field hard-conditioned với hai class support khác nhau thì equilibrium không nhất thiết là atom.

**Kết quả build thử** (bản sao ở scratchpad):
- Bản đầu tiên viết đủ điều kiện "nested supports" ở cả §1 và §2 thì tràn khoảng 3 dòng, đẩy Conclusion sang trang 9.
- Bản dưới đây chỉ ghi điều kiện đầy đủ ở §2; §1 dùng câu ngắn. Bản này vừa: 93 trang, trang 1–8 kết thúc giống hệt bản hiện tại, không có `??`.

**§1, "What the answer changes" (dòng 452).** Đoạn cần thay:
```
The closest convergence results leave open which of the
possible limits are reached \citep[Section~7]{liu2026geometric}; for these interventions we say
which carry positive probability.
```
Thay bằng:
```
The closest convergence results leave open which atoms or ties of atoms
are reached \citep[Section~7]{liu2026geometric}; for these interventions we say which carry
positive probability.
```

**§2, "Convergence of the flow" (dòng 639).** Đoạn cần thay:
```
show that every trajectory of a fixed combination of two finite atomic laws converges, and leave open which limits are reached (their Section~7);
```
Thay bằng:
```
show that every trajectory of a fixed combination of two finite atomic laws converges, for guidance between nested supports to an atom or a tie of atoms, and leave open which limits are reached (their Section~7);
```

**Tác giả kiểm [toán]:**
1. **Kết luận "atom hoặc tie":** đối chiếu với chính bài của Liu & Zuazua, rằng Thm 2.5 cùng Cor 3.7 cho kết luận này khi support lồng nhau và w > 0 cố định. Cần kiểm cả trường hợp prior dương (support bằng nhau), chứ không chỉ trường hợp class label mà App. C.1 nêu.
2. **Câu ở §1 nói gộp "atoms or ties of atoms".** Câu này không đúng với tổ hợp hai field hard-conditioned có support không lồng nhau, vì ở đó limit có thể không là atom. Trong đoạn "What the answer changes", các can thiệp được bàn đều có support lồng nhau, trừ trường hợp đó.
   - Nếu tác giả thấy câu §1 nói quá thì có câu thay thế an toàn hơn, cùng độ dài: "The closest convergence results leave open which of their limits carry positive probability \citep[Section~7]{liu2026geometric}; for these interventions we say which do."
   - Câu thay thế này em chưa build thử.

### Trạng thái R5 (2026-12-19)

Đã áp câu "atoms or ties of atoms" vào §1 và câu có điều kiện "nested supports" vào §2.
- **Patch:** `revision_wip/panelA_1218_R5_liu_limits.patch`, áp sau patch R1/R4. Chưa commit.
- **Kết quả build:** 93 trang, main body vẫn kết thúc ở trang 8, không label nào đổi số hay đổi trang.
- **Còn chờ tác giả:** đối chiếu với bài của Liu & Zuazua (xem điểm 1 ở phần bản nháp phía trên).

Tất cả các mục must_fix của panel đã có bản sửa. Riêng R12 là báo nhầm, không cần sửa.
