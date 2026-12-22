# Skill: TORITECH – Bảo mật nội dung, tên đối tác được nêu và từ ngữ cấm

Gom từ `tools/SITE_GUIDE.md` mục 0a và các dòng liên quan ở mục 0b, 4 (20/12/2026). Áp dụng trước khi đăng bất kỳ nội dung nào.

## 0a. Bảo mật nội dung (chủ sở hữu 20/11/2026 – bắt buộc)  _(chuyển từ SITE_GUIDE mục 0a)_
- **Công văn, đề xuất/kiến nghị gửi cơ quan là tài liệu CƠ MẬT → KHÔNG đăng** dưới bất kỳ hình thức nào (kể cả thẻ tóm tắt). Artifact dạng công văn (có "Kính gửi", "Kiến nghị", số hiệu văn bản, chữ ký…) → `add_work.py --doc` (chỉ ghi vào `skipped`). Website chỉ đăng **mô hình, dự án**.
- **Không nêu tên riêng của đơn vị triển khai / đối tác** (cơ quan, sở, cục, ngân hàng, ví điện tử, nhà mạng, hãng bảo hiểm, nền tảng của đối tác…) **trừ khi chủ sở hữu ghi rõ trong yêu cầu**. Ngoại lệ cho trang ý tưởng mô hình đề xuất: xem mục "Trang ý tưởng/mô hình đề xuất…" bên dưới. Dùng tên chung: "cơ quan quản lý đô thị", "Sở quản lý", "CSGT", "cơ quan đăng kiểm", "ứng dụng giao thông", "ví điện tử", "ngân hàng", "ví thu phí ETC", "hãng bảo hiểm"…
  - Đã được phép nêu: **VMG** ("Nền tảng nhắn tin SMS của VMG").
  - Mô hình "Review đơn vị dịch vụ" (`du-an/review-tram-dang-kiem.html`): được giữ thương hiệu **TTDK** và tên các trạm đăng kiểm thật (dữ liệu công khai, chủ sở hữu duyệt 20/11/2026).
  - Được giữ: tên văn bản pháp luật và cơ quan ban hành khi trích dẫn căn cứ pháp lý; công nghệ/kênh phổ thông (Zalo, Google Drive, Claude, ChatGPT…).
  - Artifact mới có tên riêng đơn vị/đối tác: thay bằng tên chung trong bản trên website (chỉ đổi chữ hiển thị, không đổi mã/logic), hoặc `--skip` với lý do "cần chủ sở hữu duyệt" nếu tên gắn liền với nội dung (thương hiệu trang, danh sách cơ sở thật).


## Tên được phép nêu thêm (chủ sở hữu 20/12/2026)
- TTDK – Đặt lịch đăng kiểm (ttdk.com.vn), TAMOVE (tamove.vn), "Đối tác chiến lược mảng giao thông và dịch vụ công của MoMo và ZaloPay".
- **Airbnb** (chủ sở hữu 23/12/2026): được nêu tên khi mô tả module Airbnb của connector Dịch vụ công; không gọi là "đối tác", kèm câu nhãn hiệu thuộc chủ sở hữu tương ứng.

## Trang ý tưởng/mô hình đề xuất được nêu tên cơ quan, ứng dụng nhà nước (chủ sở hữu 22/12/2026)
Ngoại lệ của mục 0a cho trang trình bày **ý tưởng mô hình dự án** (ví dụ `du-an/tram-giao-thong-so.html`): được nêu tên ứng dụng VNeTraffic, CSGT và cơ quan nhà nước liên quan, kể cả trên ảnh minh hoạ, khi đủ các điều kiện:
- Màn hình đầu ghi rõ "Mô hình đề xuất"/"ý tưởng, chưa triển khai"; mọi kết nối với hệ thống của cơ quan được mô tả là đề xuất, cần phê duyệt – không viết như tính năng đang chạy.
- Có khối **Tuyên bố miễn trừ trách nhiệm**: tên, biểu tượng thuộc chủ sở hữu tương ứng, chỉ để minh hoạ; không có nghĩa đơn vị đó đã hợp tác, xác nhận hay chấp thuận; không phải sản phẩm/dịch vụ chính thức của cơ quan nhà nước.
- Không gọi cơ quan là "đối tác"; không nêu tên cán bộ, số hiệu văn bản, nội dung làm việc chưa công bố (công văn, đề xuất gửi cơ quan vẫn là cơ mật, không đăng).
- Trang dịch vụ/giải pháp và trang dự án đã triển khai vẫn dùng tên chung theo mục 0a.

## Ảnh minh hoạ (chủ sở hữu 22/12/2026)
- Ảnh do AI tạo phải ghi chú "ảnh minh hoạ ý tưởng do AI tạo, dữ liệu giả lập" ở chú thích và alt mô tả đúng những gì có trong ảnh.
- Chữ trên ảnh cũng phải theo quy tắc chữ: không "phạt nguội", không số liệu chưa có nguồn, không "24/7", "tự động" khi quy trình cần người duyệt. Sửa ảnh hoặc che trước khi đăng.
- Làm mờ CCCD/giấy tờ, khuôn mặt người thật, biển số thật, tên toà nhà/địa chỉ cụ thể có thật.
- Ảnh lưu trong repo dạng JPG/WebP (rộng ≤ 1600 px) tại `assets/img/du-an/<ten-trang>/`; ảnh OG `assets/img/du-an/<ten-trang>.jpg` 1200×630.

## Từ ngữ cấm
- **Không dùng chữ "phạt nguội"** trên website (nhạy cảm); dùng cách nói chung như "tiện ích giao thông", "tra cứu thông tin phương tiện".
- Không dùng "Siêu phẩm", "số 1", "duy nhất". Không dùng chữ "showcase" ở URL/tên/nội dung mới.

## Không đếm số dự án (chủ sở hữu 14/12/2026)
- Nút/đoạn dẫn ghi chung: "Xem tất cả dự án", "Các dự án … chia theo hạng mục"; nhãn hạng mục chỉ ghi "Hạng mục".
- Không ghi số lượng dự án/mục ("Xem tất cả 26 dự án", "Hạng mục · 4 mục"), kể cả sinh tự động bằng `len(...)` trong `tools/build.py`.

## An toàn dữ liệu và công bố
- Che khuôn mặt, biển số, SĐT cá nhân, CCCD, API key/token; dùng dữ liệu giả lập.
- Không công bố chứng nhận (ISO, SOC 2…) chưa có; danh sách đối tác chưa ký (chỉ ghi "khả năng tích hợp").
- Form: ô đồng ý không tick sẵn.
