# Hình ảnh – Trạm Giao thông số

Thư mục lưu trữ hình ảnh riêng cho bài viết:

- Trang: https://toritech.vn/du-an/tram-giao-thong-so.html
- Repository: `chaunnt/TORITECH_CompanyWebsite`
- Nhánh upload: `feat/tram-giao-thong-so-vnetraffic-ai`
- Đường dẫn thư mục: `assets/img/du-an/tram-giao-thong-so/`

## Danh sách ảnh cần upload

| Tên file | Nội dung | Vị trí sử dụng |
|---|---|---|
| `01-tram-giao-thong-so-kiosk.jpg` | Kiosk/trạm tại siêu thị, trường học hoặc chung cư | Phần giới thiệu mô hình |
| `02-mini-app-tram.jpg` | Màn hình danh sách mini app giao thông | Phần danh mục mini app |
| `03-dat-hen-video-call-csgt.jpg` | Đặt hẹn và trao đổi video call với CSGT | Phần xác minh thông tin vi phạm |
| `04-vnetraffic-ai-chatgpt-claude.jpg` | Liên kết xác thực VNeTraffic và tra cứu thông tin vi phạm trong ChatGPT, Claude | Phần “VNeTraffic trên nhiều nền tảng AI” |
| `05-tram-giao-thong-so-tong-quan.jpg` | Ảnh tổng quan/hero của mô hình | Banner đầu trang |

## Trạng thái (22/12/2026)

Đã upload 5 ảnh dạng JPG (rộng tối đa 1600 px, chất lượng 80). Đã chỉnh trên ảnh trước khi đăng: thay chữ "phạt nguội" bằng "vi phạm" (ảnh 04, 05), thay khối số liệu phương tiện chưa có nguồn bằng khung "Mô hình đề xuất" và chip "AI hỗ trợ 24/7" bằng "AI hỗ trợ theo quyền" (ảnh 05), làm mờ thẻ căn cước (ảnh 01) và tên toà nhà thật (ảnh 03). Ảnh OG `../tram-giao-thong-so.jpg` lấy từ ảnh 05.

## Quy tắc hình ảnh

- Không để trên ảnh chữ bị cấm (ví dụ "phạt nguội"), số liệu chưa có nguồn, tuyên bố "24/7"; làm mờ CCCD, khuôn mặt thật, tên toà nhà/địa điểm thật.
- Ưu tiên ảnh JPG/WebP rõ nét; ảnh hero nên có tỷ lệ 16:9, chiều rộng tối thiểu 1600 px.
- Tên file dùng chữ thường, không dấu, phân tách bằng dấu gạch ngang; giữ nguyên tên trong bảng để khớp đường dẫn HTML.
- Không đưa ảnh chứa dữ liệu cá nhân, biển số hoặc hồ sơ thật khi chưa có quyền sử dụng. Dữ liệu trên mockup phải là dữ liệu giả lập và ghi rõ là minh họa.
- Logo VNeTraffic, ChatGPT, Claude và các thương hiệu khác chỉ sử dụng theo hướng nhận diện minh họa; không ngụ ý quan hệ đối tác hoặc xác nhận chính thức.
- Không mô tả QR login, liên kết tài khoản VNeTraffic hoặc tra cứu qua AI như tính năng đã vận hành nếu chưa có API/giao thức và chấp thuận chính thức.
- Ảnh minh họa quy trình video call CSGT phải được ghi nhận là mô hình đề xuất, phụ thuộc phối hợp nghiệp vụ.

## Cách upload

1. Mở nhánh `feat/tram-giao-thong-so-vnetraffic-ai` trên GitHub.
2. Vào thư mục này, chọn **Add file → Upload files**.
3. Upload ảnh với đúng tên file ở bảng trên.
4. Commit trực tiếp vào nhánh `feat/tram-giao-thong-so-vnetraffic-ai`.
5. Quay lại PR #83, kiểm tra ảnh hiển thị và merge khi CI/kiểm thử đạt yêu cầu.

> Lưu ý: README này là danh mục và quy chuẩn asset. Các ảnh chỉ hiển thị trên website sau khi được upload đúng tên và HTML trỏ tới đúng đường dẫn.
