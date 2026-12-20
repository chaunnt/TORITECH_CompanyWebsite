# Skill: TORITECH – Các quy tắc đang mâu thuẫn, chờ chủ sở hữu chọn

Lập ngày 20/12/2026 khi gom toàn bộ quy tắc về `.github/skills/`. Chưa mục nào được tự quyết. Trong lúc chờ: **không sửa hàng loạt trang theo một bên**; với trang đang làm, ghi rõ trong issue đã theo bên nào và vì sao. Khi chủ sở hữu chọn, sửa mọi skill liên quan cho khớp rồi xoá mục đó khỏi file này.

## A. Có được dùng bảng trong bài viết công khai không
- Bên "không bảng": `toritech-cau-truc-trang-va-tieu-chuan-bien-tap-bai-viet.md` (SITE_GUIDE cũ mục 0b, 2, 4, 10; AGENTS.md cũ mục 7), `toritech-digital-presentation.md` mục 11, `toritech-content-quality-gate.md` (bảng trong trang biên tập công khai là lỗi nghiêm trọng).
- Bên "minh hoạ bằng bảng so sánh": `toritech-url-tinh-khong-animation.md` mục 3.
- Thực tế 20/12/2026: 37 trang có thẻ `<table>` (13 trang site gồm trang chủ, Về chúng tôi, Kết nối AI, Hồ sơ năng lực, các trang pháp lý; 24 trang dự án gồm trang Trợ lý AI vận hành SMS VMG).
- Cần chọn: bỏ bảng ở mọi bài viết công khai, hay cho phép bảng ngắn ở một số chỗ (ví dụ bảng trạng thái, trang pháp lý) và nêu rõ chỗ nào.

## B. Có cần Coordinator duyệt và Reviewer độc lập trước khi merge không
- `toritech-quy-trinh-sua-trang-theo-issue-scorecard-va-merge.md` bước 3 và 6: chờ Coordinator duyệt hướng làm; Reviewer độc lập kiểm tra trước merge.
- Thực tế: chủ sở hữu yêu cầu trực tiếp "sửa xong merge"; các PR #69–#80 được merge theo yêu cầu đó, không có Reviewer độc lập.
- Cần chọn: giữ bắt buộc Reviewer, hay ghi ngoại lệ khi chủ sở hữu yêu cầu merge trực tiếp.

## C. Loại "Mô phỏng 2.5D" và trang dự án còn canvas
- `toritech-url-tinh-khong-animation.md`: không dùng JavaScript animation, không canvas minh hoạ động.
- `toritech-build-script-them-du-an-artifact-va-deploy.md` bước 4 và `tools/add_work.py` (`KINDS`) vẫn có loại "Mô phỏng 2.5D"; 5 dự án đang mang nhãn này; 9 trang trong `du-an/` còn canvas.
- Cần chọn: đổi hết sang minh hoạ tĩnh và bỏ loại "Mô phỏng 2.5D", hay giữ canvas ở trang dự án dạng demo có ghi rõ.

## D. "Không sửa tay HTML, mọi thứ qua build" so với HTML hiện tại trên main
- `toritech-build-script-them-du-an-artifact-va-deploy.md` (SITE_GUIDE cũ mục 0, 1) và quy trình bước 7: mọi phần chung do `tools/build.py` sinh, chạy build trước bàn giao.
- Thực tế 20/12/2026: HTML trên `main` đã có chỗ sửa không nằm trong `tools/`; chạy build toàn site làm đổi khoảng 37 trang và sinh `benchmark-danh-gia-hieu-qua-mcp.html` (trang này chưa đăng).
- Cần chọn: đồng bộ lại `tools/` theo HTML hiện tại (một việc riêng, có kiểm tra từng trang), hay cho phép sửa trực tiếp HTML với một số trang.

## E. Đẩy thẳng `main` hay mở PR
- `toritech-build-script-them-du-an-artifact-va-deploy.md` mục 1 và bước 5: commit và push `main`.
- Quy tắc 11/12/2026 của chủ sở hữu: tác vụ tự động làm trên nhánh và mở PR, chủ sở hữu duyệt rồi merge; quy trình sửa trang cũng làm qua PR. Sau đó chủ sở hữu giữ lại tác vụ đồng bộ artifact cũ (đẩy thẳng `main`).
- Cần chọn: tác vụ đồng bộ artifact đẩy thẳng `main`, còn sửa trang đi qua PR; hay mọi thay đổi đều qua PR.

## F. Số liệu ước tính đặt ở đâu
- `toritech-url-tinh-khong-animation.md` mục 4: nêu giả định tính toán "ngay cạnh" số liệu trong trang.
- `toritech-cau-truc-trang-va-tieu-chuan-bien-tap-bai-viet.md` (SITE_GUIDE cũ mục 0b, 10) và `toritech-evidence-metrics-benchmark.md`: số liệu ước tính, bảng benchmark lưu ở trang benchmark riêng; bài giải pháp chỉ dẫn link.
- Cần chọn: ước tính chỉ nằm ở trang benchmark, hay được đặt trong bài khi có nhãn và giả định ngay cạnh.
