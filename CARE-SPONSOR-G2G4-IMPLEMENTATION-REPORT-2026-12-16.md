# Care Sponsor v0.2 — báo cáo hoàn tất phạm vi nội bộ & hồ sơ audit tiếp theo
**Ngày Arkansas: 16/12/2026. Quyết định: HOLD — không nộp.** Phạm vi G2–G4 và các cải tiến G1 có thể thực hiện từ xa đã được làm thành một ứng viên nội bộ chạy thật, không chỉ một kế hoạch. **PASS** cho candidate, kiểm thử local và gói audit; **BLOCKED** cho release/publish/submit, vì Owner chưa cho phép. Không coi đây là chứng nhận thắng cuộc hoặc production-ready.

## 1. Mục tiêu, thể lệ và ranh giới
PetFinder.my AI Fur Good yêu cầu hệ thống gây quỹ số hoạt động được, AI/ML thật, giám khảo thử input mới, Notebook public tái lập, Writeup ≤1.500 từ, cover/screenshots, YouTube ≤3 phút, demo live qua judging, chi phí và số tiền kỳ vọng trên 1.000 người dùng. Rubric: DS 30, Impact 30, UX 20, Operating Cost 10, Writeup/Video 10; Top 100 sàng lọc bằng video. Main prizes $20k/$10k/$5k, ba category $5k; khả năng 1 đội lấy nhiều category chưa xác minh. Owner đã joined/accepted; chưa submit. Đọc lại biên bản Rules ngày 15/12 đính kèm, không tự tuyên bố đã xác minh live hôm nay. Hạn 28/02/2027 23:59 UTC (17:59 CST); organizer có mốc entry/merger 21/02; đã joined. Freeze 01/02/2027 giữ nguyên. Trần tổng chi dự án $50; **chi mới trong lượt này $0** (không phí model/API/GPU/video/dịch vụ, không mua thiết bị); tổng lịch sử theo owner ledger, chưa đối soát billing ngoài phạm vi này. Không mượn paid GPU service/other projects, không đòi Owner đi khảo sát hoặc liên hệ ai, không làm giao dịch thật.

**Hai tính năng duy nhất:** (1) Clip camera AI của đúng pet, silent, staff duyệt trước khi xem; (2) Daily Treat & Play theo lịch 12:00 và 17:30 giờ Malaysia. Monthly sponsorship share; nhiều người tài trợ cùng pet, nhiều pet có giảm giá, khi adopted thì kết thúc gói cũ, người dùng tự chọn pet mới hoặc cancel. Giá do shelter quyết định. Không voice, game, commerce/logistics, remote feeder hay AI LLM. Chăm sóc cơ bản cho mọi pet là vô điều kiện. Chỉ ghi nhận extra treat/play phù hợp sức khỏe; không bịa rằng pet không được ăn.

## 2. Kết quả kỹ thuật trước và sau
B0 gần tray vs B1 visual histogram/continuity. V0.2 thêm kiểm tra loài và open-set (distance 0,22; margin 0,20, so với 0,52/0,07). Đóng băng threshold trước khi chạy bộ ảnh mới. Không thêm embedding chưa đo. Thật sự chạy NanoDet ONNX CPU; motion là proxy lựa chọn highlight, không nhận diện biểu cảm hoặc yawn/play.

| Bằng chứng | Trước G0G1 | Candidate v0.2 | Trạng thái |
|---|---:|---:|---|
| Room source-slot proxy | tray sai 43/72; guard 0/65, phủ 65/78 | tray sai 43/72; strict 0 sai/20 nhận; phủ 20/78 = 25,6% | PASS proxy, coverage giảm |
| Later same-source | tray sai 11/31; guard 0/28, phủ 28/40 | tray sai 11/31; strict 0 sai/11 nhận; phủ 11/40 = 27,5% | PASS proxy, không independent |
| 4 clip lạ đã xem (development) | 26/185 accepted vào 2 profile cũ, 1 highlight | 0/185, 0 highlight | PASS diagnostic, không held-out |
| 10 ảnh nguồn mới CC BY 4.0 (khóa trước test) | 4/13 unexpected accepted | 0/13; 9 ảnh có candidates, 1 ảnh detector miss | PASS diagnostic, không identity registry |
| Unknown cats | 0 detections/48 frames | 0 detections/48 frames, chưa thử reject | FAIL detector coverage |
| Unknown puppies | 22/22 candidates held | 22/22 held | PASS đúng trên proposals, không toàn bộ clip |
| NanoDet+guard 10/15/20 tile | đo trước, copy 2 nguồn | 14,41 / 13,23 / 10,77 fps, p95 71,68 / 83,11 / 105,15ms; 0 accepted | PASS stress, FAIL khả năng cung cấp clip |
| API local | 13+ kiểm thử cũ | 40/40 PASS (mock session) | PASS |
| Browser Chromium | bản cũ | 20/20 PASS, không JS exception; 39 room frames, 19 upload frames | PASS desktop + mobile viewport |
| Python-hosted UI smoke | — | 4 checks PASS | PASS |
| Notebook | public v1 cũ | cả 7 code cells chạy local, không lỗi | PASS local; Kaggle v0.2 BLOCKED |

