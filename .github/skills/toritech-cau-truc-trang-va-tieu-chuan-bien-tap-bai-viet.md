# Skill: TORITECH – Cấu trúc trang và tiêu chuẩn biên tập bài viết

Gom từ `tools/SITE_GUIDE.md` mục 0b, 2, 4, 9, 10 và `AGENTS.md` mục 7 (20/12/2026). Đọc cùng `toritech-digital-presentation.md`, `toritech-url-du-nghia-noi-dung-tinh-minh-hoa-2-5d-khong-xuat-mp4.md` và `toritech-content-quality-gate.md`.

## 0b. Quy tắc trình bày bắt buộc (chủ sở hữu 20/12/2026)  _(chuyển từ SITE_GUIDE mục 0b)_
- **Tên URL tối thiểu 5 từ**, không dấu, nối bằng gạch ngang, khớp tiêu đề trang (vd. `ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html` cho "Kết nối AI với phần mềm và dữ liệu (MCP)"). Đổi URL trang đã đăng: trang site thêm vào `SITE_REDIRECTS` trong `tools/build.py`, trang dự án thêm `old_href`; build sinh trang chuyển hướng (noindex, canonical về URL mới) và sitemap chỉ ghi URL mới. URL ngắn hiện có (`dat-lich.html`, `ai-vision-vms.html`, `lien-he.html`…) chỉ đổi khi có yêu cầu.
- **Không tạo nút "Xuất MP4"** hay công cụ dựng video trên trang. Mỗi trang chỉ một thanh công cụ (Chia sẻ, In/PDF) ở đầu trang, không lặp ở từng khối.
- **Bảng (chủ sở hữu chốt 20/12/2026)**: bài giải pháp và bài dự án dùng tiêu đề rõ và đoạn văn ngắn, không dùng bảng dữ liệu, bảng so sánh; thay bảng bằng các đoạn có tiêu đề hoặc thẻ giải thích. Trang pháp lý (điều khoản, cookie, DPA, SLA…) và Hồ sơ năng lực được giữ bảng ngắn. Không trang nào có khối nội dung cần cuộn ngang trên điện thoại. Nội dung và số liệu phải có sẵn trong HTML tĩnh; minh họa dùng HTML/CSS, SVG tĩnh hoặc cảnh 2.5D theo `toritech-url-du-nghia-noi-dung-tinh-minh-hoa-2-5d-khong-xuat-mp4.md` mục 3.
- **Không dùng chữ "phạt nguội"** trên website (nhạy cảm); dùng cách nói chung như "tiện ích giao thông", "tra cứu thông tin phương tiện".
- **Tách nội dung giới thiệu và tài liệu chuyên sâu**: bài giải pháp chỉ dẫn tới trang benchmark riêng benchmark-danh-gia-hieu-qua-mcp.html; chỉ dẫn tới tai-lieu.html#thu-nghiem-mcp cho code sample, cấu hình và ví dụ API. Không đưa bảng benchmark, log chạy thử hoặc code sample vào bài giải pháp. Số liệu ước tính phải được gắn nhãn và lưu trong trang benchmark hoặc tài liệu tương ứng. (Chủ sở hữu chốt 20/12/2026: số liệu ước tính chỉ đặt ở trang benchmark.)
- Được phép nêu (chủ sở hữu 20/12/2026): TTDK – Đặt lịch đăng kiểm (ttdk.com.vn), TAMOVE (tamove.vn), "Đối tác chiến lược mảng giao thông và dịch vụ công của MoMo và ZaloPay".



