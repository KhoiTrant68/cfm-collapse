# Thư nhận xét

Lưu ý: script kiểm tra thư báo bảng đối chiếu mục không khớp với hồ sơ, vì bảng roadmap trong hồ sơ ghi mã mục kèm một mã phụ mà script không đọc được. Các phần kiểm tra khác đều qua. Editorial Decision Package là hồ sơ chính thức.

## Quyết định

Quyết định của vòng này là **Major Revision** (sửa lớn). Không reviewer nào tìm thấy lỗi toán học. Reviewer phương pháp đã kiểm từng bước các chứng minh trong Phụ lục B–E, và ba reviewer tính lại được các xác suất chính xác trong Table 2. Quyết định này vì vậy không phải là đánh giá về các định lý. Nó dựa trên bốn điểm:

- ý nghĩa của các kết quả blend đối với người đọc ICML mới được khẳng định, chưa được lập luận;
- phần reweighting không theo dõi được nếu chỉ đọc 8 trang thân bài;
- bài nộp có những câu tự mô tả mà chính bài không chứng minh được (chứng minh đầy đủ, sink được chứng nhận);
- thiếu protocol thực nghiệm, và thiếu điều kiện cutoff hữu hạn cho câu kết luận chính.

Ba trong bốn reviewer không phải Devil's Advocate đề xuất Minor Revision. Tuy vậy, theo quy tắc cơ học của contract, bốn tiêu chí bắt buộc đều ở mức warn thì kết quả là Major Revision. Mọi thay đổi bắt buộc đều làm được bằng cách viết lại, chuyển nội dung đã có từ bản mở rộng vào phụ lục, hoặc thêm một đoạn protocol. Panel không yêu cầu định lý mới hay thí nghiệm mới.

## Điểm mạnh

- **Ngưỡng chính xác cho blend.** Corollary 4.6 cho ngưỡng blend chính xác dưới phép conjunction, w > 1/sinh²B. Ngưỡng này đúng trong mọi tập huấn luyện và mọi chiều, và có cả trường hợp tại chính giá trị tới hạn. Figure 2(a)–(b) minh họa rõ pitchfork tại wc.
- **Một khung chứng minh chung.** Mọi kết quả can thiệp đi qua cùng khung hai bước: hội tụ, rồi basin ngoài support có xác suất 0. Composition được xác định đúng là chỗ bước hai hỏng. Table 5 cho thấy từng kết quả kiểm hai bước đó thế nào.
- **Trường hợp tới hạn không hyperbolic** được chứng minh trong mọi tập huấn luyện, không để cho tính số.
- **Phân định với công trình gần nhất.** Phụ lục C.1 và Table 7 tách rõ bài này khỏi các định lý hội tụ gần nhất (Jiang & Ma; Liu & Zuazua). Reviewer lĩnh vực đã đối chiếu với các bản arXiv và xác nhận các trích dẫn mô tả đúng.
- **Quy tắc dấu dùng được trong thực tế.** Proposition 4.5 phân loại các công thức quen thuộc trong Table 6: guidance, negative prompt, conjunction.
- **Tái lập được.** Các reviewer tính lại khớp với bài đến độ chính xác in ra: P₀ = 0.406, 0.878, 0.182, 0.069, 0.221; khoảng I_s = (3.41, 6.06); wc = 1.160 và 1.368 wc của tam giác.
- **Báo cáo trung thực về learned field.** Table 2 công bố kết quả âm (mạng chuẩn hiếm khi đạt blend) với năm seed và độ lệch chuẩn, và abstract nhắc lại kết quả này.
- **Bản đồ phạm vi.** Table 1 cho thấy ba chế độ cạnh nhau và đánh dấu các ô chưa ai phủ. CFG như được huấn luyện trong thực tế được đặt đúng chế độ và không bị khẳng định quá mức.
- **Phần privacy.** Phần này luôn tách phát biểu về regression target khỏi phát biểu về sampler đã triển khai. Một luật học được không có atom thì không bị coi là bằng chứng chống replication. Impact Statement nêu adversary cụ thể và khả năng dùng kép.

## Thay đổi bắt buộc

**Ý nghĩa của kết quả và điều kiện của kết luận chính**

