# Skill: TORITECH – Build bằng script, thêm dự án/artifact và deploy

Gom từ `tools/SITE_GUIDE.md` mục 0, 1, 5, 6 (20/12/2026). Dùng khi thêm/sửa trang, đổi URL, chạy build, và cho tác vụ đồng bộ artifact hằng ngày.


## 0. Quy tắc làm việc tiết kiệm (đọc trước)  _(chuyển từ SITE_GUIDE mục 0)_
- **Mọi phần chung đều do script làm.** Header/chân trang site, header + chân trang + "Cùng hạng mục" + thẻ SEO/OG của trang dự án, ảnh đại diện, thumbnail, trang hạng mục, sitemap, llms.txt, trang chuyển hướng → `python3 tools/build.py`. **Không** sửa tay file `.html` đã sinh, **không** đọc/ghi từng dòng danh sách; sửa ở `tools/` rồi build.
- Thêm dự án: `python3 tools/add_work.py ...` (xem docstring) → `python3 tools/build.py`. Không cần mở `projects.json`.
- Kiểm tra nhanh sau build: script playwright mở trang `du-an*.html`, `lien-he.html` và từng `du-an/*.html` (không lỗi JS; `#tt-top` ở y=0 không bị che; cuộn hết trang thấy `#tt-foot`).
- Không dùng chữ "showcase" ở URL/tên/nội dung mới. Thư mục `showcase/` chỉ còn trang chuyển hướng cho link cũ đã chia sẻ (sinh tự động từ `old_href`).
- Mô tả meta/OG của trang dự án (20/12/2026): build lấy `meta_desc` trong `projects.json` nếu có, nếu không thì rút gọn `desc` còn ≤ 160 ký tự (giữ các câu đầu, hoặc cắt ở ranh giới từ + "…"). Thẻ `<meta name="description">` riêng của artifact bị bỏ để không trùng. Cần mô tả chính xác hơn bản rút gọn → thêm `meta_desc`.
- Lập chỉ mục Google (18/12/2026):
  - Đổi tên/đường dẫn trang dự án đã đăng → thêm đường dẫn cũ vào `old_href` (một chuỗi hoặc danh sách) để build sinh trang chuyển hướng, tránh lỗi 404 trên Search Console. Trang gỡ vì cơ mật thì để 404, không chuyển hướng.
  - Link về trang chủ dùng `./` (trang gốc) hoặc `../` (trang trong `du-an/`), không dùng `index.html` (tránh URL trùng `/index.html`).
  - `robots.txt` chặn `/cdn-cgi/` (Cloudflare Email Obfuscation sinh link `/cdn-cgi/l/email-protection`). Trang `404.html` có `noindex`, không canonical.


## 0c. Agent không chạy được Python (chủ sở hữu 22/12/2026)
Một số agent (ChatGPT/Copilot/Gemini qua web hoặc connector GitHub) chỉ sửa được file, không chạy được `python3 tools/build.py`. Khi đó:
- Chỉ sửa nội dung bài **ngoài** các khối `<!-- toritech:meta|top|foot -->` và sửa `tools/projects.json` (title, desc, meta_desc). **Không** xoá, viết lại hay tự thêm khối marker; không tự viết thẻ canonical/OG/Twitter/description, header, footer, danh sách "Cùng hạng mục" – build sinh các phần này.
- Không sửa tay `du-an.html`, `du-an-*.html`, `llms.txt`, `sitemap.xml`, trang chuyển hướng `showcase/`.
- Ghi trong mô tả PR: "Chưa chạy tools/build.py" và liệt kê việc build cần làm (ảnh OG thiếu, thẻ dự án đổi).
- Workflow `.github/workflows/build-check.yml` ("Kiểm tra build website") tự chạy build trên mỗi PR vào `main`: **đỏ** khi file trong PR khác bản build sinh ra, trang `du-an/*.html` thiếu marker, hoặc dòng thêm mới có từ cấm; **cảnh báo** khi `projects.json` đổi mà trang danh sách/llms/sitemap chưa commit và khi build đổi file ngoài PR (lệch toàn site – việc riêng bên dưới). Artifact `build-output` chứa patch của các file trong PR sau khi build.
- Workflow chỉ kiểm tra, không tự commit. Trước khi merge, người hoặc agent chạy được Python (Claude Code, máy local) chạy build, commit các file thuộc PR cho đến khi workflow xanh.
- Agent chạy được Python vẫn làm như mục 0: chạy build, kiểm tra playwright, chỉ commit file thuộc phạm vi việc.