## 2. Kiến trúc nội dung (Platform Hub)  _(chuyển từ SITE_GUIDE mục 2)_
- Header: Giải pháp (AI Vision & VMS · Nền tảng Đặt lịch · Hệ sinh thái MCP) · Dự án (menu: Tất cả + 4 hạng mục) · Bảo mật & Tuân thủ · Tài liệu kỹ thuật · Về chúng tôi · CTA "Liên hệ tư vấn".
- Hero: 2 luồng CTA – Doanh nghiệp/Đối tác ("Đặt lịch Demo", "Khám phá MCP") và Cơ quan quản lý/Hạ tầng ("Hồ sơ năng lực & Tiêu chuẩn kỹ thuật").
- 3 trụ cột (`cat`): `vision` = AI Camera Vision & VMS · `booking` = Đặt lịch & Điều phối · `mcp` = MCP & AI Agent (Dịch vụ công / Doanh nghiệp / Trợ lý nhân viên).
- Mục phụ `game` = Game & Giải trí (game, mô phỏng giải trí do công ty làm) – không có trang giải pháp riêng.
- **Mọi dự án/hồ sơ phải có `cat`** (build báo lỗi nếu thiếu). Cấu hình hạng mục: `CATS` trong `build.py`.
- Cấu trúc URL dự án:
  - `du-an.html` – "Dự án & Mô hình", chia section theo hạng mục (không có công văn/hồ sơ đề xuất).
  - Trang hạng mục: `du-an-ai-vision-vms.html`, `du-an-dat-lich.html`, `du-an-mcp-ai-agent.html`, `du-an-game-giai-tri.html` (thẻ dùng **ảnh WebP**, không nhúng iframe/HTML5 – nhẹ trang).
  - Trang dự án: `du-an/<ten-khong-dau>.html` (HTML gốc artifact + khối build chèn: header chung về trang hạng mục, chân trang có danh sách cùng hạng mục). Ảnh: `assets/img/du-an/<ten>.jpg` (OG 1200×630) và `assets/img/du-an/thumb/<ten>.webp`.
- Phần **Phản biện** trong trang dự án là nội dung viết tay (khối `<section id="phan-bien">` ngay trước `<!-- toritech:foot -->`), không nằm trong marker của build → build giữ nguyên. Khi thay bản HTML mới của artifact, phải giữ/viết lại phần này.
- Trang dự án viết trực tiếp cho website (không có artifact): `artifact_slug` dạng `site-<ten>` (ví dụ `site-vmgportal`, `site-bao-hiem-zns`), dùng `../assets/css/site.css`.
- Trang Liên hệ: **không có form**; chỉ nút bấm trực tiếp Email (mailto, tiêu đề theo `?topic=`), Gọi, Zalo.
- Mỗi giải pháp: nêu vấn đề và giải pháp trước; tiếp theo là khả năng, lợi ích theo vai trò, quy trình, căn cứ pháp lý, rồi mới đến chi tiết kỹ thuật và dự án liên quan. Dùng paragraph ngắn; nên có cảnh minh hoạ 2.5D cho sinh động (nội dung vẫn có sẵn bằng chữ); không dùng bảng hoặc cuộn ngang.
- Footer 4 cột (Pháp nhân · Sản phẩm · Tài nguyên · Pháp lý) + dải pháp lý.
- Mọi trang: một thanh công cụ ở đầu trang gồm Chia sẻ (FB, Zalo, LinkedIn, X, Telegram, Email, copy, Web Share) và In/PDF; **không** có nút Xuất MP4; OG image, JSON-LD, canonical; cập nhật `sitemap.xml`, `llms.txt` (build.py tự làm).



