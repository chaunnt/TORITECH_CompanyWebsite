# Skill: TORITECH – Quy tắc mâu thuẫn và quyết định của chủ sở hữu

Ghi các chỗ hai quy tắc nói ngược nhau và quyết định của chủ sở hữu. Khi gặp mâu thuẫn mới: ghi vào mục "Đang chờ", hỏi chủ sở hữu, không tự chọn; khi có quyết định, sửa mọi skill liên quan cho khớp và chuyển mục sang "Đã chốt".

## Đang chờ
(Không có.)

## Đã chốt ngày 28/12/2026
- **O. TORITECH MCP là production (thay mục N):** chủ sở hữu: "Đây là production luôn rồi, không phải thử nghiệm nên đừng viết tham khảo nữa. MCP production đang là https://torimcp.toritech.vn/mcp". `dang_hoat_dong: true`; biểu mẫu CredentialVault đã mở ngày 28/12/2026. Nội dung cài đặt viết như dịch vụ đang chạy, không gắn nhãn "tham khảo"/"thử nghiệm".
- **P. Gỡ trang Tài liệu kỹ thuật:** chủ sở hữu yêu cầu xoá `tai-lieu.html` (28/12/2026). Đường dẫn cũ chuyển hướng về `toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html` (qua `SITE_REDIRECTS`), menu, chân trang, sitemap, llms.txt và các skill trỏ về trang hướng dẫn MCP hoặc trang prompt `prompt-ket-noi-mcp-dich-vu-cong.md`.

## Đã chốt ngày 27/12/2026
- **K. Định vị và kiến trúc Content Strategy:** định vị thương hiệu TORITECH là **Enterprise AI Integration & Automation**. AI Connectivity (MCP/API/connectors) là năng lực kỹ thuật cốt lõi; AI Agent & Workflow Automation là năng lực thực thi; Enterprise AI Architecture, Security & Governance là năng lực kiến trúc và tin cậy. Giữ ba thị trường Public Services, Enterprise Systems và SME Business Operations. Giữ ba content pillar tương ứng; AI Vision & VMS và Booking & Orchestration là năng lực/dải bằng chứng liền kề, không phải pillar chiến lược ngang hàng. Bộ tài liệu chuẩn: `.github/skills/toritech-enterprise-content-strategy.md` và `.github/skills/content-strategy/`.
- **L. Ngôn ngữ nội dung:** song ngữ Việt–Anh; tiếng Việt là ngôn ngữ chính cho thị trường Việt Nam. Mỗi trang indexable chỉ dùng một ngôn ngữ; tiếng Anh dùng URL riêng sau khi kiểm tra build, canonical, sitemap và hreflang. Không xuất bản bản dịch mỏng.
- **M. Quyền Claude trong Content Strategy:** Claude chỉ là người viết bài. Claude nhận brief đã được duyệt, nghiên cứu và soạn/chỉnh sửa phần nội dung bài viết; không tự audit website, lập chiến lược, quyết định kiến trúc/URL, sửa template/navigation/metadata kỹ thuật, cập nhật sitemap/robots/llms.txt, tạo PR, deploy, merge hoặc xuất bản. AUREN phụ trách audit, chiến lược, brief, kiểm chứng, SEO/GEO, tích hợp nội dung, kỹ thuật và PR. Founder review và merge.
- **N. MCP service status** (đã thay bằng mục O ngày 28/12/2026): giữ `tools/mcp_modules.json` với `dang_hoat_dong: false` cho đến khi endpoint chính thức và luồng CredentialVault được xác minh theo skill MCP. Nội dung không được tuyên bố dịch vụ MCP đang hoạt động/production trước xác minh và phê duyệt.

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
