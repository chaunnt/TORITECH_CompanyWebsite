# TORITECH Website — Handoff to VERAN

**Handoff target:** VERAN  
**Prepared:** 2026-12-27  
**Current PR:** https://github.com/chaunnt/TORITECH_CompanyWebsite/pull/87  
**Branch:** docs/enterprise-content-strategy-2027

## 1. Purpose

AUREN has completed the repository-level content and structure audit and prepared the Enterprise AI Integration & Automation strategy. VERAN takes over ongoing website content operations after the release blockers below are resolved. The goal is to maintain a credible, useful website — not to publish at a fixed daily quota.

## 2. Approved positioning

- Brand: **Enterprise AI Integration & Automation**.
- Core capability: AI Connectivity via MCP, APIs and connectors.
- Execution capability: AI Agent & Workflow Automation.
- Trust capability: Enterprise AI Architecture, Security & Governance.
- Markets: Public Services, Enterprise Systems, SME Business Operations.
- AI Vision & VMS and Booking & Orchestration remain adjacent capabilities and proof domains, not equal content pillars.
- Vietnamese is primary for Vietnam. Do not publish English editions until URL, canonical, hreflang, navigation and build support are designed.

Read first:
- `.github/skills/toritech-enterprise-content-strategy.md`
- `.github/skills/content-strategy/05-editorial-guidelines.md`
- `.github/skills/content-strategy/09-quality-gate-and-pr-workflow.md`
- `.github/skills/content-strategy/11-repository-audit-baseline.md`

## 3. Release blockers — do not publish or promote until resolved

1. **Build check:** PR #87 currently has a failed workflow. `tools/build.py` runs, but five generated HTML files do not match their generators. Fix the source generators first, regenerate output, and require a green build check before merge.
2. **MCP availability (resolved 28/12/2026):** the Founder confirmed TORITECH MCP `https://torimcp.toritech.vn/mcp` is production; `dang_hoat_dong` is `true`, `tai-lieu.html` was removed (redirects to `toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html`) and setup is the agent prompt `prompt-ket-noi-mcp-dich-vu-cong.md`. NOVARIACE MCP remains a separate service.
3. **Security boundary:** TORITECH commitments cover only MCP/API/connectors and related components TORITECH directly designs, develops or operates, for the exact deployment verified. Do not promise how Claude, ChatGPT, Gemini, Copilot or another model provider stores, retains, trains on or processes inference data.
4. **Generator claims:** `tools/legal.py` and `tools/build.py` still contain implementation-specific claims (encryption algorithm, retention periods, audit-log behavior, data location, On-Premise, uptime/RTO/RPO). Verify each with the technical owner or rewrite as per-deployment controls in a signed appendix. Do not manually edit generated HTML as the only fix.
5. **Directory preview:** `du-an/review-tram-dang-kiem.html` displays real-looking ratings, reviews, counts and a demo booking URL. Confirm data provenance, label sample values clearly, and disable the demo booking route from appearing operational. Consider noindex while it remains a preview.
6. **Benchmark:** the commercial MCP page links to `benchmark-danh-gia-hieu-qua-mcp.html`, but the generated file is absent from the branch. Generate and include it with evidence/status labels, or remove the link until it exists.

## 4. VERAN operating responsibilities

After release, VERAN owns:
- Routine website content operations and article publication from approved briefs.
- Checking current page status, related pages and internal links before drafting.
- Maintaining project status labels: Production, Tested, Demo, Interactive model, Proposed architecture, Illustrative or Unverified — only when supported by evidence.
- Keeping Vietnamese primary and avoiding duplicate/cannibalizing pages.
- Updating published article metadata, related links and sitemap/build outputs through the approved workflow.
- Reporting missing evidence or owner decisions instead of guessing.

AUREN retains:
- Strategic positioning and content architecture.
- Technical SEO/GEO/AIO architecture, site-wide audits and quality gate.
- Security/privacy/legal claim review and integration architecture.
- Technical repository changes, build verification, release preparation and PR merge.
- No production deployment without separate authorization.

Claude is article-writer only: receives approved briefs and returns drafts with sources; it does not audit, set strategy, change templates/URLs, open PRs, merge or deploy.

## 5. Editorial rules

- Do not create an article solely because a keyword exists.
- Do not mechanically publish the 24 planned MCP topics. Cluster by search intent and user task; combine overlapping topics.
- Each article needs a clear reader problem, practical workflow, verified capabilities, limitations, evidence and contextual internal links.
- Clearly distinguish live product, demo, proposed architecture and illustrative simulation.
- Never claim a government partnership, production deployment, customer outcome, benchmark result, security control or integration unless evidence exists.
- For MCP security content, distinguish TORITECH-controlled components, customer configuration and third-party model-provider processing.
- Do not expose credentials, real personal data, unapproved partner details or private documents.
- Keep marketing pages paragraph/card-first. Tables are allowed where they materially help legal/technical reference pages; a structured directory needs an explicit exception and mobile review.

## 6. Release and handoff checklist

- [x] Founder confirmed 27/12/2026: https://novariace.toritech.vn/MCP is active and OAuth is available; website copy must distinguish it from the inactive TORITECH module catalog.
- [ ] Source generators corrected; generated HTML regenerated.
- [ ] Build-check workflow green.
- [ ] Broken benchmark link resolved.
- [ ] Directory preview data provenance and booking route verified.
- [ ] Security, privacy, DPA and SLA statements verified or scoped to the actual deployment.
- [ ] PR #87 reviewed and merged by AUREN after release gates pass.
- [ ] Production deployment performed only by the authorized release process.
- [ ] VERAN receives the merged strategy, approved editorial backlog and current page-status register.

**Important:** this handoff document does not mean the PR has been merged, the website deployed, or all operational/security claims independently verified.