**Việc còn mở (chủ sở hữu chốt 20/12/2026, làm riêng):** HTML trên `main` đã có chỗ sửa không nằm trong `tools/`; chạy build toàn site làm đổi khoảng 37 trang và sinh `benchmark-danh-gia-hieu-qua-mcp.html` chưa đăng. Cần đồng bộ `tools/` theo HTML hiện tại trước khi commit kết quả build toàn site. Trong lúc chờ: chạy build để kiểm tra nhưng chỉ commit các file thuộc phạm vi việc đang làm.

## 1. Thông tin cố định  _(chuyển từ SITE_GUIDE mục 1)_
- Production: https://toritech.vn/ · Bản GitHub Pages: https://chaunnt.github.io/TORITECH_CompanyWebsite/
- Repo: `chaunnt/TORITECH_CompanyWebsite`, nhánh `main`. Push `main` → GitHub Actions deploy (không chạy build).
- **Không bao giờ deploy** `tools/`, `.github/`, `README.md` (đã loại trừ trong `.github/workflows/pages.yml` – giữ nguyên dòng `rsync --exclude`).
- Site là HTML tĩnh. `tools/build.py` sinh lại toàn bộ `.html` từ `tools/build.py` + `tools/legal.py` + `tools/site_config.py` + `tools/projects.json` + `tools/du_an.py` và **ghi đè** HTML sửa tay → trước khi chạy, kiểm tra `git log` xem có ai sửa tay file HTML không; nếu có thì chuyển phần sửa đó vào tools trước.
- Pháp nhân: CÔNG TY TNHH TORITECH · MST 0317545179 · Hotline/Zalo 0343 902 960 · Email liên hệ: chau.nguyen@toritech.vn (`email_support`; email security/DPO chưa có).


Tác vụ đồng bộ artifact hằng ngày chạy ở nơi khác và giữ cách đẩy thẳng `main` (chủ sở hữu chốt 20/12/2026); việc sửa trang theo issue đi qua PR.

## 5. Quy trình bổ sung artifact vào website (thủ công hoặc tác vụ hằng ngày)  _(chuyển từ SITE_GUIDE mục 5)_
1. Liệt kê artifact của chủ tài khoản (`list_artifacts`, chỉ `rel = mine`, bỏ `soft_deleted`). So với `artifact_slug` trong `tools/projects.json` (`works`, `docs`, `skipped`) – lấy nhanh bằng `python3 -c "import json;d=json.load(open('tools/projects.json'));print([x['artifact_slug'] for k in d if isinstance(d[k],list) for x in d[k]])"`.
2. Với mỗi artifact mới, quyết định:
   - Chủ sở hữu (20/11/2026): artifact là showcase dự án của công ty → mặc định đưa lên. Liên quan 1 trong 3 trụ cột → `vision`/`booking`/`mcp`; game/giải trí → `game`. Chỉ `skipped` khi là việc cá nhân, đối soát, nội dung quảng bá thuần cho bên thứ ba, hoặc vướng an toàn dữ liệu ở bước 3.
   - Trang HTML trình diễn/sản phẩm/kiến trúc → `works`: tải HTML (Artifact read `path: index.html` → file trong scratchpad) rồi `tools/add_work.py --src <file> --name <ten-khong-dau> ...` (artifact nhiều file: tải đủ file phụ vào `du-an/`; thư viện `/_runtime/...` → vendor vào `du-an/vendor/`).
   - Docs / công văn / đề xuất gửi cơ quan → **không đăng** (`add_work.py --doc` chỉ ghi vào `skipped`).
