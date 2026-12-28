# Skill: TORITECH – URL dài đủ nghĩa, nội dung có sẵn trong HTML tĩnh, minh hoạ 2.5D, không nút Xuất MP4

Quy tắc riêng của website TORITECH (chủ sở hữu ban hành 20/12/2026). Áp dụng cho mọi trang mới và mọi lần sửa trang.

## 1. Tên URL và tên trang (quy tắc đặt tên)
- Chủ sở hữu nhắc lại 28/12/2026: "các tên page phải tối thiểu 5 từ". Áp dụng cho **mọi tên file được đăng lên site**: trang `.html` ở gốc, bài `du-an/*.html`, trang hạng mục, trang chuyển hướng mới, và cả file tài liệu/prompt khác như `.md`, `.txt` (vd. `prompt-ket-noi-mcp-dich-vu-cong.md`). File hệ thống có tên cố định theo chuẩn (`index.html`, `404.html`, `robots.txt`, `sitemap.xml`, `llms.txt`, `CNAME`) không thuộc quy tắc này.
- Tối thiểu **5 từ**, không dấu, chữ thường, nối bằng gạch ngang, phản ánh tiêu đề trang. Đếm từ bằng số đoạn giữa các gạch ngang (bỏ đuôi file): `prompt-ket-noi-mcp-dich-vu-cong` = 7 từ.
- Đặt tên khi tạo trang (`--name` của `add_work.py`, khoá trong `pages` của `tools/build.py`, hằng số đường dẫn trong `tools/*.py`). Không tạo trang mới tên dưới 5 từ rồi đổi sau.
- Kiểm tra nhanh tên file mới trong PR: `git diff --name-only --diff-filter=A origin/main | grep -vE '^(tools|\.github|assets)/' | xargs -n1 basename | sed 's/\.[a-z]*$//' | awk -F- 'NF<5'` phải rỗng.
  - Tốt: `ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html` ↔ "Kết nối AI với phần mềm và dữ liệu (MCP)".
  - Tránh: `mcp.html`, `dat-lich.html`.
- Đổi URL của trang đã đăng thì luôn giữ đường dẫn cũ bằng trang chuyển hướng (noindex + canonical + meta refresh về URL mới):
  - Trang site: thêm `"cu.html": "moi.html"` vào `SITE_REDIRECTS` trong `tools/build.py`.
  - Trang dự án: thêm đường dẫn cũ vào `old_href` trong `tools/projects.json`.
- Sửa mọi liên kết nội bộ sang URL mới (tìm `(?<![\w-])cu\.html`), chạy `python3 tools/build.py`; sitemap chỉ chứa URL mới.

## 2. Không nút Xuất MP4, một thanh công cụ
- Không tạo nút "Xuất MP4", không dựng video trên trình duyệt.
- Mỗi trang chỉ một thanh công cụ (Chia sẻ, In/PDF) ở đầu trang; không lặp ở từng khối nội dung.

## 3. Nội dung có sẵn trong HTML tĩnh; minh hoạ 2.5D là phần thêm (chủ sở hữu chốt 20/12/2026)
- Mọi chữ, số liệu phải có sẵn trong HTML tĩnh khi tải trang → LLM, công cụ tìm kiếm, trình đọc màn hình và bản in đều đọc được. Không dùng JavaScript để hiện chữ/số liệu: không hiệu ứng hiện dần khi cuộn (`opacity:0` chờ JS), không số đếm chạy, không nội dung chỉ hiện sau khi bấm nút đổi cảnh.
- **Được dùng và nên có cảnh minh hoạ 2.5D (canvas) ở mọi trang giải pháp cụ thể** cho sinh động, miễn là các nội dung khác của trang vẫn đủ. Cảnh 2.5D chỉ minh hoạ thêm: thông tin trong cảnh phải có sẵn bằng chữ ở khối tĩnh ngay cạnh (ví dụ khối "Vấn đề / Giải pháp" của `scene_block()`), có mô tả bằng chữ cho trình đọc màn hình, và trang vẫn đọc hiểu đầy đủ khi tắt JavaScript.
- Minh hoạ tĩnh khác: danh sách bước, thẻ giải thích, sơ đồ HTML/CSS hoặc SVG tĩnh, ảnh tĩnh có alt. Bảng: theo quy tắc trong `toritech-cau-truc-trang-va-tieu-chuan-bien-tap-bai-viet.md` mục 0b.
- JavaScript còn dùng cho chức năng (menu, chia sẻ, in, cookie).

## 4. Ngôn từ và số liệu
- Không dùng chữ "phạt nguội" (nhạy cảm); nói chung "tiện ích giao thông", "tra cứu thông tin phương tiện".
- Số liệu ước tính (chủ sở hữu chốt 20/12/2026) chỉ đặt ở trang benchmark riêng `benchmark-danh-gia-hieu-qua-mcp.html`, ghi "kịch bản ước tính, không phải số đo thực tế" và nêu giả định tính toán ngay cạnh; bài viết chỉ dẫn link tới trang đó.

## 5. Kiểm tra trước khi merge
```bash
grep -rl "Xuất MP4\|data-video=" --include=*.html .   # phải rỗng
grep -l "phạt nguội" index.html *.html                                     # phải rỗng với trang site
grep -rn '[^-a-z]mcp\.html' tools/build.py                                 # không còn link URL cũ
```
Trang có canvas 2.5D: kiểm tra bằng cách tắt JavaScript, mọi chữ và số liệu của trang vẫn phải đọc được.