Nguồn: `care-sponsor/results/benchmark.json`, `room_events.json`, `holdout_events.json`, `source_challenges.json`, `fresh_sources.json`, `density.json`, `density_frames.csv`; raw logs và hash khóa trước eval trong evidence. Python 3.12, OpenCV 4.10.0, 2 CPU threads; tốc độ máy này không bảo đảm máy khác. Density là lặp hai cá thể, 12 frame ở mỗi mật độ; không phải 10–20 cá thể thật. Detector miss tách khỏi held. Không CI vì frame tương quan và ground truth vị trí synthetic, không đủ events độc lập. Lỗi loài: Noor bị model đoán là dog nhiều frame; policy thận trọng HOLD thay vì làm lộ clip; một highlight Luna, không Noor. Có khả năng color descriptor học nền. Không chứng minh zero error/zero privacy leakage.

**Các điều kiện G1 không đạt:** 120 events độc lập/40 untouched; kiểm chứng cross-background cùng cá thể; B2 learned embedding; các lỗi occlusion/similar-color có nhãn độc lập. Bỏ trong giới hạn round này thay vì đo giả hoặc làm tune trên test. Mười ảnh nguồn mới không thay thế benchmark sự kiện. Không claim complete ML validation, real distinct-pet density, live capacity hay semantic emotion/action classification.

## 3. G2 sản phẩm và impact: đã làm
- **Staff review gate:** staff thấy candidate; cần đánh dấu đúng identity và không có pet/người khác; approve mới tạo replay được view; HOLD/revoke thu hồi replay cho cả A/B. Không dùng low confidence để tự gửi clip. Không gắn fresh-input diagnostics vào profile sponsor, không cấp replay khi payment fail hoặc khi chưa approve. Phân quyền role là simulation; source/browser tĩnh vẫn có thể download trực tiếp, không phải security. Không thể thu hồi bản clip đã tải.
- **Adoption & lifecycle:** mô phỏng đóng mọi renewal gói pet cũ, thu hồi quyền, reuse tag cho record mới, không kế thừa clip/subscription. Giữ giá đã đồng ý cho pet còn lại.
- **Treat & Play:** hai giờ cố định, staff record/mark unsuitable, số tài trợ tách chăm sóc đã ghi, no voice. Thông điệp tích cực, không guilt. Chính sách một trang `WELFARE-AND-STAFF.md`.
- **UX:** ảnh chụp 9 màn hình từ bản static đang chạy local, gồm mobile emulation, pending, review, care, approved, adopt, fresh, kinh tế. `browser-test-v2.json` liệt kê từng test. Browser client inference actual, local fresh upload; Python fresh sample test 19 sampled frames, 2 isolated highlights. Browser sample 19 frames, 1 isolated highlight, không uncaught errors. Actual iPhone/Safari và Bahasa Melayu chưa làm (chấp nhận trừ điểm; không kéo Owner vào).
- **Impact research remote:** PAWS pet sponsorship và SPCA Selangor monthly giving là tiền lệ (không phải đối tác). Không survey, LOI, staff interview, pilot, donor, khoản tiền thật, conversion/WTP. Không claim được shelter đồng ý. 
- **Money path:** shelter nhận từ PSP-approved merchant, phí minh bạch, không custody platform. Billplz Auto-Deduct list-price 2,3%+RM1,25 per successful charge; approval, điều khoản và net payment rail thực tế UNVERIFIED. Nguồn https://www.paws.org.my/ ; https://www.spca.org.my/ ; https://www.billplz.com/pricing . 

## 4. G2 cost: mô hình đủ cho audit, chưa deployment
**Technology target = $1/pet-month, không phải cam kết.** Camera giả định $50 + compute $300 mỗi camera dùng 36 tháng; 25W * 14h/ngày * 30 ngày * $0,15/kWh = $1,575/tháng; cộng $1 allocation/network/hosting. $12,297/camera-month trước staff/payments/care. 2/5/10/20 pet/cam = $6,15/$2,46/$1,23/$0,61/pet/month; cần ≥13 pet trên một thiết bị để vượt mục tiêu toán học $1, **chưa thử thật**. $0 là phí API/host của bản local, không đồng nghĩa zero total system cost. 8/14/24h; 4 occupancy, 4 conversion, 3 review incidence = 144 scenario; 36 camera/lifetime sensitivity. Giả định 0,5MB approved clip, 7 ngày retention cho 100 pet = 350MB, 5 views/MAU = 2,5GB egress/tháng; raw video giữ local. Không đo điện, lifetime, staff salary/time, network. Không mua camera/tag/meter. Review 45s ở RM10/h là minh họa; **100% clip được đề xuất đều review**, fraction chỉ tỷ lệ pet-day tạo proposal.

