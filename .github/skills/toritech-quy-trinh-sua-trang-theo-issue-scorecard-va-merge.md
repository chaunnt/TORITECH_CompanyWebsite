# Skill: TORITECH – Quy trình sửa trang theo GitHub Issue, scorecard và merge

Gom từ `AGENTS.md` (20/12/2026). Áp dụng cho mọi agent (Claude, Copilot, Gemini, Codex, Cursor…) khi làm việc trên một trang.

## Phạm vi
Work only within the scope of the claimed GitHub Issue. Inspect the current page and related pages before editing. Never invent claims or report a change as complete without validating it. In the handoff, include changed paths, public URLs, checks and unresolved limitations.

## Mandatory workflow for every page issue

1. Before editing, the assigned agent must read the complete page and post a page-specific Baseline scorecard in that page's GitHub Issue, using the exact 7-dimension rubric and scorecard template in `.github/skills/toritech-content-quality-gate.md`.
2. The Baseline must include evidence, concrete defects, unverified items, and proposed Title/H1/meta description. Never invent or guess a score from the filename or metadata.
3. Wait for the Coordinator to confirm the scope and direction before implementation. Do not let multiple agents edit the same page concurrently.
4. Keep each PR limited to its assigned page unless the Coordinator approves a cross-page change.
5. After implementation, post the Final scorecard using the same rubric, including the PR link, test evidence, unresolved issues and before/after score delta.
6. An independent Reviewer verifies the page and scorecard before merge.
7. After editing a project article or its catalog entry, run `python3 tools/build.py` before handoff so same-category and cross-category links, category pages, sitemap, robots.txt and llms.txt are regenerated. Inspect generated HTML and verify local links/anchors. Do not claim the build passed unless it was actually run. Agents that cannot run Python follow `toritech-build-script-them-du-an-artifact-va-deploy.md` section 0c and must not merge until the "Kiểm tra build website" workflow is green.

The page issues are work requests, not pre-existing audit reports. No page should be described as audited or scored until its Baseline scorecard has actually been completed and posted.

**Ngoại lệ (chủ sở hữu chốt 20/12/2026):** khi chủ sở hữu yêu cầu trực tiếp "sửa xong merge", agent merge ngay sau khi đã đăng Final scorecard, không chờ Coordinator duyệt bước 3 hay Reviewer độc lập bước 6.
Lưu ý bước 7: HTML trên `main` hiện lệch với `tools/` (chạy build đổi khoảng 37 trang). Việc đồng bộ lại là một việc riêng, chưa làm; đến khi xong, chỉ commit các trang thuộc phạm vi issue và ghi rõ trong PR – xem `toritech-build-script-them-du-an-artifact-va-deploy.md`.

## Strategic and quantitative-content rules (mandatory)
Read and apply all shared skills, especially:
- `.github/skills/toritech-ai-first-strategy.md`
- `.github/skills/toritech-evidence-metrics-benchmark.md`

All pages must support TORITECH's AI-First identity and current AI Connectivity focus across Public Services, ERP and SME. Reframe legacy products around AI connectivity without inventing AI functionality or erasing verified history. Distinguish live, tested, proposed and roadmap capabilities. Treat metrics as evidence: never fabricate numbers or security claims; benchmark manual operation, AI browser/UI operation and AI via MCP fairly. Complete the strategic-fit and evidence review in the page issue before implementation.

Thứ tự ưu tiên khi quy tắc khác nhau: yêu cầu trực tiếp của chủ sở hữu → các skill trong `.github/skills/` → mọi file khác (chỉ được trỏ về skill, không đặt quy tắc riêng).
