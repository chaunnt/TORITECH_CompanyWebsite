# TORITECH_CompanyWebsite

Landing page HTML5 đa trang của **CÔNG TY TNHH TORITECH** – AI Camera Vision & VMS, Nền tảng đặt lịch quy mô lớn, Hệ sinh thái MCP & AI Agent.

- Site: https://toritech.vn/ (bản GitHub Pages: https://chaunnt.github.io/TORITECH_CompanyWebsite/)
- Quy tắc nội dung, trình bày, build và quy trình làm việc: `.github/skills/` (nguồn duy nhất, đọc `.github/skills/README.md` trước)
- Khối **Vấn đề → Giải pháp** tĩnh cho từng giải pháp (đã bỏ canvas 2.5D `scenes.js` ngày 20/12/2026)
- Nút **Chia sẻ** (Facebook, Zalo, LinkedIn, X, Telegram, Email, sao chép, Web Share), **In / PDF** (đã bỏ nút Xuất MP4 ngày 20/12/2026)
- Trang pháp lý: Điều khoản, Bảo vệ DLCN (Luật 91/2025/QH15, NĐ 356/2025/NĐ-CP), Bảo mật AI & MCP, Miễn trừ DVC, DPA, SLA, Thanh toán & hoàn huỷ, Cookie
- `du-an/`: các trang dự án (artifact) theo 4 hạng mục; `du-an-*.html`: trang hạng mục; `showcase/`: chỉ chuyển hướng link cũ
- Quy trình - `showcase/`: các bản trình diễn (artifact) hiện có, phân theo 3 trụ cột tiêu chí: `.github/skills/toritech-build-script-them-du-an-artifact-va-deploy.md` (thêm dự án: `tools/add_work.py`, build: `tools/build.py`)
- SEO/GEO: Open Graph, JSON-LD (Organization, FAQPage), `sitemap.xml`, `robots.txt`, `llms.txt`

## Chỉnh sửa
Site là HTML tĩnh. Cách sửa (qua `tools/` rồi build, hay sửa trực tiếp `.html`) theo `.github/skills/toritech-build-script-them-du-an-artifact-va-deploy.md`; đồng bộ `tools/` với HTML hiện tại là việc riêng chưa làm, xem mục D trong `.github/skills/toritech-quy-tac-dang-mau-thuan-cho-chu-so-huu-chon.md`.

`tools/` là công cụ sinh trang (tuỳ chọn, chạy trên máy): `tools/build.py` (trang), `tools/legal.py` (chính sách), `tools/site_config.py` (pháp nhân, email, URL).

```bash
python3 tools/build.py          # sinh lại toàn bộ HTML – GHI ĐÈ các file .html đã sửa tay
python3 -m http.server 8000     # xem thử tại http://localhost:8000
```

Deploy: GitHub Actions (`.github/workflows/pages.yml`) chép file lên Pages khi push `main`, không chạy build, và **không** đưa `.github/`, `tools/`, `README.md` lên site.
