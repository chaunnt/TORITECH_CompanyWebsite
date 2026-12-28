# 03 — Existing Page & URL Mapping

## 1. Audit basis and limitations

Initial mapping was prepared from the repository's `main` branch on 2026-12-27 using:
- `sitemap.xml`
- root-level HTML files
- `tools/projects.json` (`works`, `docs`, `skipped`)
- `tools/mcp_modules.json`
- existing shared skills and page metadata.

This is a repository-based inventory, not a verified crawl of the deployed production site. Before any public-page edit, compare the deployed page, sitemap, source HTML and generator inputs. The repository README notes that `tools/` and generated HTML may be out of sync; do not run a full-site build and commit unrelated generated changes.

## 2. Main pages

### Brand and conversion
- `index.html` — Home / brand entity. Retain; evolve the hero and content narrative to Enterprise AI Integration & Automation without removing current evidence or legacy capabilities.
- `ve-chung-toi.html` — About / legal entity. Retain; align company description, capabilities and three market domains.
- `ho-so-nang-luc.html` — Company profile / procurement support. Retain; distinguish actual products, deployments, demos and proposals.
- `lien-he.html` — Contact / conversion. Retain; improve CTA clarity only within current no-form rule.

### Core solutions and adjacent capabilities
- `ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html` — Primary P1 solution / AI connectivity. Retain as the main commercial page candidate; audit for overlap with the MCP guide.
- `toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html` — Technical guide and module directory. Keep distinct from commercial solution page. Current module catalog says `dang_hoat_dong: false`; do not claim the MCP endpoint/service is live until verified and owner-approved.
- `ai-vision-vms.html` — Adjacent AI Vision & VMS solution. Retain; do not make it a fourth core pillar.
- `dat-lich.html` — Adjacent Booking & Orchestration solution. Retain; do not force it into the AI core narrative unless the relevant connector/agent capability is verified.

### Project hubs
- `du-an.html` — Portfolio hub. Retain; clearly separate deployed projects, tested integrations, demos, interactive models and proposals.
- `du-an-mcp-ai-agent.html` — Current MCP/AI Agent category hub. Retain; review taxonomy and avoid treating every item as production proof.
- `du-an-ai-vision-vms.html` — AI Vision portfolio category. Retain.
- `du-an-dat-lich.html` — Booking portfolio category. Retain.
- `du-an-game-giai-tri.html` — Game portfolio category. Keep as secondary portfolio content.

### Documentation and trust
- `tai-lieu.html` — Removed 28/12/2026 by the Founder; the old URL redirects to `toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html`, which now holds connection/setup instructions together with the agent prompt `prompt-ket-noi-mcp-dich-vu-cong.md`.
- `trust-center.html` — Trust Center. Retain as canonical security/governance hub; verify every claim and policy link.
- `dieu-khoan-su-dung.html` — Terms.
- `chinh-sach-bao-ve-du-lieu-ca-nhan.html` — Personal data protection.
- `chinh-sach-bao-mat-ai-mcp.html` — AI/MCP security policy.
- `mien-tru-trach-nhiem-dich-vu-cong.html` — Public-service data/service disclaimer.
- `thoa-thuan-xu-ly-du-lieu-dpa.html` — DPA.
- `cam-ket-chat-luong-sla.html` — SLA / service quality.
- `chinh-sach-thanh-toan-hoan-huy.html` — Payment/refund.
- `chinh-sach-cookie.html` — Cookie policy.
- `llms.txt`, `robots.txt`, `sitemap.xml` — discovery/technical resources; keep generated sources and deployed output synchronized through the approved build workflow.

## 3. Existing project pages — category mapping

The project catalog contains 35 public `works` entries at the audit date. Catalog category and `kind` describe how an artifact is grouped/presented; they do not independently prove production status. Preserve the existing URL and status wording unless a Founder-approved issue authorizes a change.

### AI Vision & VMS adjacent capability
- `du-an/kien-truc-du-lieu-dang-kiem.html`
- `du-an/ket-noi-du-lieu-tin-tuc-giao-thong.html`
- `du-an/giam-sat-bai-xe-hoc-duong.html`
- `du-an/giam-sat-giao-thong-phat-thai.html`

### Booking & Orchestration adjacent capability
- `du-an/dat-lich-da-kenh-phan-tan.html`
- `du-an/tram-giao-thong-so.html`
- `du-an/review-tram-dang-kiem.html`
- `du-an/dat-lich-thu-phi-use-case.html`
- `du-an/phan-mem-tra-cuu-thong-tin.html`
- `du-an/dieu-phoi-lich-dang-kiem-khi-thai-xe-may.html`

