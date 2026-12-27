# TORITECH Website — Repository Audit Baseline

**Audit date:** 2026-12-27  
**Scope:** complete sitemap URL inventory and source-level metadata/structure checks across all 57 HTML URLs, plus deeper reading of priority solution pages, the project/MCP catalogs and shared editorial rules on `main`. This is a structural/content-risk baseline, not a production crawl or a completed seven-dimension 90/100 scorecard for every URL.

## 1. Inventory verified

| Check | Result |
|---|---:|
| Sitemap entries | 58 |
| Homepage entries | 1 |
| HTML URLs in sitemap | 57 |
| Project catalog entries (`tools/projects.json`) | 35 |
| Internal/skipped project artifacts | 17 |
| MCP modules (`tools/mcp_modules.json`) | 21 |
| MCP article/guide entries | 32 |
| Published MCP entries | 8 |
| Planned MCP entries | 24 |
| Project entries without curated `meta_desc` | 23 |
| English URL namespace in repository | 0 |
| `llms.txt` and `robots.txt` | Present |
| Benchmark HTML in root/sitemap | Not found |

The 35 catalog project entries correspond to the project portfolio represented in the sitemap. The 17 skipped artifacts should remain excluded from public navigation and indexing unless the Founder explicitly approves otherwise. All 57 HTML sitemap URLs were inspected for title, meta description, canonical, H1, table count, link count and approximate source word count; this was not a semantic 90/100 review.

## 2. Findings and release priority

### P0 — resolve before promoting MCP as a live service

1. **MCP availability mismatch.** `tools/mcp_modules.json` sets `dang_hoat_dong: false`, while the public MCP guide and solution page contain connection-oriented instructions and calls to action. Until the endpoint, authentication/credential flow and support process are verified and the owner changes the source flag, describe the service as not publicly active / in preparation / demo as appropriate. Do not claim production availability.
2. **Security and hosting claims need evidence.** Trust Center and related pages mention capabilities such as end-to-end encryption, Vietnam data residency, On-Premise and Audit Log. Verify each claim against the actual architecture, deployment options, data flows, provider terms and operational controls. Avoid blanket “end-to-end encryption” language where an AI inference provider can process plaintext input. Use precise, scoped claims only.
3. **Tables violate the current owner rule across the portfolio.** Source-level count found tables on 16 of 35 project pages, in addition to the 3 solution pages. The 16 project pages and counts are listed below. The existing rule permits short tables only on legal pages and the company profile; solution and project articles must be paragraph-first. Convert tables to titled paragraphs/cards, and move code/configuration/benchmark detail to dedicated technical resources. Review the 20-table service-directory project separately to determine whether it should become a structured directory experience with an explicit owner-approved exception or be redesigned.
4. **Prohibited wording remains in public source and generated output.** GitHub code search confirms hits in `tools/projects.json`, `llms.txt`, `du-an.html`, `du-an-mcp-ai-agent.html` and multiple public project pages, including `van-thu-so-vi-pham-giao-thong.html`, `tro-ly-giao-thong-bao-hiem-tnds.html`, `dieu-phoi-lich-dang-kiem-khi-thai-xe-may.html`, `kien-truc-du-lieu-dang-kiem.html` and `ket-noi-du-lieu-tin-tuc-giao-thong.html`. Clean source data and hand-authored source pages, then regenerate derived HTML and `llms.txt` through the approved build process. Internal skill/checker documentation may intentionally contain the term to state and enforce the prohibition; do not remove the rule itself.

### P0 remediation recorded in the strategy branch (not yet merged or deployed)

