# Care Sponsor — Báo cáo thi công G0/G1 và bàn giao audit
**Ngày:** 15/12/2026 CST (Arkansas) · **Status: HOLD — chưa submit, chưa publish bản sửa.**
**Kết luận đầu tiên:** G0 sửa lỗi tài liệu/reproduce và đọc rules đạt. G1 đã mở rộng benchmark thực, tái lập model và phát hiện **FAIL về generalization với pet lạ**. Không chứng nhận an toàn phát clip tự động; chưa đạt bộ test độc lập 120/40. Bản nội bộ này là đầu vào audit tiếp theo, không được dùng như bằng chứng thắng giải hay bản sẵn sàng triển khai thực tế.

## 1. Phạm vi và quyết định của Owner
Owner: bỏ mọi mục cần tổng > US$50 hoặc phải đi thực địa; chấp nhận điểm trừ. Thực hiện từ xa, không outreach/khảo sát người dùng, không mua camera/AprilTag, không paid GPU service/thuê GPU, không thanh toán thật. Chi phí phát sinh đã thực hiện trong lượt này: **$0** (không có giao dịch, dịch vụ trả phí hoặc hardware). Tổng lịch sử chi dự án không được kiểm toán từ tài khoản tài chính trong lượt này. Không sửa tài sản công khai hoặc nộp Kaggle. other projects vẫn ưu tiên; freeze 01/02/2027, mốc nộp sớm 29/01 chỉ nếu Owner duyệt.

## 2. Kết quả theo hạng mục
| Gate | Status | Bằng chứng / hạn chế |
|---|---|---|
| G0 đọc live rules/Overview | PASS | Đọc trực tiếp trong phiên Kaggle: đã chấp nhận rules, draft ready, chưa nộp. Mục 3. |
| G0 kiểm checksum v0.1 | PASS | 56/56 file gốc; SHA-256 ZIP gốc 738f0cfc0eb9f83e03c5d2c22878b7024a6452ef8eaf5cbff7f793aff872bf52, không ghi đè. |
| G0 sửa README | PASS | Phân biệt joined/public v0.1/draft vs chưa publish bản mới; lệnh test trực tiếp chạy cả từ root và thư mục cha. |
| G0 correction unknown-cats | PASS | 0 detection/48 frames, không có phép thử reject; puppies 22/22 held. |
| G1 baseline CPU | PASS trên fixture | 65/65 và 28/28 accepted đúng source slot; không phải ID accuracy ngoài đời. |
| G1 ablation | PARTIAL | B0 tray, B1 appearance chưa áp guard, B1 có guard; chưa có B2 học embedding hợp lệ trên untouched set. |
| G1 source challenge | FAIL về generalization | 4 clip mở mới; 26/185 candidates khớp nhầm giả định với 2 profile cũ, 1 highlight; 193 frames tương quan, không phải 193 sự kiện độc lập. |
| G1 density | PASS chạy stress, FAIL nếu coi là readiness | 2/4/6/10/15/20 tiles, chỉ 2 source ID lặp lại, chưa test 10–20 distinct pets; phát hiện 6 ambiguous accepts. |
| G1 ≥6 cá thể / ≥120 sự kiện / ≥40 untouched | UNVERIFIED/BLOCKED | 2 known fixture IDs + 4 nguồn lạ danh nghĩa; không có bảng registry độc lập chứng minh sáu cá thể và 120 sự kiện. Không gán nhãn tay competition test. |
| G1 API | PASS 14/14 | Hai lần chạy, upload phải thật sự thành công, 19 frames/2 diagnostic highlights; invalid video trả 422; simulation auth only. |
| G1 notebook | PASS local, UNVERIFIED Kaggle revision | Sáu code cells đều chạy và có outputs. Notebook Kaggle v1 public trước đó 402,6s vẫn nguyên; bản mới chưa chạy trên Kaggle. |
| G2/G3/G4 | NOT STARTED | Cần cải thiện product documentation, QA screenshot thật, economics, video có narrative, re-run public Notebook, release audit. |

