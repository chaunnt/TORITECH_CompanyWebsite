# Skill: TORITECH – URL dài đủ nghĩa, trang tĩnh không animation, không nút Xuất MP4

Quy tắc riêng của website TORITECH (chủ sở hữu ban hành 20/12/2026). Áp dụng cho mọi trang mới và mọi lần sửa trang.

## 1. Tên URL
- Tối thiểu **5 từ**, không dấu, nối bằng gạch ngang, phản ánh tiêu đề trang.
  - Tốt: `ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html` ↔ "Kết nối AI với phần mềm và dữ liệu (MCP)".
  - Tránh: `mcp.html`, `dat-lich.html`.
- Đổi URL của trang đã đăng thì luôn giữ đường dẫn cũ bằng trang chuyển hướng (noindex + canonical + meta refresh về URL mới):
  - Trang site: thêm `"cu.html": "moi.html"` vào `SITE_REDIRECTS` trong `tools/build.py`.
  - Trang dự án: thêm đường dẫn cũ vào `old_href` trong `tools/projects.json`.
- Sửa mọi liên kết nội bộ sang URL mới (tìm `(?<![\w-])cu\.html`), chạy `python3 tools/build.py`; sitemap chỉ chứa URL mới.

## 2. Không nút Xuất MP4, một thanh công cụ
- Không tạo nút "Xuất MP4", không dựng video trên trình duyệt.
- Mỗi trang chỉ một thanh công cụ (Chia sẻ, In/PDF) ở đầu trang; không lặp ở từng khối nội dung.

## 3. Không JavaScript animation để hiển thị nội dung/dữ liệu
- Không canvas minh hoạ động, không hiệu ứng hiện dần khi cuộn (`opacity:0` chờ JS), không số đếm chạy, không nội dung chỉ hiện sau khi bấm nút đổi cảnh.
- Mọi chữ, số liệu, bảng phải có sẵn trong HTML tĩnh khi tải trang → LLM, công cụ tìm kiếm, trình đọc màn hình và bản in đều đọc được.
- ⚠ (mâu thuẫn mục A, chờ chủ sở hữu chọn) Minh hoạ bằng: bảng so sánh, danh sách bước, khối "Vấn đề / Giải pháp" tĩnh (`scene_block()`), ảnh tĩnh có alt.
- JavaScript chỉ dùng cho chức năng (menu, chia sẻ, in, cookie), không dùng để hiển thị nội dung.

## 4. Ngôn từ và số liệu
- Không dùng chữ "phạt nguội" (nhạy cảm); nói chung "tiện ích giao thông", "tra cứu thông tin phương tiện".
- ⚠ (mâu thuẫn mục F, chờ chủ sở hữu chọn) Số liệu ước tính phải ghi "kịch bản ước tính, không phải số đo thực tế" và nêu giả định tính toán ngay cạnh.

## 5. Kiểm tra trước khi merge
```bash
grep -rl "Xuất MP4\|data-video=\|<canvas\|scenes.js" --include=*.html .   # trang site phải rỗng
grep -l "phạt nguội" index.html *.html                                     # phải rỗng với trang site
grep -rn '[^-a-z]mcp\.html' tools/build.py                                 # không còn link URL cũ
```
Trang dự án sinh từ artifact (thư mục `du-an/`) có thể còn canvas trong nội dung artifact; xử lý theo page issue riêng. ⚠ Xem mục C trong `toritech-quy-tac-dang-mau-thuan-cho-chu-so-huu-chon.md`.
