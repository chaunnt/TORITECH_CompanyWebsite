# Agent instructions — TORITECH website

Before working on any website page, read:
1. `.github/skills/README.md`
2. `.github/skills/toritech-ai-first-strategy.md`
3. `.github/skills/toritech-digital-presentation.md`
4. `.github/skills/toritech-evidence-metrics-benchmark.md`
5. `.github/skills/toritech-public-evidence-claims.md`
6. `.github/skills/toritech-content-quality-gate.md`
7. `.github/skills/toritech-url-tinh-khong-animation.md` (project rules: URL ≥ 5 words, no MP4 export button, no JavaScript animation for content/data, no "phạt nguội").

These shared skills are the single source of truth for page writing, presentation, customer-first terminology, SEO/GEO/AIO, evidence and QA. Do not duplicate or override them in agent-specific files.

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


## Strategic and quantitative-content rules (mandatory)
Read and apply all shared skills, especially:
- `.github/skills/toritech-ai-first-strategy.md`
- `.github/skills/toritech-evidence-metrics-benchmark.md`

All pages must support TORITECH's AI-First identity and current AI Connectivity focus across Public Services, ERP and SME. Reframe legacy products around AI connectivity without inventing AI functionality or erasing verified history. Distinguish live, tested, proposed and roadmap capabilities. Treat metrics as evidence: never fabricate numbers or security claims; benchmark manual operation, AI browser/UI operation and AI via MCP fairly. Complete the strategic-fit and evidence review in the page issue before implementation.


## 7. Article readability and compliance rules
Follow the single source of truth in .github/skills/README.md and .github/skills/toritech-digital-presentation.md. For public solution and project articles, lead with customer problem, solution and capabilities; put technical details below. Use short paragraphs, no tables and no horizontal-scroll content. Code samples go to tai-lieu.html#thu-nghiem-mcp; benchmark methods and results go to benchmark-danh-gia-hieu-qua-mcp.html. Every software/data article includes context-appropriate legal references checked against official sources. Do not create agent-specific variations of these rules.
