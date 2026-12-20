# Skill: TORITECH – Bảo mật nội dung, tên đối tác được nêu và từ ngữ cấm

Gom từ `tools/SITE_GUIDE.md` mục 0a và các dòng liên quan ở mục 0b, 4 (20/12/2026). Áp dụng trước khi đăng bất kỳ nội dung nào.

## 0a. Bảo mật nội dung (chủ sở hữu 20/11/2026 – bắt buộc)  _(chuyển từ SITE_GUIDE mục 0a)_
- **Công văn, đề xuất/kiến nghị gửi cơ quan là tài liệu CƠ MẬT → KHÔNG đăng** dưới bất kỳ hình thức nào (kể cả thẻ tóm tắt). Artifact dạng công văn (có "Kính gửi", "Kiến nghị", số hiệu văn bản, chữ ký…) → `add_work.py --doc` (chỉ ghi vào `skipped`). Website chỉ đăng **mô hình, dự án**.
- **Không nêu tên riêng của đơn vị triển khai / đối tác** (cơ quan, sở, cục, ngân hàng, ví điện tử, nhà mạng, hãng bảo hiểm, nền tảng của đối tác…) **trừ khi chủ sở hữu ghi rõ trong yêu cầu**. Dùng tên chung: "cơ quan quản lý đô thị", "Sở quản lý", "CSGT", "cơ quan đăng kiểm", "ứng dụng giao thông", "ví điện tử", "ngân hàng", "ví thu phí ETC", "hãng bảo hiểm"…
  - Đã được phép nêu: **VMG** ("Nền tảng nhắn tin SMS của VMG").
  - Mô hình "Review đơn vị dịch vụ" (`du-an/review-tram-dang-kiem.html`): được giữ thương hiệu **TTDK** và tên các trạm đăng kiểm thật (dữ liệu công khai, chủ sở hữu duyệt 20/11/2026).
  - Được giữ: tên văn bản pháp luật và cơ quan ban hành khi trích dẫn căn cứ pháp lý; công nghệ/kênh phổ thông (Zalo, Google Drive, Claude, ChatGPT…).
  - Artifact mới có tên riêng đơn vị/đối tác: thay bằng tên chung trong bản trên website (chỉ đổi chữ hiển thị, không đổi mã/logic), hoặc `--skip` với lý do "cần chủ sở hữu duyệt" nếu tên gắn liền với nội dung (thương hiệu trang, danh sách cơ sở thật).


## Tên được phép nêu thêm (chủ sở hữu 20/12/2026)
- TTDK – Đặt lịch đăng kiểm (ttdk.com.vn), TAMOVE (tamove.vn), "Đối tác chiến lược mảng giao thông và dịch vụ công của MoMo và ZaloPay".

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