## 3. Quy định cuộc thi được đối chiếu trực tiếp
- [Rules](https://www.kaggle.com/competitions/petfinder-ai-fur-good/rules) và [Overview](https://www.kaggle.com/competitions/petfinder-ai-fur-good/overview) đã đọc toàn bộ trong browser, không thay đổi bất cứ trạng thái nào. Mục tiêu: hệ thống fundraising digital có DS/ML thực, fresh inputs, đường tiền rõ, chi phí thấp.
- Trọng số: DS/Modeling 30, Impact/Viability 30, UX 20, Operating Cost 10, Writeup/Video 10. Từng mục chấm 0–4 rồi nhân tỷ trọng. Video lọc Top 100 trước vòng kỹ thuật.
- Một team tối đa 5, một bài. Writeup ≤1.500 words, cover, **product screenshots bắt buộc**, YouTube ≤3 phút, public notebook tái lập, public system qua kỳ judging, public GitHub nếu code nằm ngoài notebook, chi phí /1.000 users vs funds raised, nói rõ payment giả lập.
- Hạn cuối 28/02/2027 23:59 UTC (17:59 CST Arkansas), organizer index riêng có entry/merger 21/02. Kaggle overview không ghi mốc riêng; đã tham gia.
- Pool $50k: Main 20k/10k/5k, ba Category 5k. Main + Category được phép; multiple categories chưa xác minh, không giả định mức thắng tối đa hơn $25k.
- Rules B.4/B.5/B.6/C.4(b)/C.6: không redistribute competition data, không scrape/query live PetFinder, OSS license code và CC BY 4.0 docs, media/model license giữ nguyên, không dùng hand-labeled competition validation/test data nếu không được cho phép. Dùng nguồn Wikimedia có CC BY 4.0; không dữ liệu competition.
- Xem chi tiết trong RULES-VERIFICATION.md. Không đưa quy định/score tự chấm thành cam kết.

## 4. Kết quả đo và lỗi mới

### 4.1 Composite ban đầu — CPU tái lập
| Cảnh | Frames / pet-frames dự kiến | B0 tray sai / tổng | B1 appearance sai / có ID (trước guard) | Guard sai / accepted | Coverage đúng |
|---|---:|---:|---:|---:|---:|
| room | 39 / 78 | 43/72 | 0/71 | 0/65 | 65/78 = 83,3% |
| later slice | 20 / 40 | 11/31 | 0/31 | 0/28 | 28/40 = 70% |

Cùng hai cá thể và nền; slot truth sinh từ composite, không đo localization/privacy. Hai highlight mỗi cảnh. B1 chỉ là output nearest-neighbor qua threshold/margin, trước confidence, overlap, continuity, duplicate guard; các mẫu số khác nhau. Không tuyên bố guard tăng tỷ lệ accuracy trong fixture (B1 đã 0 lỗi source-slot), nhưng số held chứng minh kiểm tra hoạt động. CPU pipeline end-to-end 8,93 và 8,17 fps ở lần notebook chạy cuối; lần chạy đầu 8,65 và 9,21 fps. Không dùng làm benchmark hardware shelter. Các lần chạy có workload khác; thời gian không phải chuẩn hardware.

### 4.2 Unknown baseline — sửa cách diễn giải
| Clip | Frames | Animal candidates | Held | False accepts quan sát |
|---|---:|---:|---:|---:|
| cats | 48 | 0 | 0 | 0, không có phép thử reject |
| puppies | 48 | 22 | 22 | 0 |

Puppies: 7 overlap, 9 appearance uncertain, 6 low confidence. Dữ liệu này không chứng minh generalization.

### 4.3 Bốn source mới — lỗi quan trọng
| Source (CC BY 4.0) | Sampled frames | Candidates | Held | Accepted vào 2 ID cũ | Highlights |
|---|---:|---:|---:|---:|---:|
| Black/white cat (Abujoy) | 52 | 105 | 105 | 0 | 0 |
| Larry (Trougnouf) | 48 | 0 | 0 | 0 | 0 |
| Batumi dog (Vitaly Zdanevich) | 48 | 14 | 8 | 6 | 0 |
| Tonkinese (Nesnad) | 45 | 66 | 46 | 20 | 1 |
| **Tổng** | **193** | **185** | **159** | **26** | **1** |

26/185 = 14,1% unexpected accepted **conditional on candidates**; nguồn được xác định là độc lập theo tác giả/clip chứ không có registry ID chứng thực. Không gọi 14,1% là error rate ngoài đời. Clip Larry có 97 person proposals; không thấy pet. Các replay diagnostic không export. Model/threshold giữ nguyên; không tune sau khi xem test. Source provenance và SHA, attribution tại candidate MEDIA.md và results/challenge_provenance.json; download report trong evidence. Cân nhắc B2 học ReID, nhưng **không đổi model/no accuracy claims** trước một tập mới đủ điều kiện. Test mới này đã được xem, không dùng lại làm untouched. 

### 4.4 Stress density — 12 frame pairs mỗi cấu hình
| Số tiles | Expected tile-frames | Tiles detected theo tâm box | Candidates | Accepted | Held | Accepted khi có duplicate source ID | FPS detect + guard |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 24 | 19 | 20 | 15 | 5 | 0 | 8,03 |
| 4 | 48 | 36 | 37 | 4 | 33 | 4 | 10,88 |
| 6 | 72 | 62 | 75 | 0 | 75 | 0 | 10,70 |
| 10 | 120 | 46 | 62 | 1 | 61 | 1 | 12,90 |
| 15 | 180 | 60 | 77 | 0 | 77 | 0 | 11,16 |
| 20 | 240 | 27 | 31 | 1 | 30 | 1 | 12,51 |

FPS lần notebook cuối; timer chỉ detect + guard, không decode/composite, crop, encode, network, staff; không đồng nhất với end-to-end benchmark. Hai nguồn lặp, các frames tương quan; grid 960×540, model input 416px; tại 20 tiles chỉ 27/240 có tâm detection theo tile, proxy 11,25%, không phải recall cá thể có annotation độc lập. **6 accepts có duplicate ID trong scene** mặc dù source label đúng; bỏ sót detector có thể làm guard không thấy ambiguity. Không có cơ sở mở auto-release cho shelter, không khẳng định đạt $1 thực tế. Chi phí ước tính $12,30/camera/tháng vẫn là giả định camera $50 + compute $300 /36 tháng + 25W×420h×$0,15/kWh + $1; ≥13 pets chỉ là break-even theo arithmetic, không phải bằng chứng camera đọc được 13 pets.

### 4.5 API/Notebook
Cả hai lệnh test (từ root và parent) thành công. 14 checks: no entitlement on failure, idempotency, discounts, actual model inference, same-pet share, viewer/session denial, adoption removes subscriptions, retained discount, revocation, new pet cannot inherit old clips, cancel, upload isolated, invalid video rejected. Test mới không còn coi upload hợp lệ bị từ chối là PASS. Invalid file phát FFmpeg diagnostic moov atom not found dự kiến; FastAPI testclient deprecation warning không làm test fail.
Notebook generator thực thi sáu code cells trong Python 3.12.16, OpenCV 4.10.0, NumPy 2.3.5, CPU 2 OpenCV threads; outputs nằm trong ipynb. Đây là extraction sạch của source ZIP với dependency cài trong môi trường CPU hiện có, không khẳng định test fresh virtualenv toàn bộ hoặc bản mới trên Kaggle. Notebook local, API & vision code không sửa model. 
Không dùng Clopper–Pearson trên sampled frames tương quan để tạo CI giả.

## 5. Những gì thay đổi
- **README.md:** trạng thái thật, lệnh reproducibility, warning về unknown/duplicate, hướng dẫn benchmark bổ sung.
- **benchmark.py:** thêm B1 comparator, tách frames có/không detection, counts & reasons cho unknown.
- **tests/test_app.py:** sys.path dựa vào vị trí file, path độc lập working directory, bắt buộc clean upload PASS, invalid input 422, 14 checks.
- **benchmark_density.py** (mới): layout cố định, timing và counts, 6 ảnh minh họa, raw JSON/CSV, flag duplicated-source accepts.
- **benchmark_sources.py** (mới): test 4 unfamiliar clips, không export diagnostic replay; source media + license/hashes.
- **MEDIA.md:** attribution và scope video/ảnh stress.
- **make_notebook.py + Care-Sponsor-Kaggle.ipynb:** notebook nội bộ chạy đầy đủ benchmark, outputs; correction status/limitations.
- **Writeup-G0G1-CANDIDATE.md:** sửa cats claim, thêm kết quả lỗi mới, tách link v0.1 với revision, chuẩn bị nội dung giữ dưới limit (1419 whitespace tokens toàn file; Kaggle word count bản mới chưa xác minh).
- **SHA256SUMS, results/**: cập nhật kết quả và hash. 78 manifest entries khớp. 35 files thêm/sửa so baseline (bao gồm manifest và media/results).
- **Không sửa** app.py, vision.py, web/index.html, nanodet.onnx; không sửa bản static browser Pages, repo GitHub, draft Kaggle, Notebook public hoặc video YouTube. **SOURCE-CHANGES.patch** để đọc diff code/doc; **CHANGED-FILES.json** gồm before/after SHA cho mọi file thay đổi. Baseline ZIP gốc vẫn nguyên. Timings raw từ từng lần run có thể khác nhau.

## 6. Acceptance walk cho auditor
1. Giải nén bundle, đọc report và RULES-VERIFICATION.md, đối chiếu owner HOLD. Kiểm SHA256SUMS toàn bundle và bên trong care-sponsor.
2. Mở SOURCE-CHANGES.patch và CHANGED-FILES.json; kiểm không có bí mật hay proprietary code, không có thay đổi model/app. 
3. cd care-sponsor; tạo venv theo README, cài requirements, FFmpeg; chạy lần lượt python benchmark.py, python benchmark_density.py, python benchmark_sources.py, python tests/test_app.py. So metrics, không đòi elapsed time trùng. Kiểm đúng 26 source-level unexpected accepts, 6 ambiguous density accepts; nếu khác record env và logs.
4. Chạy python make_notebook.py; kiểm 6 cell outputs. Đối chiếu raw JSON của unknown, source và density; xác nhận source-level proxy không phải ground truth độc lập.
5. Kiểm artifact hiện tại:
   - Live v0.1 https://ngutrum.github.io/care-sponsor-ai-fur-good/
   - GitHub https://github.com/ngutrum/care-sponsor-ai-fur-good
   - Kaggle public v1 https://www.kaggle.com/code/ngutrum/care-sponsor-ai-fur-good-cpu-vision?scriptVersionId=383540544
   - Writeup draft [private Kaggle draft URL omitted; Owner-only]
   - YouTube 92s Unlisted https://youtu.be/KhAcMzrA4Cc (bản cũ; chưa thay thế/đăng video mới).
6. **Không submit.** Đọc rõ failure trước mọi quyết định publish bản mới.

## 7. Việc tiếp theo
P0: thiết kế gate review cho mọi camera clip thật; không dùng marker/tray làm ID tuyệt đối; thử species-aware + embedding ReID permissive trên **dev** trước khi kiểm bằng bộ mới, hoặc hạ scope hỗ trợ 1–2 pet, có human confirmation. Ưu tiên core safety hơn việc thêm chức năng. Nếu không có dữ liệu/CPU/giấy phép độc lập đủ, giữ prototype như demo cảnh giả lập và khai hạn chế.
P1: G2 UX/cost (screenshots public web, Safari emulation nếu sẵn, staff workflow/welfare, economics sensitivity; no real user pilot). G3: video ≤3 phút có thuyết minh/captions, thể hiện ca hold và failure/limitations, rewrite cuối theo rubric. G4: full artifact audit, Owner riêng quyết publish/submit. 
Không yêu cầu Owner khảo sát tận nơi; không mua gì; không cần paid GPU. Tập độc lập ≥120/40 và B2 không thành công thì giảm claim, không cố đạt score bằng dữ liệu giả. Không có điểm chấm mới; mọi score trong audit trước là chủ quan.