3. Kiểm tra an toàn trước khi đăng: không chứa SĐT/email cá nhân, CCCD, token/API key thật, dữ liệu khách hàng thật, mật khẩu; không mạo danh cơ quan; nếu có → `skipped` với lý do "cần người duyệt" (không tự sửa nội dung artifact).
4. Viết `title` (giữ tên artifact, chỉnh cho rõ), `desc` 1–2 câu theo checklist mục 4, `kind` (Mô hình tương tác / Mô phỏng 2.5D / Trang sản phẩm / Đề xuất dự án / Đề xuất kiến trúc / Ứng dụng web). Phản biện thuộc nội dung artifact (người làm artifact tự viết); tác vụ đồng bộ không tự thêm vào trang.
5. `python3 tools/build.py` (tự chụp ảnh còn thiếu qua `tools/og_shots.js`, tạo thumbnail, chèn khối `<!-- toritech:meta|top|foot -->` – chạy lại không nhân bản, nội dung artifact giữ nguyên), kiểm tra nhanh (mục 0), rồi commit & push `main`.
6. Ghi tóm tắt: đã thêm gì, vào hạng mục nào, đã bỏ qua gì và vì sao.


Loại "Mô phỏng 2.5D" được giữ (chủ sở hữu chốt 20/12/2026): canvas chỉ minh hoạ thêm, chữ và số liệu vẫn phải có trong HTML tĩnh.

## 6. Khi được yêu cầu "bổ sung trang"  _(chuyển từ SITE_GUIDE mục 6)_
Thêm hàm `p_<ten>()` trong `tools/build.py` (hoặc trang pháp lý trong `tools/legal.py`), thêm vào `pages` trong `main()`, thêm link ở `NAV`/footer nếu cần, build, kiểm tra, push. Giữ đúng mục 2–4. Trang nội dung tĩnh viết thẳng HTML: xem mục 7.


## 7. Trang HTML5 tĩnh ở thư mục gốc (chủ sở hữu 28/12/2026)
- Một số trang là **nguồn nội dung tĩnh**: nội dung viết thẳng trong file `.html`, không sinh bằng Python. Danh sách ở `STATIC_PAGES` trong `tools/build.py` (hiện có `noi-dau-va-lieu-thuoc-ai.html`).
- Sửa nội dung: sửa trực tiếp trong `<main>` của file đó (agent không chạy được Python cũng làm được). Không tạo lại file Python sinh nội dung cho trang, để không có hai nguồn.
- Build chỉ thay phần giữa `<!-- toritech:site-header -->…<!-- /toritech:site-header -->` và `<!-- toritech:site-footer -->…<!-- /toritech:site-footer -->` bằng header/footer chung, và đưa trang vào `sitemap.xml`. Không xoá hay sửa tay các marker này; thiếu marker thì build dừng báo lỗi.
- Thẻ `<head>` (title, description, canonical, OG/Twitter, JSON-LD) của trang tĩnh do người sửa trang tự giữ đúng; thêm dòng mô tả trang vào `llms.txt` qua `tools/build.py`.
- Trang `noi-dau-va-lieu-thuoc-ai.html`: không đổi trạng thái năng lực (`data-status` = `view` / `consult` / `request`) nếu chưa có bài viết hoặc xác nhận của chủ sở hữu; khi thêm/bớt dòng thì cập nhật cùng lúc số tình huống ở hero và `numberOfItems`, danh sách `itemListElement` trong JSON-LD. Theo chủ sở hữu (29/12/2026), trang không hiển thị khối "Cách sử dụng danh sách", thẻ thống kê, nhãn "Ví dụ câu hỏi:", nhãn trạng thái từng dòng và số tình huống từng nhóm; trạng thái chỉ thể hiện qua nút.