- The MCP guide generator (`tools/trang_mcp.py`) now reads `dang_hoat_dong` correctly: when false, it suppresses the copyable endpoint, replaces connection strings with a non-routable placeholder, removes the access-code CTA and displays a clear not-publicly-active notice. The generated guide HTML was aligned in the same branch. The source flag remains false.
- Trust Center security copy now describes MCP/API/connector controls within TORITECH's direct control and explicitly separates third-party model-provider processing. The AI/MCP security policy's Zero Data Training statement is limited to data TORITECH processes in its own MCP-controlled components; it does not promise anything about provider retention/training. The generic DPA no longer makes blanket claims that all services store all data in Vietnam.
- **Still requires Founder confirmation:** the commercial solution page separately links to `https://novariace.toritech.vn/MCP`. Confirm whether this is a distinct active NOVARIACE endpoint or should be treated as unavailable alongside the TORITECH MCP catalog. Do not infer its status from `tools/mcp_modules.json` alone.
- These are branch-only source changes. They are not merged or deployed. The remaining architecture/security controls (e.g. credential encryption, log coverage/retention and provider data path) still require implementation evidence before being described as verified technical facts.

### P1 — brand and information architecture

5. **Brand narrative consistency.** The homepage already leads with connecting AI to software, data and workflows. `ve-chung-toi.html` still positions camera AI, booking and AI connectivity as three equal pillars. Reframe the company narrative around Enterprise AI Integration & Automation; retain AI Vision & VMS and Booking & Orchestration as adjacent capabilities / proof domains.
6. **Create the three pillar hubs.** Build focused hub pages for:
   - AI Integration & MCP
   - AI Agent & Workflow Automation
   - Enterprise AI Architecture, Security & Governance
   Reuse and map existing pages before creating new URLs; avoid cannibalization with the home page, solution pages and MCP guide.
7. **Bilingual architecture.** No English URL namespace exists. Before publishing English editions, define URL conventions, canonical/hreflang, navigation and build support. Keep one language per indexable page; do not combine full Vietnamese and English versions on one page.
8. **Portfolio proof labels.** Project entries use types such as interactive model, 2.5D simulation, product page and proposed architecture. Validate each page and apply explicit reader-facing status labels (Production, Tested, Demo, Interactive model, Proposed architecture, Illustrative, Unverified) based on evidence, not on the catalog `kind` alone.
9. **Separate solution and technical guide intent.** The MCP commercial solution page should answer buyer questions: problem, outcomes, scope, operating model, permissions, boundaries, proof and CTA. The technical guide should own setup, compatibility, modules, configuration, troubleshooting and technical limitations.

### P2 — discoverability and measurement

10. **Curated metadata.** 23/35 project catalog entries lack a curated `meta_desc`; the generator may fall back to `desc`, so this is not an empty-meta finding. Write unique descriptions for priority pages and verify title/description output after build.
11. **Sitemap freshness.** Sitemap currently has no `lastmod`. Add it only when reliable source timestamps exist; do not generate misleading dates.
12. **Benchmark artifact.** `tools/build.py` contains benchmark-page generation logic, but the corresponding benchmark HTML is absent from the repository tree and sitemap. Either create it through the approved build process with evidence-backed methodology, or remove/update stale references to it.
13. **Analytics baseline.** Search Console, analytics, rankings, organic traffic and conversion data were not available in this audit. Establish a dated baseline before setting performance targets.
14. **MCP editorial backlog.** The catalog has 24 planned entries. Do not publish all module/feature entries mechanically. Cluster them by search intent, user task and pillar; merge overlapping topics and prioritize pages that demonstrate a meaningful enterprise workflow.

## 3. Page-level source checks

### 3.1 Solution pages

| Page | Tables | Finding |
|---|---:|---|
| `ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html` | 3 | Includes request/response and technical comparison material better separated from buyer-facing narrative. |
| `ai-vision-vms.html` | 1 | Convert to paragraph/card presentation. |
| `dat-lich.html` | 1 | Convert to paragraph/card presentation. |

### 3.2 Project pages with tables