## 4. Tiêu chuẩn biên tập (Editorial checklist)  _(chuyển từ SITE_GUIDE mục 4)_
| Hạng mục | Đạt | Loại bỏ |
|---|---|---|
| Mở bài | Nêu vấn đề & giá trị trong 3 câu đầu | Vòng vo, định nghĩa sách giáo khoa |
| Nội dung | Ví dụ thực tế, cơ chế kỹ thuật, số liệu có nguồn | Hứa hẹn chung chung, số liệu bịa |
| Trình bày | H1 duy nhất, H2/H3 cụ thể, đoạn ngắn, paragraph có tiêu đề, ảnh/diagram tĩnh co giãn, cảnh 2.5D minh hoạ thêm | Bảng trong bài giải pháp/dự án, danh sách dày, khối chữ đặc, cuộn ngang |
| Văn phong | Chuyên gia, điềm tĩnh; giải thích viết tắt lần đầu (MCP, VMS, RBAC, SLA…) | "Siêu phẩm", "số 1", "duy nhất" |
| An toàn dữ liệu | Che khuôn mặt, biển số, SĐT cá nhân, CCCD, API key/token; dùng dữ liệu giả lập | Lộ thông tin thật |
| Chuyển đổi | CTA đúng ngữ cảnh (giữa bài + cuối bài) | Kết thúc cụt |
| **Phản biện cuối bài** | Khi **soạn nội dung** (artifact, trang giải pháp, bài viết, đề xuất), người viết **tự viết** phần **Phản biện** ở cuối, nằm trong thân bài: "Vì sao nên làm" (giá trị, lý do làm ngay) và "Nếu không làm thì sao" (hậu quả, rủi ro, chi phí cơ hội) – lập luận riêng cho bài toán, có căn cứ, không bịa số liệu. **Không** sinh tự động bằng script/footer, không dùng câu mẫu lặp lại giữa các bài | Thiếu phản biện; phản biện chung chung, dán khuôn, doạ dẫm |
| SEO/GEO | Từ khoá ở H1/100 chữ đầu/1 H2/meta; câu trả lời trực diện dưới tiêu đề dạng câu hỏi; alt ảnh | — |
| Form | Ô đồng ý **không** tick sẵn | Tick sẵn |
| **Đếm số dự án** (chủ sở hữu 14/12/2026) | Nút/đoạn dẫn ghi chung: "Xem tất cả dự án", "Các dự án … chia theo hạng mục"; nhãn hạng mục chỉ ghi "Hạng mục" | Ghi số lượng dự án/mục ("Xem tất cả 26 dự án", "Hạng mục · 4 mục", "26 dự án và mô hình…"), kể cả sinh tự động bằng `len(...)` trong `tools/build.py` |
- Không công bố: chứng nhận (ISO, SOC 2…) chưa có; danh sách đối tác chưa ký (chỉ ghi "khả năng tích hợp").


## 9. MCP/API pages, internal links and release score  _(chuyển từ SITE_GUIDE mục 9)_
- MCP and common REST API are complementary integration surfaces. When available, publish the verified MCP endpoint path (current NOVARIACE × TORITECH endpoint: `/MCP`) and link to the technical docs. Show only verified API routes and sanitized examples.
- MCP solution pages should include a static, accessible architecture/data-flow diagram; request/response examples; connector status labels; and a benchmark protocol. Never present illustrative values as measured.
- Project article pages receive related links from `tools/du_an.py`: same-category works plus a small sample from other public categories. `tools/add_work.py` updates the catalog; `python3 tools/build.py` regenerates pages, links, sitemap, robots and llms.txt.
- After adding or editing an article, run the build and inspect generated links for local path/anchor validity. Confirm same-category and cross-category links are relevant, not merely present.
- Every new or materially revised page must score at least 90/100 under `.github/skills/toritech-content-quality-gate.md`; portfolio mean target is greater than 90/100. No score inflation and no release with critical failures.
- Agent-specific instruction files must point to the shared skills; do not create parallel SEO/editorial standards in CLAUDE.md, GEMINI.md or other agent-specific files.