1. [§1 đoạn What the answer changes, tr. 2; §6, tr. 8] Ý nghĩa của các kết quả blend chưa được lập luận. Chính bài viết “We know of no deployed pipeline that then averages, guides or composes such labels across records”, và mạng đã huấn luyện chỉ đạt blend khi có đầu vào oracle. Cần thêm một lập luận trong thân bài nêu ai dùng kết quả blend và ngưỡng wc dự đoán gì cho một sampler composition đã huấn luyện, hoặc cách kiểm nó. Ở tr. 2, cần nói khoảng cách triển khai rõ như §6, và nói kết quả nào chỉ là cục bộ trong chế độ nhãn dùng chung.
2. [§1 Contributions mục 3, tr. 2; §6 Limitations, tr. 8] Cụm only reweight chỉ đúng khi t → 1 với h cố định. Ở cutoff dương, một phần khối lượng vẫn ở gần tie, và bài chỉ trỏ sang App. SF.2 mà không cho độ lớn. Cần nêu thứ tự giới hạn ngay chỗ khẳng định kết luận chính. Cần cho trong thân bài khối lượng gần tie tại cutoff mà các sampler dùng, cho các cấu hình của Table 2.

**Đọc được từ thân bài**

3. [§4.2.1–§4.2.2, tr. 4] Thân bài chỉ nêu kết luận của Theorem 4.1 và 4.2 (“Theorems 4.1 and 4.2 are stated in full in Appendix A.1 with their numbers; we state their conclusions.”). Các điều kiện của Lemma C.2 đằng sau khung (S1)–(S2) cũng không được nêu. Cần phát biểu đầy đủ Theorem 4.2(a)/(c), đưa Theorem 4.1 vào một display, và thêm một câu nêu các điều kiện bị chặn, liên tục và điểm giới hạn của Lemma C.2. Thân bài vẫn phải kết thúc trước hết trang 8.

**Những câu tự mô tả mà bản nộp không chứng minh**

4. [§5.1, tr. 8; §6; phụ lục bản hội nghị] §5.1 và §6 gọi các hàng sink là được chứng nhận bằng interval arithmetic. Tính đúng của chứng nhận đó dựa trên Prop. SF.5 và Lemma SF.3, còn các hàng nằm ở Table S7. Không mục nào trong số này có trong bản 67 trang. Cần đưa Prop. SF.5, Lemma SF.3 và các hàng tương ứng của Table S7 vào phụ lục hội nghị. Nếu không, cần viết lại §5.1 và §6 để khẳng định này được quy về bản bổ sung và không gọi là được chứng nhận trong bài này.
5. [Reproducibility statement, tr. 15; đoạn tổ chức phụ lục, tr. 13; các hàng SF của Table 4] Các câu này nói mọi kết quả được chứng minh đầy đủ trong phụ lục. Nhưng chúng nêu tên Prop. SF.4, SF.5, SF.10, SF.12 và Cor. SF.11, là những mục không có trong bản build này. Cần giới hạn các câu đó vào những kết quả mà bản build có chứng minh, và đánh dấu các mục SF là được chứng minh trong bản bổ sung. Cách khác là chuyển các chứng minh đó vào.
6. [Figure 4(a), tr. 20] Cột phải của hình còn ghi nhãn theo cách đánh số cũ: Thm 5.1(d), Thm 5.1(e), Thm 5.2(a), (c), Prop 5.5(b), Thm 5.3(b). Bản này không có định lý nào ở Section 5. Cần tạo lại hình với cách đánh số hiện tại; theo các reviewer là Thm. 4.1(d),(e), Thm. 4.2(a),(c), Prop. 4.5(b), Thm. 4.3(b). Một reviewer gợi ý thêm bước kiểm lúc build để mọi nhãn kết quả in trong hình đều trỏ tới kết quả có thật.

**Khả năng tái lập**

7. [Phụ lục hội nghị, đoạn hoặc bảng protocol mới, cho Table 2, Figure 2(b) và §5.1] Thiếu protocol đằng sau các con số này. Cần thêm một đoạn hoặc một bảng nêu:
   - kiến trúc mạng (độ rộng, độ sâu) và số cặp huấn luyện;
   - hàm mất mát và optimizer, số bước huấn luyện;
   - sampler, số bước và cutoff;
   - quy tắc dừng của các tích phân exact-field (Radau cứng và bisection);
   - năm seed khác nhau thế nào.