| Page | Tables |
|---|---:|
| `van-thu-so-vi-pham-giao-thong.html` | 1 |
| `tro-ly-ai-van-hanh-nen-tang-nhan-tin-sms-vmg.html` | 2 |
| `tu-dong-ban-bao-hiem-xe-qua-zalo.html` | 1 |
| `review-tram-dang-kiem.html` | 20 |
| `tro-ly-giao-thong-bao-hiem-tnds.html` | 9 |
| `ai-ho-tro-thu-tuc-hanh-chinh-cong.html` | 1 |
| `dat-lich-thu-phi-use-case.html` | 1 |
| `tro-ly-dong-hanh-tinh-than.html` | 2 |
| `cong-chuyen-tiep-thong-bao-thue.html` | 2 |
| `tro-ly-ai-thue-ho-kinh-doanh.html` | 2 |
| `dang-ky-kenh-nhan-thong-bao-dong-y-ky-so.html` | 2 |
| `dieu-phoi-lich-dang-kiem-khi-thai-xe-may.html` | 4 |
| `doi-soat-hoa-don-dau-vao.html` | 3 |
| `ke-toan-ai-mcp.html` | 1 |
| `phan-mem-tra-cuu-thong-tin.html` | 1 |
| `quy-chuan-trinh-bay-ban-phuong-an-ky-thuat-du-an.html` | 8 |

### 3.3 Other selected checks

| Page/resource | Source finding |
|---|---|
| `ve-chung-toi.html` | H1 and title still foreground camera, booking and AI connectivity equally; 1 table found (company profile is allowed a short table by owner rule). |
| `trust-center.html` | Trust claims require evidence/technical-owner confirmation; no table found. |
| `llms.txt` | Existing entity description still lists camera, booking and MCP as three equal offer groups and B2G/B2B/B2C; align with approved enterprise positioning and three markets. |
| `robots.txt` | Present; major search and AI crawlers are allowed. Do not change without a specific indexing rationale. |
| `tai-lieu.html` | 2 tables; technical resource page, not a public solution/project article. Review for mobile overflow separately. |
| `du-an.html` | 1 table on portfolio hub; validate its purpose and mobile behavior, but do not automatically apply the article-specific rule. |
| Legal pages | Existing legal documents were inventoried; short tables are permitted by the owner rule. Accuracy against actual operations still requires separate legal review. |

## 4. Required implementation order

1. Confirm MCP live status, endpoint and onboarding flow with the service owner.
2. Verify Trust Center security/data-residency/On-Premise/Audit Log claims against architecture and operations.
3. Create an approved Issue for each material page change with baseline, evidence, target intent, proposed outline and acceptance criteria.
4. Fix prohibited wording in source data and hand-authored source pages; regenerate derived outputs using the build workflow.
5. Update About and solution pages; remove tables from public solution/project articles and move technical detail into docs. Decide the directory-page exception explicitly.
6. Build the three pillar hubs and map existing projects as proof, not as substitutes for pillar content.
7. Define the English URL and hreflang architecture before translating priority pages.
8. Curate metadata, benchmark resource and sitemap freshness only where supported by source data.
9. Establish Search Console/analytics baseline and measure after deployment.

## 5. Audit limitations — do not overstate completion

- All 58 sitemap entries and all 57 HTML source pages were inventoried for basic structural/metadata attributes; selected high-impact pages were read in depth.
- Repository source was inspected. The production website could not be reliably crawled in this audit session.
- No HTTP status crawl, Google index coverage, Search Console/Analytics data, Lighthouse/Core Web Vitals, mobile rendering, structured-data validation or complete internal-link crawl was performed.
- No full seven-dimension 90/100 scorecard was assigned to all 58 sitemap URLs.
- Legal documents were inventoried but not independently validated against current operations or legal advice.
- Table counts are source-level counts; some tables may be generated or hidden by responsive behavior. The owner rule is still the default unless a specific exception is approved.

**Conclusion:** this is a complete sitemap/source-structure inventory and prioritized repository-level content-risk audit. It is not a full production SEO/technical audit and does not prove that all 58 URLs pass the existing quality gate.
