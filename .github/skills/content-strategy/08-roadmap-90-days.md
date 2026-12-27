# 08 — 90-Day Editorial & Optimization Roadmap

## Planning assumptions

This roadmap starts after the strategy PR is merged and the Founder approves the first implementation issue. It is a 90-day sequence, not a promise of a fixed article count. Quality, evidence and engineering capacity take priority over publishing volume.

The existing daily MCP/module content calendar remains a separate operating stream. Coordinate to avoid duplicate topics; do not silently cancel it.

## Phase 0 — Baseline and inventory (Days 1–7)

- Read every shared skill and this strategy package.
- Compare production crawl with repository sitemap and source files.
- Inventory each public URL: page type, primary intent, pillar, market, status, evidence, metadata, canonical, links and action.
- Inspect `tools/projects.json`, `tools/mcp_modules.json`, `llms.txt`, `robots.txt` and `sitemap.xml`.
- Record the MCP service status as unverified/inactive until the existing `dang_hoat_dong: false` flag is changed through owner-approved verification.
- Identify duplicated intent, thin pages, orphan pages and unsupported claims.
- Establish Search Console and analytics baselines if access is available.
- Create an issue backlog with priority, risk, owner and dependencies.

**Deliverable:** baseline audit, URL map, content gap list and proposed page-by-page issues. No mass edits.

## Phase 1 — Core positioning and flagship pages (Days 8–30)

Priority:
1. Home page positioning and customer pathways.
2. About and Company Profile consistency.
3. Existing MCP / AI connectivity solution page.
4. Existing MCP technical guide and docs separation.
5. Trust Center and status/evidence clarity.
6. AI Agent & Workflow Automation pillar page brief and draft.
7. Enterprise AI Architecture pillar page brief and draft.

Actions:
- Resolve overlap between the MCP solution page and MCP guide.
- Make the three content pillars and three target markets discoverable.
- Clarify what is available now, tested, demo or proposed.
- Improve page metadata, entity descriptions, CTA and internal links.
- Prepare the first English editions only after the language URL/build approach is approved.

**Deliverable:** approved flagship-page PR(s), content briefs for all three pillars and first English localization proposal.

## Phase 2 — Depth, proof and technical authority (Days 31–60)

Publish or improve, subject to issue approval:
- 3–4 P1 articles: MCP basics, MCP vs REST API, enterprise AI integration architecture, MCP security/permissions.
- 2–3 P2 articles: AI Agent vs chatbot/RPA, human-in-the-loop, agent workflow design.
- 2 P3 articles: enterprise AI architecture and AI data governance.
- 2–3 project pages refreshed with precise status, scope, diagrams and evidence.
- Integration capabilities page proposal, only for verified integrations.
- MCP registry proposal, only for public and verified modules; respect `dang_hoat_dong: false` and `khong_cong_bo`.

Every article needs a unique intent, original value, references, legal context where applicable, internal links and a scorecard.

**Deliverable:** first topic cluster, verified proof pages and updated documentation links.

## Phase 3 — Market application and bilingual expansion (Days 61–90)

- Create or improve one market hub at a time: Enterprise Systems first, then SME Business Operations, then Public Services, subject to evidence and demand.
- Develop 2–3 workflow-led case studies across the markets.
- Publish 2–3 additional P2/P3 articles based on Search Console and lead questions.
- Localize priority pages into English if the technical language architecture is ready.
- Improve AI Vision & VMS and Booking pages as adjacent capability domains without making them compete with the core brand story.
- Run the fixed GEO/LLM prompt set and record accuracy/citation observations.
- Review qualified leads, conversion paths and content-assisted inquiries.

**Deliverable:** 90-day review with performance, evidence maturity, technical debt and next-quarter priorities.

## Priority order

P0 — correctness and trust:
- Fix inaccurate status, unsupported claims, privacy/legal gaps and broken canonical/indexing.
- Protect existing URLs and confidential content.

P1 — commercial clarity:
- Home, About, MCP/AI Integration solution, AI Agent offer, Trust Center, Contact.

P2 — authority:
- Pillar pages, technical docs, Engineering articles, case studies.

P3 — expansion:
- English editions, additional market hubs, adjacent AI Vision / Booking content.

## Capacity guidance

A practical initial cadence is 1–2 high-quality editorial deliverables per week, plus existing operational MCP content, rather than a forced daily blog cadence. A deliverable can be a page refresh, article, documentation improvement or evidence-backed case study. Adjust after observing review capacity and actual results.

## Weekly review

Track:
- Issues opened / approved / blocked.
- Briefs approved.
- Drafts and PRs opened.
- PR review time and rework.
- Published pages and their quality scores.
- New or corrected evidence.
- Search/indexing changes.
- Qualified inquiries and content-assisted conversions.
- GEO/LLM observations, with prompt/date/provider.

Do not report a target as achieved until the relevant data has been measured.
