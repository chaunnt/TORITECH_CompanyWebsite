# TORITECH Shared Website Skills

**Nguồn quy tắc duy nhất của website (chủ sở hữu 20/12/2026).** Mọi quy tắc nằm trong thư mục `.github/skills/`. `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `tools/SITE_GUIDE.md` và file của agent khác chỉ ghi chú trỏ về đây, không chứa quy tắc riêng.

All agents working on this repository must read the shared skills before creating or editing website pages.

## Cách thêm hoặc đổi một quy tắc
1. Ghi quy tắc vào đúng skill theo chủ đề (danh sách bên dưới); không ghi vào AGENTS.md, SITE_GUIDE hay file của từng agent.
2. Tìm trong toàn bộ `.github/skills/` các dòng cũ nói khác đi (`grep -rn` theo từ khoá) và sửa luôn trong cùng PR. Không chắc bên nào đúng thì ghi vào `toritech-quy-tac-dang-mau-thuan-cho-chu-so-huu-chon.md` và hỏi chủ sở hữu.
3. Kiểm lại các trang đang có theo quy tắc mới (đếm số trang vi phạm) và ghi kết quả trong PR.

## Skills
- [AI-First Strategy & Editorial Direction](./toritech-ai-first-strategy.md) — strategic positioning, three target domains, legacy-product reframing and AI-connectivity narrative.
- [Enterprise Content Strategy](./toritech-enterprise-content-strategy.md) — approved 2027 positioning, content architecture, three pillars, current-page mapping, keyword clusters, bilingual editorial rules, SEO/GEO/AIO/E-E-A-T/LLM discovery, internal linking, roadmap and Founder-review PR workflow. Read every linked document in `content-strategy/`.
- [Repository audit baseline](./content-strategy/11-repository-audit-baseline.md) — 58-URL structural inventory, P0/P1/P2 findings, source-level page checks and audit limitations.
- [Claude writer handoff](./content-strategy/12-claude-writer-handoff.md) — short copy/paste prompt and strict article-writer-only scope.
- [VERAN website handoff](./content-strategy/13-veran-website-handoff.md) — release blockers, ongoing content responsibilities and release checklist.
- [Evidence, Metrics & Comparative Benchmarking](./toritech-evidence-metrics-benchmark.md) — mandatory measurement, fair comparison and substantiation of quantitative claims.
- [Public Evidence & Honest Claim Framing](./toritech-public-evidence-claims.md) — how to use credible public sources when internal results are unavailable; bounded claims for automation, 24/7 operation and subscription/infrastructure costs.
- [Digital Presentation & Page Authoring](./toritech-digital-presentation.md) — content strategy, page structure, visual storytelling, SEO/GEO/AIO and implementation.
- [Content Quality Gate](./toritech-content-quality-gate.md) — review rubric, release gates and final QA checklist.
- [URL, nội dung tĩnh, minh hoạ 2.5D](./toritech-url-du-nghia-noi-dung-tinh-minh-hoa-2-5d-khong-xuat-mp4.md) — quy tắc đặt tên: URL và mọi tên trang/file đăng lên site (kể cả .md) ≥ 5 từ, không nút Xuất MP4, chữ/số liệu có sẵn trong HTML tĩnh, nên có cảnh 2.5D ở trang giải pháp, không dùng chữ "phạt nguội".
- [Quy trình sửa trang theo issue, scorecard và merge](./toritech-quy-trinh-sua-trang-theo-issue-scorecard-va-merge.md) — Baseline/Final scorecard, phạm vi PR, thứ tự ưu tiên (gom từ AGENTS.md).
- [Bảo mật nội dung, tên đối tác và từ ngữ cấm](./toritech-bao-mat-noi-dung-ten-doi-tac-va-tu-ngu-cam.md) — công văn không đăng, tên được phép nêu (kể cả ngoại lệ trang ý tưởng mô hình), quy tắc ảnh minh hoạ, không "phạt nguội", không đếm số dự án (gom từ SITE_GUIDE 0a).
- [Cấu trúc trang và tiêu chuẩn biên tập](./toritech-cau-truc-trang-va-tieu-chuan-bien-tap-bai-viet.md) — kiến trúc nội dung, checklist biên tập, thứ tự bài giải pháp, trang MCP (gom từ SITE_GUIDE 0b, 2, 4, 9, 10 và AGENTS.md mục 7).
- [Build bằng script, thêm dự án/artifact và deploy](./toritech-build-script-them-du-an-artifact-va-deploy.md) — `tools/build.py`, `add_work.py`, đổi URL, đồng bộ artifact hằng ngày, agent không chạy được Python và workflow "Kiểm tra build website" (gom từ SITE_GUIDE 0, 1, 5, 6).
- [Trang pháp lý và căn cứ pháp luật](./toritech-trang-phap-ly-va-can-cu-phap-luat-bai-viet.md) — trang pháp lý bắt buộc, đoạn tuân thủ trong bài (gom từ SITE_GUIDE 3, 10).
- [Trang TORITECH MCP, lịch viết bài và tin mới](./toritech-lich-viet-bai-mcp-va-tin-moi-trang-chu.md) — tên miền torimcp.toritech.vn, danh sách module, lịch mỗi ngày một bài, khối "Bài viết mới nhất" trên trang chủ.
- [Quy tắc mâu thuẫn và quyết định của chủ sở hữu](./toritech-quy-tac-dang-mau-thuan-cho-chu-so-huu-chon.md) — các quyết định đã chốt và mục đang chờ; đọc trước khi làm.

## Shared editorial principle
Write for the customer, not for the technology. Lead with the real-world task or outcome. Explain technical terms such as MCP only after the reader understands what the solution helps them do.

Preferred MCP wording:
- Short label: **MCP – Kết nối AI với công cụ, dữ liệu và ứng dụng**
- Plain-language headline: **Để AI thực hiện công việc thực tế**
- Explanation: **MCP giúp AI kết nối với phần mềm, dữ liệu và công cụ bên ngoài để thực hiện các tác vụ theo quyền được cấp.**

Use these consistently where relevant; do not force the acronym into customer-facing headlines.

## Mandatory strategic and evidence rules
Every page must follow AI-First Strategy & Editorial Direction, Enterprise Content Strategy, Digital Presentation & Page Authoring, Evidence, Metrics & Comparative Benchmarking, Public Evidence & Honest Claim Framing, and Content Quality Gate. The strategic skill defines what TORITECH is and how legacy capabilities are reframed; the presentation skill defines page craft; the metrics skill governs numerical claims; the quality gate governs scoring and release.

## Release expectation
- Every new or materially revised page targets at least 90/100 under the shared Content Quality Gate; the published portfolio average must remain greater than 90/100.
- MCP solution pages must explain customer problems, solutions, capabilities and workflow first. They link to toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html for connection/setup instructions (the agent install prompt is prompt-ket-noi-mcp-dich-vu-cong.md) and to benchmark-danh-gia-hieu-qua-mcp.html for benchmark methods/results; do not duplicate either in the solution article. Every software/data article includes an applicable legal-basis paragraph.
- Project article linking is generated by `tools/du_an.py` when `python3 tools/build.py` runs: same-category links plus a small set of cross-category links. Run the build after adding/editing project articles and inspect generated links.
- All agents must use these shared skills. Agent-specific files (CLAUDE.md, GEMINI.md, etc.) may point here but must not create competing standards.
