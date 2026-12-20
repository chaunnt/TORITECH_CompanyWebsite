# Skill: TORITECH – Quy trình sửa trang theo GitHub Issue, scorecard và merge

Gom từ `AGENTS.md` (20/12/2026). Áp dụng cho mọi agent (Claude, Copilot, Gemini, Codex, Cursor…) khi làm việc trên một trang.
> Chỗ có ký hiệu ⚠ đang mâu thuẫn với quy tắc khác, chờ chủ sở hữu chọn: xem `toritech-quy-tac-dang-mau-thuan-cho-chu-so-huu-chon.md`.

## Phạm vi
Work only within the scope of the claimed GitHub Issue. Inspect the current page and related pages before editing. Never invent claims or report a change as complete without validating it. In the handoff, include changed paths, public URLs, checks and unresolved limitations.

## Mandatory workflow for every page issue

1. Before editing, the assigned agent must read the complete page and post a page-specific Baseline scorecard in that page's GitHub Issue, using the exact 7-dimension rubric and scorecard template in `.github/skills/toritech-content-quality-gate.md`.
2. The Baseline must include evidence, concrete defects, unverified items, and proposed Title/H1/meta description. Never invent or guess a score from the filename or metadata.
3. Wait for the Coordinator to confirm the scope and direction before implementation. Do not let multiple agents edit the same page concurrently.
4. Keep each PR limited to its assigned page unless the Coordinator approves a cross-page change.
5. After implementation, post the Final scorecard using the same rubric, including the PR link, test evidence, unresolved issues and before/after score delta.
6. An independent Reviewer verifies the page and scorecard before merge.
7. After editing a project article or its catalog entry, run `python3 tools/build.py` before handoff so same-category and cross-category links, category pages, sitemap, robots.txt and llms.txt are regenerated. Inspect generated HTML and verify local links/anchors. Do not claim the build passed unless it was actually run.

The page issues are work requests, not pre-existing audit reports. No page should be described as audited or scored until its Baseline scorecard has actually been completed and posted.

⚠ Bước 3 và 6 (chờ Coordinator duyệt, Reviewer độc lập trước merge) khác cách làm khi chủ sở hữu yêu cầu trực tiếp "sửa xong merge" – xem mục B trong file mâu thuẫn.
⚠ Bước 7 (chạy `python3 tools/build.py` trước bàn giao) hiện làm đổi nhiều trang không liên quan vì HTML trên `main` đã lệch với `tools/` – xem mục D trong file mâu thuẫn.

## Strategic and quantitative-content rules (mandatory)
Read and apply all shared skills, especially:
- `.github/skills/toritech-ai-first-strategy.md`
- `.github/skills/toritech-evidence-metrics-benchmark.md`

All pages must support TORITECH's AI-First identity and current AI Connectivity focus across Public Services, ERP and SME. Reframe legacy products around AI connectivity without inventing AI functionality or erasing verified history. Distinguish live, tested, proposed and roadmap capabilities. Treat metrics as evidence: never fabricate numbers or security claims; benchmark manual operation, AI browser/UI operation and AI via MCP fairly. Complete the strategic-fit and evidence review in the page issue before implementation.

Thứ tự ưu tiên khi quy tắc khác nhau: yêu cầu trực tiếp của chủ sở hữu → các skill trong `.github/skills/` → mọi file khác (chỉ được trỏ về skill, không đặt quy tắc riêng).
