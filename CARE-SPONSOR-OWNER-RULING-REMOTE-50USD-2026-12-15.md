# Care Sponsor — Owner ruling: remote-only, US$50 all-in

**Ngày:** 15/12/2026 (Arkansas) · **Status:** HOLD — chưa nộp; quyết định phạm vi, không phải lệnh publish hoặc submit.

## 1. Decision / closing condition

Owner: “những mục nào yêu cầu chi tiền nhiều hơn $50 ( total) hoặc phải bỏ thời gian của anh đi làm thực tế khảo sát tận nơi thì chúng ta bỏ qua . Chấp nhận điểm trừ”.

Áp dụng đường B tinh gọn của Independent Audit: tối đa hóa **bằng chứng kỹ thuật, độ tin cậy, UX và video** bằng năng lực rảnh, làm từ xa. Chấp nhận mất điểm Impact & Viability do không có pilot/khách trả tiền thật. Không đặt kỳ vọng thắng hoặc điểm số chắc chắn. $50 là **trần tổng cộng dự án** đến hết judging, không phải $50 mỗi hạng mục, không phải hạn mức mặc nhiên được phép chi. Mục tiêu chi phát sinh $0; khoản từ $5 cần Owner duyệt riêng và tổng không vượt $50. Không đụng other projects.

## 2. Context / difference from independent review

| Việc | Quyết định |
|---|---|
| Shelter pilot, LOI, site visit, phỏng vấn staff tận nơi, thu data camera thật | **PARK**. Không làm để dự thi; chấp nhận điểm trừ. Không giả bằng chứng hoặc xin Owner đi. |
| Thuê GPU, mua camera, AprilTag, thiết bị điện năng, thuê người khảo sát, trả phí tuyển mẫu | **PARK**. Không mua; no paid compute. |
| Khảo sát người dùng | Không tổ chức khảo sát hoặc đòi Owner tuyển người. Dùng nghiên cứu/public precedents từ xa; WTP thực tế chưa đo. Chỉ khảo sát miễn phí online nếu có phương pháp hợp lệ, không cần công Owner và có phê duyệt riêng cho outreach; không đặt làm đường găng. |
| Chạy model/eval, QA, source, writeup/video | **KEEP** cho bản cải thiện trước khi nộp: làm CPU/nguồn mở/tài nguyên miễn phí. Không sửa bản public khi chưa được Owner cho phép. |
| iPhone Safari | Em tự QA desktop/mobile emulation; nếu cần thiết bị thật, một lần test từ xa rất ngắn do Owner tự chọn khi thuận tiện; nếu không, ghi UNVERIFIED. Không yêu cầu khảo sát tại chỗ. |
| Pilot thương mại, payment thật, production camera, backend bảo mật thực | **PARK sau cuộc thi**, không biến prototype thành sản phẩm production. |

## 3. Binding work packages (thứ tự ưu tiên)

| Gate | Việc và acceptance evidence | Chi phí tăng thêm |
|---|---|---:|
| G0 — P0 | Đọc lại live Rules nếu truy cập được. Xác minh eligibility, deadline, category, license, manual-labeling và yêu cầu media; không chấp nhận điều khoản mới hoặc nộp. Sửa bản nội bộ README đúng trạng thái draft/public demo/Notebook successful, reproduce trong env sạch, thêm lệnh chạy test từ root. Audit lại raw events; khai cats detector miss 0 detection/48 frames, puppies 22 detections/48 frames, 22/22 held (7 overlap, 9 uncertain, 6 low confidence); không gộp thành 2 test reject thành công. | $0 target |
| G1 — DS / test | Mở rộng clip được cấp phép từ nguồn ngoài, tập enrollment/dev/test độc lập, dữ liệu giữ kín dưới quyền sử dụng hợp lệ. Mục tiêu ≥6 cá thể, ≥120 sự kiện thực sự độc lập, ≥40 untouched; nếu không đủ điều kiện ghi số thật, không gắn nhãn thủ công bị cấm. B0 tag / B1 histogram / B2 embedding thử trước khi quyết định; chỉ giữ B2 nếu tăng chất lượng trên untouched data, có license hợp lệ và không phá CPU cost. Stress track, occlusion, same-color, cross-background, composite 4/6/10/15/20 nếu đủ input; đo thật số detected/accepted/wrong/held, fps; không biến frame liền nhau thành sự kiện độc lập. Khoảng tin cậy chỉ khi thiết kế thống kê phù hợp. Khi thiếu mật độ thật, report synthetic + queue simulation rất rõ. | $0 target |
| G2 — UX/impact/cost | Chụp ảnh bản web hiện hành, fresh-input + unknown/hold, A/B mock, adopt/tag reuse, hủy, mobile layout, error state, privacy/welfare. BM cho nhãn chính nếu đủ thời gian (không machine-translate claim pháp lý bừa). One-page welfare policy + staff walkthrough + allocation / phí + scenario 1.000 MAU; nhãn assumption cho conversion, staff time, electricity, hardware lifetime. Không gọi payment provider hợp lệ nếu chưa xác minh. Đo throughput CPU; software power proxy nếu có phương pháp; không gọi là watt đo tại ổ cắm. Phân tích sensitivity 8/14/24h, coverage, review 10/50/100%. | $0 target |
| G3 — Presentation | Làm video mới 2:30–2:50, tiếng Anh, captions, thuyết minh miễn phí/chỉ nếu nghe tự nhiên; demo thật, ca HOLD, kết quả v2, mô hình tiền và limitations. Nếu không có audio đạt chuẩn, ưu tiên caption/readability. Viết lại ≤1.500 words, chính xác count và facts, đủ rubric; không claim shelter/donor/pilot/production. Giữ 92s hoàn nguyên, upload mới và cập nhật link khi Owner phê duyệt. | $0 target |
| G4 — Audit/ship | Rerun notebook CPU và tests; pin source/asset hashes, QA links từ phiên logged out, browser/phone thực nếu có; tất cả tài sản audit. Owner duyệt diff và quyết định nộp. Mục tiêu không muộn 29/01/2027 nếu hoàn thành; feature freeze 01/02/2027. | $0 target |