## Thay đổi đề xuất

8. [§4.2.5, tr. 6; App. B.3, Thm. B.7] Phát triển kết quả hard conjunction với nhãn dùng chung (Thm. B.7(c)) thành cầu nối tới composition đã triển khai; hiện thân bài chỉ nhắc nó lướt qua. Lựa chọn tốn công hơn: mở rộng Thm. B.7 thành một phát biểu toàn cục cho conjunction hai lớp, hoặc thử một sampler composition có điều kiện theo lớp đã huấn luyện.
9. [Contributions, tr. 2; caption Fig. 1; Table 1; §1] Định nghĩa ξ⋆, v̄ (hoặc dùng vφ,w), hard conditioning, identifying labels và positive priors trước lần dùng đầu tiên.
10. [§1, tr. 2; §6, tr. 8; abstract; Table 1] Rút các câu giới hạn phạm vi xếp chồng ở §1 và §6 xuống còn một câu ở mỗi nơi. Việc đổi Table 1 là do tác giả chọn, miễn là cả ba chế độ vẫn hiện rõ.
11. [§5.1, tr. 7–8] Ghi trong §5 một hai con số mà mỗi con trỏ S hỗ trợ (143/3841, các cặp exact-field của CIFAR-10, bảng hệ số), hoặc đưa chúng vào bản nộp.
12. [§5.2] Báo cáo trong §5.2 các tỉ lệ của ratio test và copy detection hiện nằm ở Table S9, kể cả tỉ lệ đứng sau nhận định phần lớn vẫn copy một ảnh.
13. [App. A.1, tr. 16 và 18; caption Fig. 4, tr. 20; chứng minh Thm. 4.4, tr. 51; Remark C.7, tr. 57] Sửa hướng trỏ hoặc xóa các câu trong phụ lục dẫn tới §5 cho nội dung §5 không có, và câu ở App. A.1 nhắc tới thí nghiệm linear-Gaussian.
14. [Tiêu đề] Nêu chế độ trong tiêu đề hoặc phụ đề, ví dụ under Positive Priors hoặc for the Exact Conditional Flow-Matching Target.
15. [Contributions mục 3; Thm. 4.2(a); Table 1] Viết lại mục 3 thành phần mở rộng của kết quả đã biết ở cường độ guidance cố định. Đánh dấu Thm. 4.2(a) tại w cố định là thu lại kết quả trước, và ghi công Jiang & Ma và Liu & Zuazua trong ô guidance của Table 1.
16. [Caption Fig. 2(c); §5.1] Thống nhất số cặp CIFAR-10: tám ở Fig. 2(c), hai mươi ở §5.1. Hoặc nêu tên cả hai tập và cách chọn mỗi tập.
17. [§4.2.2; hàng cuối Table 6] Trỏ §4.2.2 tới App. C.5, nơi có phác thảo chứng minh. Ở hàng cuối Table 6, dẫn Cor. 4.6 hoặc Prop. 4.5(c) cho giá trị 1.368 wc, thay vì Thm. 4.4.
18. [Impact Statement, tr. 9] Nói rằng cách đọc về tác hại của blend và về chu trình lẻ giả định adversary biết output nào là trung điểm, và trung điểm của cặp nào.
19. [Impact Statement, tr. 9] Nêu các tiền đề về tính chính xác (t → 1) và về việc trường hợp đó xảy ra, hoặc chuyển lập luận của App. SA.1 vào bản build này.
20. [Table 2, các hàng tam giác; caption Fig. 1(c)] Báo sai số chuẩn nhị thức cho các ô exact của tam giác. Cách khác là dùng cùng một tập nguồn cho Fig. 1(c) và Table 2, hoặc giải thích chênh lệch 1.6 điểm (41% so với 0.426).
21. [Abstract] (Cân nhắc.) Có thể thêm một mệnh đề vào abstract nói rằng không pipeline nào đã biết composition các nhãn positive-prior qua nhiều bản ghi. Hai reviewer không đồng ý ở điểm này: một người cho rằng abstract đã giới hạn phạm vi đúng. Hãy giải thích lựa chọn trong thư trả lời.
22. [§2, tr. 3] Đưa lập luận một dòng cho product of experts trong chế độ positive-prior, và nói nó không áp dụng dưới hard conditioning. Viết lại hoặc bỏ mệnh đề về toán tử AND, vì hiện chỉ App. SA.2 trong bản bổ sung hỗ trợ nó.
23. [Caption Fig. 1(d) và Fig. 2(c)] Ghi rõ đây là tính số dấu phẩy động, không được chứng nhận.
24. [§2] Dẫn mỗi công trình một mệnh đề:
    - các kết quả sớm về empirical optimum: Pidstrigach 2022; Yi et al. 2023; Li et al. 2023;
    - Vastola (2025);
    - Wu et al. (2024);
    - Skreta et al. (2025).