## 9b. Trang MCP Dịch vụ công và bài theo tính năng (chủ sở hữu 25/12/2026)
- Một trang duy nhất `mcp-dich-vu-cong-ket-noi-tro-ly-ai.html` (tham khảo cách trình bày trang MCP của SePay): hướng dẫn cài đặt từng bước cho Claude, ChatGPT, Claude Code; nút CTA mở trang Connectors của Claude và đăng ký khoá; danh sách module và tính năng; bảo mật; tóm tắt điều khoản kèm link trang pháp lý; phản biện; FAQ.
- Mỗi tính năng có thể là một bài riêng (không bắt buộc gộp cả module). Bài hướng dẫn và bài giải pháp đều theo chuẩn bài viết chung ở skill này (vấn đề → giải pháp → tính năng → cách hoạt động → lợi ích → bảo mật, pháp lý → phản biện → CTA). Danh sách và lịch viết: `tools/mcp_dich_vu_cong.json`.
- Không đưa địa chỉ máy chủ thật, apikey, credentialHash, tài khoản hay dữ liệu khách hàng lên trang; địa chỉ kết nối ghi dạng `https://<máy chủ>/mcp?apikey=<khoá riêng>`.
- Giá dùng đúng mức ở quyết định J (`toritech-quy-tac-dang-mau-thuan-cho-chu-so-huu-chon.md`). Tên VNeTraffic, Saladin chưa được phép nêu trên trang dịch vụ: dùng "ứng dụng giao thông của cơ quan quản lý", "nền tảng bảo hiểm".

## 10. Thứ tự nội dung và cách trình bày bài giải pháp (chủ sở hữu 20/12/2026)  _(chuyển từ SITE_GUIDE mục 10)_
- Ưu tiên người đọc: Vấn đề → Giải pháp → Tính năng/công việc có thể thực hiện → Cách hoạt động → Lợi ích → Bảo mật và căn cứ pháp lý → Triển khai → Chi tiết kỹ thuật → Benchmark tham khảo → FAQ/CTA.
- Các phần kỹ thuật, kiến trúc chi tiết và số liệu benchmark đặt sau nội dung giải pháp. Bài giải pháp chỉ có một đoạn giới thiệu và link sang trang benchmark riêng benchmark-danh-gia-hieu-qua-mcp.html; không chép lại phương pháp, nhóm đối chứng hoặc kết quả vào bài.
- Code sample, payload, endpoint thử nghiệm và hướng dẫn cấu hình đặt trong tai-lieu.html#thu-nghiem-mcp, không đặt trong bài giới thiệu.
- Nội dung bài viết trình bày bằng heading và paragraph ngắn; không dùng bảng (trừ trang pháp lý và Hồ sơ năng lực, xem mục 0b), không tạo khối cuộn ngang hoặc nội dung bắt người đọc cuộn ngang trên mobile. Thay bảng bằng các đoạn có tiêu đề hoặc card có đoạn mô tả.
- Mọi bài viết phần mềm, dữ liệu, AI hoặc dịch vụ số phải có đoạn Tuân thủ pháp luật và bảo vệ dữ liệu, nêu văn bản phù hợp với phạm vi thực tế, ngày hiệu lực và link nguồn chính thức. Không dùng danh sách luật như một tuyên bố chứng nhận tuân thủ.
- Tên luật cần được cập nhật theo ngày viết. Tại 20/12/2026, sàng lọc Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15, NĐ 356/2025/NĐ-CP, Luật An ninh mạng 116/2025/QH15, Luật Dữ liệu 60/2024/QH15; Luật An ninh dữ liệu 39/2026/QH16 sẽ có hiệu lực 01/07/2027.


## Quy tắc đọc và tuân thủ bài viết  _(chuyển từ AGENTS.md mục 7)_
Follow the single source of truth in .github/skills/README.md and .github/skills/toritech-digital-presentation.md. For public solution and project articles, lead with customer problem, solution and capabilities; put technical details below. Use short paragraphs, no tables (legal pages and the company profile may keep short tables, owner decision 20/12/2026) and no horizontal-scroll content. Code samples go to tai-lieu.html#thu-nghiem-mcp; benchmark methods and results go to benchmark-danh-gia-hieu-qua-mcp.html. Every software/data article includes context-appropriate legal references checked against official sources. Do not create agent-specific variations of these rules.