**Stop rule:** đơn giản hóa ngay khi workload/chi phí đe dọa ưu tiên chính; không xin tiền vượt $50, không mua máy, không sử dụng resources reserved for other projects, không tiếp tục nếu thiếu quyền dữ liệu. Không đợi pilot để ship. Không nâng claim nhờ số synthetic. Bỏ B2 nếu chi phí/độ chính xác không tốt hơn B1, bỏ localization trước nếu thiếu thời gian. Không nộp trước khi Owner duyệt.

## 4. Evidence / scoring decision

- Independent audit do Owner cung cấp: 63/100 là **điểm tự chấm**, đường B 78–84 là estimate, không phải score hoặc khả năng thắng từ organizer. Không dùng trần điểm giả định làm KPI cam kết.
- Raw events v0.1 kiểm tra lại trong lượt này: unknown cats 48 frames, 0 detections; unknown puppies 48 frames, 22 detections và 22 held: overlap 7, appearance uncertain 9, low detector confidence 6. **PASS** cho phát hiện audit; không chứng minh detector robust ở cats. 
- Owner đã tham gia và chấp nhận thể lệ (Owner xác nhận) nhưng **chưa nộp bài**. README phải phân biệt joined, publicly deployed, successful Notebook, unsubmitted draft. Không xóa thông tin "not yet submitted" vì đó vẫn đúng.
- Điểm ưu tiên: DS 30%, UX 20%, Cost 10%, Presentation 10%; tất cả cùng phục vụ Impact 30% trong giới hạn evidence. Chấp nhận impact gap; không gọi interview/LOI/sponsor là đã thực hiện. Không đánh đổi trust để lấy thêm điểm.
- Bản Kaggle, video 92s, repo, release v0.1, writeup 1.327 từ và audit ZIP hiện hữu giữ nguyên, không bị ghi đè trong lượt lập ruling.

## 5. Acceptance walk

1. Owner mở ruling, thấy cap $50 cumulative, outreach/site visit parked, no submit.
2. Đối chiếu mỗi công việc giữ lại với output đo/ghi rõ limitation; công việc có chi phí không tự động được duyệt.
3. Trước mọi release mới, xem diff, license, benchmark, kết quả test và link mới. Nếu không đạt, giảm scope/giữ v0.1.
4. Trước nộp, Owner tự kiểm hồ sơ và ra lệnh cụ thể. HOLD vẫn có hiệu lực; không có biên nhận dự thi.

## 6. Hard limits & open items

- Không đi field survey hoặc yêu cầu Owner đến shelter, không thí nghiệm với động vật thật, không liên hệ người ngoài nếu chưa duyệt, không real donations/payment, không tốn hơn $50 total, không chạm proprietary code/compute. 
- **Owner:** phạm vi và cap đã chốt; chưa cho phép submit, chưa có lệnh publish bản sửa mới. 
- **Anne/engineering:** có thể đề xuất chuẩn bị nội bộ theo thứ tự G0–G4 khi được giao; không xem ruling này là chứng nhận hoàn tất các việc trong bảng.
- **Unverified:** đáp ứng dataset độc lập, chất lượng ReID, khả năng Safari thiết bị thật, mọi hiệu quả/chi phí production, category stacking; kiểm official rules trước khi kết luận. Tất cả là mục tiêu kiểm tra, không phải kết quả.