25. [§5.2 và Table 2] Thêm hàng đối chứng w = 0 và tỉ lệ exact trên cùng 2048 nguồn vào Table 2. Nếu không, chuyển các câu về mọi cường độ guidance và về từng seed tới chỗ có dữ liệu. Hiện velocity chuẩn khác 0 ở B = 3 (0.049 ± 0.088 và 0.051 ± 0.094), và chỉ Table S20 giải thích điều này.
26. [Impact Statement, tr. 9] Cạnh các median một lần truy vấn (0.93 ở h = 4, 0.15 ở h = 6), báo thêm số truy vấn kỳ vọng 1/p_i(y) hoặc xác suất thu lại trong n truy vấn, ví dụ n = 5000 như tấn công của Carlini et al. (2023). Nêu N và thang pixel của h.
27. [Impact Statement, tr. 9] Viết lại câu về label noise: nó làm giảm mức lộ của bản ghi được truy vấn nhưng làm tăng mức lộ của các bản ghi có nhãn gần đó.
28. [§5.2; §3] Định nghĩa trong §5.2 từng tiêu chí replication với ngưỡng và chiều đạt/trượt của nó, và thêm copy share (dạng chính xác và dạng có ngưỡng) vào phần thuật ngữ ở §3.
29. [Impact Statement, tr. 9] Liên hệ tác hại của blend với các tấn công instance encoding (InstaHide; Carlini et al. 2021) và với mô hình informed adversary (Balle et al. 2022).
30. [Impact Statement, tr. 9] Thay cụm nói nhiễu ở endpoint bị triệt tiêu khi lặp truy vấn bằng điều kiện clustering với ρ nhỏ, và dẫn tài liệu về Gaussian mechanism.
31. [Impact Statement, tr. 9] (Cân nhắc.) Có thể phát biểu, như một giả thuyết cho mô hình đã huấn luyện, hệ quả rằng các biện pháp giảm thiểu có tác dụng vì mạng không khớp target của nó. Devil's Advocate đọc đoạn này theo hướng ngược lại, tức là viết lại nó thành phát biểu chỉ về target. Tác giả chọn.
32. [Impact Statement, tr. 9; App. C.1] Ghi chú rằng phần chuyển sang latent diffusion trả về latent code huấn luyện, còn ảnh giải mã ra chỉ là bản tái tạo.
33. [Impact Statement, tr. 9] Thu hẹp câu về fixed-step sampling: nói nó không phải cách đáng tin để tránh blend, và nêu tên positive control duy nhất.
34. [§1] (Cân nhắc.) Có thể thêm hai câu bằng ngôn ngữ thường ở §1, giải thích only reweight và blend nghĩa là gì đối với việc copy.

## Câu hỏi cho tác giả

