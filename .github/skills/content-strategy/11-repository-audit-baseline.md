# TORITECH Website — Repository Audit Baseline

**Audit date:** 2026-12-27  
**Scope:** repository source, sitemap, content catalogs and selected high-impact HTML pages on `main`. This is a structural/content-risk baseline, not a production crawl or a completed 90/100 scorecard for every URL.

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

The 35 catalog project entries correspond to the project portfolio represented in the sitemap. The 17 skipped artifacts should remain excluded from public navigation and indexing unless the Founder explicitly approves otherwise.

## 2. Findings and release priority

### P0 — resolve before promoting MCP as a live service

1. **MCP availability mismatch.** `tools/mcp_modules.json` sets `dang_hoat_dong: false`, while the public MCP guide and solution page contain connection-oriented instructions and calls to action. Until the endpoint, authentication/credential flow and support process are verified and the owner changes the source flag, describe the service as not publicly active / in preparation / demo as appropriate. Do not claim production availability.
2. **Security and hosting claims need evidence.** Trust Center and related pages mention capabilities such as end-to-end encryption, Vietnam data residency, On-Premise and Audit Log. Verify each claim against the actual architecture, deployment options, data flows, provider terms and operational controls. Avoid blanket “end-to-end encryption” language where an AI inference provider can process plaintext input. Use precise, scoped claims only.
3. **Public solution-page table rule.** Source inspection found 3 tables on `ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html`, 1 on `ai-vision-vms.html`, and 1 on `dat-lich.html`. The existing editorial/quality rules prohibit tables on public solution/project pages. Convert the reader-facing content to prose/cards and move technical payloads/comparisons into a suitable technical document or dedicated benchmark resource.
4. **Sensitive phrase scan.** The earlier audit detected two occurrences of a prohibited phrase in the project catalog. Re-run the exact prohibited-term scan against current `main` and remove any occurrence from source and generated public output before release. (The phrase itself is intentionally not reproduced in this report.)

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

## 3. Selected page-level source checks

| Page | Source finding |
|---|---|
| `ve-chung-toi.html` | H1 and title still foreground camera, booking and AI connectivity equally; 1 table found. |
| `trust-center.html` | Trust claims require evidence/technical-owner confirmation; no table found. |
| `ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html` | 3 tables; includes request/response and technical comparison material better separated from buyer-facing narrative. |
| `ai-vision-vms.html` | 1 table; convert in accordance with public-page editorial rule. |
| `dat-lich.html` | 1 table; convert in accordance with public-page editorial rule. |
| `llms.txt` | Existing entity description still lists camera, booking and MCP as three equal offer groups and B2G/B2B/B2C; align with approved enterprise positioning and three markets. |
| `robots.txt` | Present; major search and AI crawlers are allowed. Do not change without a specific indexing rationale. |

## 4. Required implementation order

1. Confirm MCP live status, endpoint and onboarding flow with the service owner.
2. Verify Trust Center security/data-residency/On-Premise/Audit Log claims against architecture and operations.
3. Create an approved Issue for each material page change with baseline, evidence, target intent, proposed outline and acceptance criteria.
4. Update About and solution pages; remove tables from public solution/project pages and move technical detail into docs.
5. Build the three pillar hubs and map existing projects as proof, not as substitutes for pillar content.
6. Define the English URL and hreflang architecture before translating priority pages.
7. Curate metadata, benchmark resource and sitemap freshness only where supported by source data.
8. Establish Search Console/analytics baseline and measure after deployment.

## 5. Audit limitations — do not overstate completion

- Repository source and sitemap were inspected; selected high-impact pages were read directly from source.
- The production website could not be reliably crawled in this audit session.
- No HTTP status crawl, Google index coverage, Search Console/Analytics data, Lighthouse/Core Web Vitals, mobile rendering, structured-data validation or complete internal-link crawl was performed.
- No full seven-dimension 90/100 scorecard was assigned to all 58 sitemap URLs.
- Legal documents were inventoried but not independently validated against current operations or legal advice.
- The prohibited phrase finding from the prior scan should be re-run before release because the current compact scan did not reproduce the same matching expression.

**Conclusion:** this is a usable repository-level baseline and prioritized remediation plan. It must not be represented as a full production SEO/technical audit or as proof that all 58 URLs pass the existing quality gate.
