# Skill: TORITECH Enterprise Content Strategy

This is the strategy index for the approved 2027 content program. Read every document in `.github/skills/content-strategy/` before planning or publishing new editorial content.

## Approved decisions
- Brand positioning: **Enterprise AI Integration & Automation**.
- Core capability narrative: connect AI models and agents to existing enterprise software, data and workflows through MCP, APIs and governed integrations; then automate bounded business tasks with explicit permissions and human oversight.
- Primary language: Vietnamese for the Vietnam market, with a deliberate English edition for priority pages and articles. Do not mix two full language versions into one page.
- Operating roles: AUREN (ChatGPT) owns content strategy, site audits, page/URL architecture, SEO/GEO, content briefs, evidence checks, technical implementation and PR preparation. Claude is a writing specialist only: researches and drafts/revises articles from an approved brief. Claude does not own site audits or strategy, choose URL architecture, edit site templates/navigation/technical metadata, run deployment or merge. Founder approves strategic changes and merges PRs.
- Strategic markets remain three: Public Services, Enterprise Systems (ERP and related enterprise software), and SME Business Operations.
- Core content pillars remain three: AI Integration & MCP; AI Agent & Workflow Automation; Enterprise AI Architecture, Security & Governance.
- AI Vision & VMS and Booking & Orchestration are adjacent capabilities / proof domains, not equal fourth and fifth brand pillars.

## Relationship to existing shared skills
This strategy supplements, and does not replace, the existing skills listed in `.github/skills/README.md`. In case of conflict, follow the owner-approved decision log and stop for Founder clarification where the decision is not explicit. Existing safety, confidentiality, legal, evidence, URL, build, page-quality and publishing rules remain mandatory.

## Documents
1. `content-strategy/00-brand-positioning.md`
2. `content-strategy/01-content-architecture.md`
3. `content-strategy/02-content-pillars.md`
4. `content-strategy/03-existing-page-mapping.md`
5. `content-strategy/04-keyword-and-topic-map.md`
6. `content-strategy/05-editorial-guidelines.md`
7. `content-strategy/06-search-and-discovery.md`
8. `content-strategy/07-internal-linking.md`
9. `content-strategy/08-roadmap-90-days.md`
10. `content-strategy/09-quality-gate-and-pr-workflow.md`
11. `content-strategy/10-entity-and-llm-guidelines.md`
12. `content-strategy/11-claude-writer-handoff.md`
12. `content-strategy/11-repository-audit-baseline.md`

## Non-negotiable operating rules
- Audit the current site and repository before proposing a new page. Prefer improving, consolidating or linking existing pages over creating near-duplicates.
- Never change an indexed URL, remove a page, merge pages or alter redirects without a Founder-approved issue and a migration plan.
- Never invent customers, deployments, partner relationships, production status, performance metrics, certifications, security guarantees or legal conclusions.
- Clearly label each capability as production, tested, demo, interactive model, proposed architecture, illustrative concept or unverified. A page kind or catalog status is not proof of production deployment.
- The current MCP catalog sets `dang_hoat_dong: false`. Do not describe the public TORITECH MCP service as live/production until the owner changes this flag after verifying the official endpoint and credential flow.
- Existing daily MCP/module publishing is a separate operational stream. Do not cancel, silently replace or conflate it with this 90-day editorial roadmap.
- New or materially revised public pages must meet the existing Content Quality Gate: at least 90/100 and no critical failures.
- Work is complete only when a PR is open with baseline/final scorecards where required, source/evidence notes, page mapping, QA results and explicit unverified items. Founder merges.

## Security and data-responsibility boundary
- Public security commitments in this content program are scoped to the MCP server, connectors, APIs, authorization controls, transport, logs and storage components that TORITECH directly designs, develops or operates, and only to features verified for the specific deployment.
- Do not imply TORITECH controls how Claude, ChatGPT, Gemini, Copilot or another third-party model provider stores, retains, trains on or otherwise processes prompts and inference data. Those practices are governed by the provider's current terms, product settings and customer account configuration.
- Explain the MCP data path: what the connector receives, what it forwards to the model/provider, what it stores or logs, and which party controls each stage. Never use blanket claims such as end-to-end encryption, all data stored in Vietnam, On-Premise availability, zero retention or immutable audit logs unless the exact scope is technically verified and documented for that deployment.
- Distinguish a TORITECH commitment (what our MCP components do) from a customer configuration requirement and a third-party provider commitment. Missing facts must be marked `[FOUNDER INPUT REQUIRED]` in internal drafts.

## Initial execution order
1. Read all shared skills.
2. Inventory sitemap, current HTML, generated sources, project catalog, MCP module catalog and current page links.
3. Build a baseline URL/content/evidence inventory. Do not assume repository source and deployed site are identical.
4. Propose changes in an issue before modifying public pages.
5. Implement only approved scope in a branch and open a PR.