### AI Integration / MCP and connectors
- `du-an/van-thu-so-vi-pham-giao-thong.html`
- `du-an/dvc-connector-ai.html`
- `du-an/claude-van-hanh-nhan-tin-cskh-mcp.html`
- `du-an/tro-ly-ai-van-hanh-nen-tang-nhan-tin-sms-vmg.html`
- `du-an/tu-dong-ban-bao-hiem-xe-qua-zalo.html`
- `du-an/tro-ly-giao-thong-bao-hiem-tnds.html`
- `du-an/ai-ho-tro-thu-tuc-hanh-chinh-cong.html`
- `du-an/tro-ly-dong-hanh-tinh-than.html`
- `du-an/cong-chuyen-tiep-thong-bao-thue.html`
- `du-an/tro-ly-ai-thue-ho-kinh-doanh.html`
- `du-an/dang-ky-kenh-nhan-thong-bao-dong-y-ky-so.html`
- `du-an/doi-soat-hoa-don-dau-vao.html`
- `du-an/ke-toan-ai-mcp.html`
- `du-an/dvc-dvcbaohiemxahoi.html`
- `du-an/dvc-misaketoan.html`
- `du-an/dvc-office365email.html`
- `du-an/dvc-contentgenerator-phuong-an-ky-thuat.html`
- `du-an/quy-chuan-trinh-bay-ban-phuong-an-ky-thuat-du-an.html`
- `du-an/dvc-portalvmg.html`
- `du-an/toripal-goc-nghi-cham-soc-tinh-than-nhan-vien.html`
- `du-an/mo-hinh-cong-chuyen-tiep-van-ban-thong-bao-da-kenh.html`
- `du-an/dvc-gptcontentwriter-soan-bai-dang-theo-nganh-bang-tro-ly-ai.html`
- `du-an/tra-cuu-giay-to-xe-va-giay-phep-lai-xe-bang-tro-ly-ai.html`
- `du-an/doc-giay-chung-nhan-dang-kiem-phu-hieu-xe-tu-ma-qr-bang-tro-ly-ai.html`

### Game & Entertainment secondary portfolio
- `du-an/tran-bong-da-mo-phong-ngau-nhien-binh-luan-tieng-viet.html`

## 4. Suggested pillar mapping for projects

Use project pages as supporting examples, not as substitutes for educational articles:
- P1: connector architecture, MCP, API, tool exposure, data access and system integration. Candidate examples include DVC connector, MISA, Microsoft 365 email, VMG SMS, and QR/document lookup.
- P2: bounded agent workflows, multi-step tasks, approvals, exception handling and customer/employee workflows. Candidate examples include customer service, invoice reconciliation, tax support, document drafting and selected booking workflows.
- P3: consent, permissions, audit, data flow, security and governance. Candidate examples include consent registration, multi-channel notification architecture and relevant security controls.
- Adjacent: AI Vision / VMS and Booking & Orchestration pages remain in their existing categories; cross-link only where the AI integration is technically real or clearly proposed.

## 5. Internal and excluded resources

- `showcase/*.html` are legacy redirect paths. Do not treat them as canonical content destinations.
- `mcp.html` is a legacy short path/redirect artifact; do not use it as the preferred URL.
- `tools/projects.json` has a `skipped` collection. These items are excluded from public content for reasons including confidential correspondence, customer/internal records, third-party promotion or owner-review requirements. Never republish or summarize skipped content without explicit Founder approval.
- `tools/mcp_modules.json` currently has `dang_hoat_dong: false`. Module article status `da_dang` means the article is published in the catalogue; it does not prove the connector service is live in production.
- The existing daily MCP article schedule in `tools/mcp_modules.json` remains a separate publishing workflow and must be respected unless the Founder changes it.

## 6. Proposed action by page

- **Retain and refine:** Home, About, Company Profile, MCP solution page, MCP guide, AI Vision solution, Booking solution, Trust Center, Docs, Project hubs, Legal pages.
- **Audit for overlap:** MCP solution page vs MCP guide; AI Vision solution vs project hub; Booking solution vs booking portfolio hub.
- **Improve evidence/status:** every project page whose status is unclear; the portfolio hub; company profile; About page.
- **Create only after gap analysis:** three pillar pages, selected market hubs, engineering author pages, English editions, and new commercial pages.
- **Do not mass-create:** generic “AI Agent is...” posts that duplicate the pillar, shallow pages for every module, or pages that only swap the software/vendor name.

## 7. Mapping workflow for every future URL

Before writing or changing a page, add a row to the editorial inventory with:
- Existing URL or proposed URL.
- Content type.
- Primary pillar.
- Target market.
- Primary search intent.
- Audience / buying role.
- Canonical target.
- Current status and evidence.
- Primary CTA.
- Parent pillar and related pages.
- Action: keep, update, consolidate, create or retire.
- Owner approval / issue / PR references.