| 1.000 MAU, 100 pets, 10 pet/camera, 14h, 50% pet-day proposals | 2% sponsors | 20% sponsors |
|---|---:|---:|
| Sponsors | 20 | 200 |
| Gross RM20/share | RM400 | RM4.000 |
| Fee | RM34,20 | RM342 |
| Tech | RM514,02 | RM514,02 |
| Staff review | RM187,50 | RM187,50 |
| Còn lại trước care | **−RM335,72** | **RM2.956,48** |

Với 2 pet/camera và conversion 2%, còn lại −RM2.391,82; với 2 pet và 35% (3,5 shares/pet bình quân) còn RM3.643,88; 20 pet và 35% còn RM5.956,99. Mọi số là scenario, không phải forecast/hứa lợi nhuận; giá minh họa RM20, tỷ giá giả định RM4,18/USD. Care thực tế, thuế, bảo trì, thay thế, discount và contingency chưa đo. Mục tiêu funding ≥10× chi phí tech chỉ là đích, không đạt mọi kịch bản. `economics.py`, `results/economics.json`, CSVs và giao diện calculator cùng công thức; QA so khớp 2 kịch bản. 

## 5. G3 video + Writeup
- **Motion video 160s, 1280×720, H.264, 24fps**, gồm 10 cảnh (real UI screenshot + actual processed crop moving + caption), English captions, bản silent. Không mua voice; không dùng giọng robot miễn phí kém tự nhiên; còn thiếu English VO đạt chuẩn, công khai là điểm trừ. Không dùng video v0.1 thay cho candidate. `video-timeline.json`, `video-probe.json`, `video-decode.log` trong evidence. Cover mới và 9 screenshot có thật. 
- Writeup tiếng Anh v0.2 khoảng 1.216 whitespace-delimited words, <1.500. Bám rubric, claims đúng evidence, model thật, sources, local adaptation, limitation, category Budget Deployment & Premium Feature. Không claim Community Engagement pilot.
- Tài sản cũ giữ nguyên. YouTube Unlisted 92s lịch sử: https://youtu.be/KhAcMzrA4Cc . Chưa upload video 160s, không dùng URL cũ để mô tả là video mới.

## 6. G4 audit / release control
PASS: local rerun, 40 API, 20 browser, 4 UI smoke, 7 notebook code cells, raw plots/CSV/tests, source and media provenance, new Writeup và demo video, cover/screenshots, SHA256 manifest, source diff và changed file hashes từ G0G1 / bản static v0.1. 
UNVERIFIED: QA mới trên public/logged-out links v0.2 (vì chưa có), actual Kaggle run v0.2, physical Safari, real payment, real deployment. Biên bản prior Rules và prior public asset link ở `RULES-VERIFICATION.md`, `RELEASE-CHECKLIST.md`. HTTP probes v0.1 nếu truy cập được chỉ xác nhận status; không khẳng định content/playback. Không thay đổi live repo/demo/draft/video/notebook, không publish, không submit.

## 7. Hồ sơ audit và acceptance walk
1. Đọc file này, owner ruling, release checklist. Xác nhận chi phí mới $0, phạm vi remote-only, HOLD.
2. Verify `SHA256SUMS`: `sha256sum -c SHA256SUMS` trong root archive. Xem `CHANGED-FILES.json` và `SOURCE-CHANGES.patch`; thay đổi binary được hash, không có patch binary.
3. Chạy từ `care-sponsor/` theo README: benchmark, tests, source challenge, fresh photo, density, economics, notebook. So lại các số mục 2/4. Kết quả thời gian thay đổi.
4. Serve `browser/` tại localhost, chạy acceptance walk: sponsor Luna -> AI candidate pending -> staff approve/revoke -> sponsor A/B -> adopted/new pet -> upload diagnostic -> calculator. Xem screenshots/test output. 
5. Xem video 160s + Writeup; kiểm tra video chỉ claim proxy và không VO; đối chiếu mọi con số. 
6. Audit độc lập mới đánh giá. Nếu Owner duyệt, mới release đồng bộ GitHub, Pages, Kaggle notebook, YouTube mới và draft; cuối cùng Owner ra lệnh submit riêng. Không tự thắng/điểm tự chấm. Điều kiện chưa đạt được khai rõ, không dùng số 88–93 giả định làm điểm thực tế.