- Kết quả hard conjunction với nhãn dùng chung (Thm. B.7(c)) có đưa lên thân bài và mở rộng ra ngoài phát biểu cục bộ được không? Mọi nguồn ngoài các basin của tie có bị đưa tới một atom của lớp không, hay có phản ví dụ?
- Nhãn dùng chung (lớp hoặc text) có thêm nhiễu cũng cho prior dương. Chúng có rơi vào phạm vi §4.2 không? Có pipeline nào đã triển khai hoặc hợp lý mà ở đó chế độ blend positive-prior xuất hiện không, ví dụ super-resolution phân tầng có thêm nhiễu, composition qua hai đầu vào độ phân giải thấp?
- Ngoài đầu vào oracle đặt tại tie, có đại lượng quan sát được nào trên mô hình đã huấn luyện thay đổi hành vi tại wc, để kiểm ngưỡng trên một sampler composition học được không?
- Với Table 2: kiến trúc, ngân sách huấn luyện và số bước sampler là gì? Mạng lớn hơn hoặc huấn luyện lâu hơn ở B ≤ 2, không có đầu vào oracle, thì có còn trượt blend không?
- Fig. 1(c) và các hàng tam giác của Table 2 có tính từ cùng nguồn và cùng cutoff không? Nếu có, điều gì giải thích chênh lệch 1.6 điểm ở trung điểm cạnh?
- Tám cặp CIFAR-10 của Fig. 2(c) có là tập con của hai mươi cặp ở §5.1 không? Các cặp được chọn thế nào, và nn(z) = {a, b} có được kiểm trên toàn bộ tập huấn luyện cho từng cặp không?
- Trong Theorem 4.4(c), có bỏ được điều kiện mặt (face condition) khi mọi profile đều hyperbolic và G proper không? Hay có cấu hình nào mà một profile thoát ra vô cùng dọc theo một mặt?
- Trong so sánh product of experts ở §2, chế độ nào được nói tới: chỉ positive priors, hay cả hard labels? App. SA.2 chứng minh chính xác điều gì về toán tử AND?
- Xác suất adversary inpainting thu lại đúng ảnh đích trong n truy vấn dưới exact field là bao nhiêu? Đại lượng này có tính được cho U-Net CIFAR-10 đã huấn luyện không?
- Trong thiết lập CIFAR-10 có label noise, các atom có chứa nửa ảnh đã biết không? Điều này quyết định adversary có tự kiểm được bản ghi trả về hay không.
- Các trường hợp trượt ratio test (0.168 và 0.276) có tập trung ở những ảnh huấn luyện có bản gần trùng trong tập huấn luyện không?
- Với cách đọc chu trình lẻ, adversary có cần biết mỗi trung điểm thuộc cặp bản ghi nào không, và họ biết điều đó từ các điều kiện mình composition bằng cách nào?

## Phụ lục

### Cách chạy lần review này

Đây là review mô phỏng bằng AI, gồm năm vai reviewer tách vai: Journal-Fit Reviewer, ba peer reviewer (phương pháp và chứng minh; lĩnh vực diffusion và flow matching; privacy) và Devil's Advocate. Sau đó có một bước tổng hợp biên tập.

- **Hai lượt cho mỗi vai.** Mỗi vai chạy lượt cam kết tiêu chí khi chưa xem bài, rồi lượt đọc bài. Hai lượt chạy trong hai context riêng.
- **Provenance.**
  - Các vai được tách và context tách trong panel này.
  - Việc các vai có thấy output của nhau không là chưa rõ: các vai đã liệt kê tên file trong thư mục làm việc, nhưng kiểm transcript cho thấy không vai nào mở file của vai khác.
  - Cả năm vai dùng cùng một họ model và một nhà cung cấp, nên lỗi của chúng có thể tương quan.
- **Lưu ý khi dùng thư này.** Thư này để đọc. Re-review hay revision coach sẽ dùng Editorial Decision Package, không dùng thư này.

### Giới hạn của lần review này

- **Không thay reviewer thật.** Review do AI mô phỏng và chưa được hiệu chỉnh theo reviewer con người.
- **Phần đã đọc và chưa đọc.**
  - Đã đọc toàn bộ PDF nộp 67 trang: thân bài, tài liệu tham khảo và phụ lục.
  - Không đọc bản mở rộng trong supplementary material và code archive, vì chúng không được đưa cho panel.
  - Vì vậy 34 câu trong bài dựa vào các mục có tiền tố S chỉ được đánh giá theo những gì bản nộp tự báo cáo. Ngoài ra có 7 câu không trỏ tới mục S nào nhưng cũng không kiểm được trong bản nộp: các con số 0.93/0.15 và positive control RK4 ở Impact Statement, thí nghiệm linear-Gaussian ở tr. 16, các câu dẫn tới Section 5 ở tr. 16, 18, 19 và Remark C.7.
- **Lớp text.** Với các trang hai cột, lớp text của PDF bị cắt ở khe giữa hai cột, nên chữ của bảng và hình chiếm cả bề ngang có thể bị cắt. Các reviewer gặp chỗ đó đã kiểm lại trên ảnh trang.

### Tóm tắt từng reviewer

