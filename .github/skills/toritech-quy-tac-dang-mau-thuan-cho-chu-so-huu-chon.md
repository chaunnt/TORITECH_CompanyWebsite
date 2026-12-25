# Skill: TORITECH – Quy tắc mâu thuẫn và quyết định của chủ sở hữu

Ghi các chỗ hai quy tắc nói ngược nhau và quyết định của chủ sở hữu. Khi gặp mâu thuẫn mới: ghi vào mục "Đang chờ", hỏi chủ sở hữu, không tự chọn; khi có quyết định, sửa mọi skill liên quan cho khớp và chuyển mục sang "Đã chốt".

## Đang chờ
- **K. Hướng dẫn cấu hình trên trang MCP Dịch vụ công (25/12/2026):** mục 0b/10 của skill cấu trúc trang nói hướng dẫn cấu hình, endpoint đặt ở `tai-lieu.html#thu-nghiem-mcp`, không đặt trong bài giới thiệu. Chủ sở hữu yêu cầu trang MCP Dịch vụ công "cần hướng dẫn setup để người dùng biết cách setup" ngay trên trang. Tạm làm theo yêu cầu trực tiếp: trang này có các bước cài đặt bằng lời, dạng địa chỉ kết nối và một dòng lệnh Claude Code; ví dụ gọi API chi tiết vẫn dẫn sang tài liệu kỹ thuật. Chờ chủ sở hữu xác nhận đây là ngoại lệ cho trang sản phẩm/cài đặt.

## Đã chốt ngày 23/12/2026
- **I. Tên Airbnb:** được nêu khi viết về module Airbnb của connector Dịch vụ công – xem `toritech-bao-mat-noi-dung-ten-doi-tac-va-tu-ngu-cam.md`.
- **J. Giá connector dịch vụ công:** 10.000₫ / tháng / tác vụ, đã gồm VAT (chủ sở hữu chốt). Một tác vụ = một module dịch vụ cho một tài khoản; mỗi tài khoản tính riêng (thường được giao quyền riêng). Lưu trữ: thông tin đăng nhập/phiên lưu có mã hoá trong thời gian xử lý công việc; khi ngừng dùng thì xoá sau 30 ngày. Trang nào nêu giá dịch vụ công phải dùng đúng mức này; không tự thêm ưu đãi, giá năm hay điều kiện khác khi chủ sở hữu chưa nêu.

## Đã chốt ngày 22/12/2026
- **G. Tên cơ quan/ứng dụng nhà nước trong trang ý tưởng mô hình:** được nêu (VNeTraffic, CSGT…) khi trang ghi rõ là mô hình đề xuất và có tuyên bố miễn trừ – xem `toritech-bao-mat-noi-dung-ten-doi-tac-va-tu-ngu-cam.md`. Trang dịch vụ/dự án đã triển khai vẫn dùng tên chung.
- **H. Agent không chạy được Python:** không sửa phần do script sinh; PR phải qua workflow "Kiểm tra build website" trước merge – xem `toritech-build-script-them-du-an-artifact-va-deploy.md` mục 0c.

## Đã chốt ngày 20/12/2026
- **A. Bảng:** bài giải pháp và bài dự án không dùng bảng, dùng đoạn văn có tiêu đề hoặc thẻ. Trang pháp lý và Hồ sơ năng lực được giữ bảng ngắn. Không có khối cuộn ngang. Các trang đang có bảng sửa dần theo issue từng trang.
- **B. Duyệt trước merge:** khi chủ sở hữu bảo "sửa xong merge", agent merge sau khi đăng Final scorecard, không chờ Coordinator hay Reviewer độc lập.
- **C. Minh hoạ 2.5D:** giữ, và nên có cảnh 2.5D ở mọi trang giải pháp cụ thể cho sinh động, miễn các nội dung khác vẫn đủ. Quy tắc "không JavaScript animation" nay chỉ cấm dùng JavaScript để hiện chữ/số liệu; mọi chữ và số liệu phải có trong HTML tĩnh. Nút Xuất MP4 vẫn bỏ. Xem `toritech-url-du-nghia-noi-dung-tinh-minh-hoa-2-5d-khong-xuat-mp4.md`.
- **D. Build lệch HTML trên main:** tách thành việc riêng, chưa làm. Trong lúc chờ chỉ commit các file thuộc phạm vi việc đang làm.
- **E. Đẩy `main` hay mở PR:** không đổi. Tác vụ đồng bộ artifact chạy ở nơi khác, giữ cách đang dùng và đọc skill khi làm.
- **F. Số liệu ước tính:** chỉ đặt ở trang benchmark riêng, bài viết dẫn link.