- **Journal-Fit Reviewer** (đề xuất Major Revision, độ tin 4): ngưỡng chính xác, quy tắc dấu và phép thử phổ là một lõi mới đáng tin và hợp với ICML. Nhưng ý nghĩa với người đọc được khẳng định hơn là lập luận, và 8 trang thân bài quá nén, dựa vào một bản bổ sung chưa được review.
- **Reviewer 1, phương pháp và chứng minh** (Minor Revision, độ tin 4): mọi bước chứng minh đã kiểm trong Phụ lục B–E đều đúng, và các giá trị tính lại khớp với bài. Các điểm yếu là lỗi build và lỗi báo cáo: câu tự nhận đầy đủ, chứng nhận sink, protocol vắng mặt, nhãn cũ, tiền đề privacy và sai số Monte Carlo.
- **Reviewer 2, lĩnh vực** (Minor Revision, độ tin 4): định nghĩa, ghi công và phân định với công trình gần nhất đều chính xác, và P₀ tái lập được. Hiện tượng blend chưa có đối ứng đã triển khai, và còn các lỗ hổng về ghi công, trích dẫn và tính nhất quán số liệu.
- **Reviewer 3, privacy** (Minor Revision, độ tin 3): cách đọc privacy được giới hạn cẩn thận vào regression target. Tuy vậy, bài đánh giá thấp mức lộ khi lặp truy vấn, bỏ sót mức lộ của bên thứ ba, chưa định nghĩa tiêu chí replication trong thân bài, và chưa liên hệ với tài liệu instance encoding và differential privacy.
- **Devil's Advocate** (chỉ nêu phát hiện, không đề xuất): không có thách thức nghiêm trọng nào chưa giải quyết. Phản biện mạnh nhất là kết luận chính phân loại một giới hạn kỳ dị (t → 1, h cố định), và giới hạn đó dễ vỡ khi chuyển sang mô hình đã huấn luyện, sang h nhỏ, và sang thực tế triển khai. Ba vấn đề lớn:
  - thứ tự giới hạn, đã ghi cạnh thay đổi số 2;
  - khẳng định về sampler đã huấn luyện gần như hiển nhiên đúng;
  - tiền đề loại trừ nhãn dùng chung có thêm nhiễu chưa được chứng minh.

### Kiểm tra phụ

Các kiểm tra phụ dưới đây không đổi quyết định, và phần thân của thư không lấy gì từ chúng.

- **Tài liệu tham khảo đề xuất:** cả 19 tài liệu mà Reviewer 2 và Reviewer 3 đề xuất đều có trong chỉ mục thư mục học. Điều này không chứng minh chúng hỗ trợ đề xuất.
- **Đối chiếu khẳng định của reviewer:** agent đánh giá xét 30 nhận xét và đánh dấu 4 nhận xét mâu thuẫn với chính bài, với câu trích đã qua kiểm tra của script. Thêm một nhận xét bị đánh dấu sai, nhưng câu trích của nó không qua kiểm tra nên không được tính.
- **Retraction:** không chạy, vì đây là kiểm tra tùy chọn và không được yêu cầu.
- **Từ viết tắt:** script liệt kê các từ viết tắt chưa định nghĩa hoặc định nghĩa lại, như CIFAR, SF, PN, PL, MCMC. Phần lớn là chữ viết hoa trong tiêu đề hoặc tài liệu tham khảo.

### Bảng đối chiếu mục

| Mục | Mã trong hồ sơ |
|------|------------|
| 1 | R1 |
| 2 | R4 |
| 3 | R2 |
| 4 | R3 |
| 5 | R5 |
| 6 | R6 |
| 7 | R7 |
| 8 | S1 |
| 9 | S2 |
| 10 | S3 |
| 11 | S4 |
| 12 | S5 |
| 13 | S6 |
| 14 | S7 |
| 15 | S8 |
| 16 | S9 |
| 17 | S10 |
| 18 | S11 |
| 19 | S12 |
| 20 | S13 |
| 21 | S14 |
| 22 | S15 |
| 23 | S16 |
| 24 | S17 |
| 25 | S18 |
| 26 | S19 |
| 27 | S20 |
| 28 | S21 |
| 29 | S22 |
| 30 | S23 |
| 31 | S24 |
| 32 | S25 |
| 33 | S26 |
| 34 | S27 |
