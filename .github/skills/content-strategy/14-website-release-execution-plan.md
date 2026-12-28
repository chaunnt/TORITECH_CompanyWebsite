# TORITECH Website — Release Execution Plan

**Owner:** AUREN (implementation/review)  
**Content handoff:** VERAN  
**Target:** A production-ready, strategy-consistent website that VERAN can continue publishing to without inheriting conflicting legacy instructions.  
**Rule:** Work in small, reviewable commits. Do not merge or deploy while a critical gate fails. A successful static build is necessary but is not proof of production readiness.

## Release principles

1. Keep one authoritative content strategy and one authoritative build process.
2. Preserve verified legacy facts and working functionality; do not invent integrations, customers, certifications, metrics, deployments, or legal assurances.
3. Distinguish the active NOVARIACE MCP endpoint (`https://novariace.toritech.vn/MCP`, OAuth confirmed by Founder on 27/12/2026) from the TORITECH public module catalogue (`tools/mcp_modules.json`, currently `dang_hoat_dong: false`). Do not imply all catalogue modules are publicly connectable.
4. Label demos, proposals, pilots, and production deployments accurately.
5. Generated HTML must be regenerated from source generators/data. Do not hand-edit generated output as the source of truth.
6. Every meaningful fix gets its own commit with a focused message. Group only tightly coupled source and generated outputs in the same commit.
7. Keep unresolved items visible; do not close issues or mark pages complete without evidence.

## Work sequence

### Phase 0 — Baseline and governance
- [x] Record the release blockers from PR #87 CI run #37.
- [x] Correct handoff documentation from four to five generated HTML mismatches.
- [x] Clarify NOVARIACE MCP endpoint vs TORITECH module-catalog status.
- [x] Inventory current open issues and PRs; classify strategy-wide, page-specific, legal/trust, benchmark follow-up and release tracking work. No open PRs were present at the 28/12 review.
- [x] Confirm authoritative source files and branch/merge sequence: `tools/*.py` + `tools/*.json` are source; generated HTML is committed with source changes; PR build-check validates parity; push to `main` triggers Pages deployment.

### Phase 1 — Build integrity (P0)
- [x] Inspect and correct the source generators for:
  - `chinh-sach-bao-mat-ai-mcp.html`
  - `du-an/review-tram-dang-kiem.html`
  - `thoa-thuan-xu-ly-du-lieu-dpa.html`
  - `toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html`
  - `trust-center.html`
- [x] Regenerate the five pages; commit source and generated outputs together (final AI/MCP and MCP guide output sync committed as `0d88d64`; CI run #61 passed with no blocking generated-file mismatches).
- [x] Inspect the seven outputs affected by `tools/projects.json`: `du-an-ai-vision-vms.html`, `du-an-dat-lich.html`, `du-an-game-giai-tri.html`, `du-an-mcp-ai-agent.html`, `du-an.html`, `llms.txt`, `sitemap.xml`.
- [x] Commit only intentional, verified catalogue output changes (`1a4561052003c643e100bd8969911f0c45f8382d`).
- [x] Rerun CI; build-check run #102 passed after all 17 generated outputs were synchronized. `tools/build.py` built 25 pages with no blocking errors and no remaining whole-site drift warnings.

### Phase 2 — Strategy and information architecture (P0)
- [x] Make homepage and About page consistently communicate TORITECH's AI-First / AI Connectivity position. Founder-confirmed legal-entity verification is recorded in `.github/skills/content-strategy/15-legal-entity-verification.md`; this is not a release blocker.
- [ ] Organize pages into Public Services, ERP, SME, enabling capability, and legacy case study.
- [ ] Resolve duplicate page issues and clarify canonical destinations; preserve useful showcase pages but label their role.
- [ ] Finish residual MCP-language inconsistencies in legacy project pages and reconcile nav, cards, CTA, docs, and metadata. Shared navigation and core solution copy have already been updated; see #67 for remaining artifact-level wording.
- [ ] Verify internal links, sitemap, robots, canonical URLs, Open Graph/Twitter, structured data, and `llms.txt`.

### Phase 3 — Trust, legal, and technical claims (P0)
- [ ] Complete owner/legal review of privacy policy, AI/MCP security policy, DPA, Trust Center, terms, disclaimer, and SLA. Technical copy has been narrowed to deployment-specific controls; publication approval is still outstanding.
- [ ] Verify legal references and avoid unsupported legal conclusions or blanket compliance/security claims.
- [ ] Document data flows, permissions, retention, subprocessors, human approval, auditability, and service limitations only where confirmed.
- [ ] Review endpoint examples and ensure no secrets, credentials, personal data, or unverified endpoint claims are published.

### Phase 4 — Product, project, and showcase pages (P1)
- [ ] Review each project/solution page against the strategy and evidence rules.
- [ ] Confirm each page distinguishes proposal, demo, pilot, and live deployment.
- [ ] Verify project images, links, screenshots, metrics, workflows, and CTA.
- [ ] Check the vehicle inspection directory and booking-related claims against actual source/data and runtime behavior.
- [ ] Remove, merge, or redirect duplicate/obsolete pages only after checking inbound links and SEO impact.

### Phase 5 — Experience and SEO QA (P1)
- [ ] Check responsive behavior at mobile/tablet/desktop widths.
- [ ] Check keyboard access, semantic headings, contrast, alt text, focus states, and forms.
- [ ] Check broken links, JS console errors, image loading, page metadata, and structured data.
- [ ] Complete page-level content scoring for every strategic page; target >=90/100 with no critical factual, legal, privacy, or functional failure. Existing homepage, About, capability-profile and MCP technical-page QA results are not a substitute for the remaining pages.

### Phase 6 — VERAN handoff
- [ ] Publish a concise page inventory: canonical URL, audience, intent, category, status, source owner, and content gaps.
- [ ] Provide VERAN with publishing rules, article templates, internal-link rules, SEO/GEO checklist, and update cadence.
- [ ] Remove contradictory legacy guidance and point agent instructions to authoritative shared skills.
- [x] Verify automatic GitHub Pages deployment evidence from the successful main-branch run; no separate manual production smoke-test is a release gate when the deployment workflow succeeds and no production incident is reported.
- [ ] Handoff after remaining P0 content/legal blockers are resolved or explicitly accepted by the Founder, and the release checklist is signed off.

## Commit protocol

- One issue or one tightly bounded repair at a time.
- Commit source generator/data before or together with its generated outputs.
- After each commit, inspect the changed-file list and relevant diff.
- Run the narrowest available test immediately; rerun full build/CI at each phase boundary.
- PR #85 was closed as superseded and PR #87 is merged. New work must use a focused branch/PR and pass the build-check workflow before merge.
- If a task depends on external credentials, live services, legal review, or unavailable production access, record it as blocked with the exact evidence needed rather than guessing.

## Initial verified blockers (27/12/2026)

CI run #37 (`52078715413`) built 25 pages successfully, then failed generated-output comparison. Five HTML files were out of sync (listed in Phase 1). Seven project-catalogue-derived outputs were flagged for review. This run is not a production deployment test.

## Definition of done

- Build and CI pass with no unexplained generated-output drift.
- All P0 issues are resolved or explicitly documented as external blockers with owner and evidence required.
- Public content, page architecture, MCP service status, and legal/security statements are internally consistent.
- Critical links, navigation, responsive behavior, accessibility basics, and key forms pass QA.
- VERAN can publish the next article using the documented source of truth without reviving obsolete instructions.
- The main-branch Pages deployment workflow has completed successfully and its run is recorded. A separate manual smoke-test is optional, not a gate by itself; investigate only if deployment status, domain availability or reported behavior indicates a problem.


## Progress log — 27/12/2026

- Plan committed as `87a0e923cc291762e3f232d25fb9db6f691095fd`; execution tracker is GitHub issue #88.
- Closed PR #85 as superseded (not merged): the current branch already has the reusable `tools/add_work.py` and `tools/tin_moi.py` publishing workflow; the PR's second MCP catalogue/page was not aligned with verified service status and evidence.
- Closed showcase issues #59, #60, #61, #62, #63, and #65 after confirming each URL already redirects to its canonical `du-an/` page. Canonical page issues #32, #33, #35, #36, #40, and #46 remain open.
- Source commits:
  - `9b8708e110b28666a1761a2fbdd0c012d98732ef`: clarify NOVARIACE endpoint vs TORITECH module catalogue in `tools/trang_mcp.py`.
  - `80135ecc6ef99cd5d10f217b3a714655242a987e` and `0d71ef57eabbdef1b41711558e81d210e9c95ff6`: Trust Center generator alignment and syntax correction.
  - `4679768a62582bc6a677f4ce808637c61624cf39`: DPA version/effective date in `tools/legal.py`.
  - `11ca09ca594927882434e5189978b259eff0e26d`: homepage generator security and service-status claims.
  - `d6297627b3419c852b650e4678b544e718ab95ff`: solution and technical-document generator service-status language.
- CI run #46 built 25 pages successfully but still fails generated-output comparison for five HTML files. Seven project-catalogue-derived output warnings remain. No generated-output synchronization or production verification is claimed yet.

- CI run #47 (`52080367996`, commit `7d148fb9`) reconfirmed the same five generated HTML mismatches and seven catalogue-derived output warnings. `tools/build.py` completed successfully (25 pages); the failing step is the generated-output comparison, not Python syntax/build execution. The checker also reports 27 additional generated files outside the PR as pre-existing whole-site drift. Artifact `build-output` is available for the five PR files; do not blindly commit all 27 unrelated outputs.

- CI runs #50–#57 progressively reduced the generated HTML mismatches from five to two; DPA, Trust Center and the review-directory metadata are now synchronized. The remaining two were the AI/MCP policy and TORITECH MCP guide.
- Source fixes: `067da976baeb37634deb3b063bf102b0035844d1` (DPA controls scoped to service appendices), `a735c56b484eac4fd9735b2d18deaaf8f5effb63` (DPA template scope), and `ccefb9c3b36bc35dea0ee0d61250578323283549` (AI/MCP policy scope line).
- Generated-output sync commits: `bf67774d162f8350f08e2a6ba5a080b182ae573d`, `95e54c99440661adaf46938ab18d80613d923a8d`, `190d00c7e34323e2a4d3a172ecaed1f9c4129737`, and `0d88d64` (AI/MCP policy + TORITECH MCP guide, generated by running `tools/build.py` in GitHub Actions and staging only those two pages).
- Build workflow confirmed 25 pages generated successfully. The five mismatches are now synchronized at branch HEAD; PR build-check must be rerun on the new head. The seven catalogue-derived warnings and 27 unrelated whole-site drift files remain separate review items.
- CI run #61 (`52083778094`) passed with no blocking generated-file mismatches; run #62 (`52083857978`) also passed. The five prior HTML mismatches are resolved.
- Reviewed all seven `tools/projects.json`-derived output diffs. They contain only the approved enterprise brand tagline, corrected sample/snapshot wording for the review directory, terminology corrections, and the new benchmark page in sitemap. No unrelated whole-site output was staged.
- Committed the seven reviewed outputs in `1a4561052003c643e100bd8969911f0c45f8382d` (7 files, 16 insertions, 15 deletions). One-time build helper workflows were removed in `cec8146eadd4549993e105541cb118a454b7b793` and `daaab7cae4ea46d2675c25c3cf02f33da6df3848`; the permanent build-check workflow remains unchanged.
- A subsequent CI run triggered by the bot-authored output commit entered `action_required` without jobs. A new human-authored commit will trigger a normal PR build-check; Phase 1 CI confirmation after the seven-output sync remains pending.
- CI run #65 (`52084102579`, commit `daaab7cae4ea46d2675c25c3cf02f33da6df3848`) passed: 25 pages built, no blocking generated-file mismatch, and no seven catalogue-output warnings. The only remaining warning is 20 whole-site generated-file differences outside this PR; they are not release blockers for this branch and will be handled as a separate source/output reconciliation task.
- Phase 1 — Build integrity is complete for PR #87. Do not interpret this static build-check as production smoke-test, visual QA, legal approval, or deployment evidence.

- Homepage source/output repair: commits `72689d67838fa86918bb27dbb4e125f133ad4b7f` and `8fc457e6e6cb15b63fa880c2b5e8e9b0759a62eb` scope audit-log statements to deployment configuration, remove the repeated status-card block, and add 24px inline-link targets. Generated homepage output committed in `d013e37274f9d5c0fe4c8647e1ab55358eaf7faf`.
- Homepage Playwright QA passed at 390×844, 768×1024 and 1280×900: no horizontal overflow, exactly one H1, no inline links under 24px, no page errors, and all 22 unique internal destinations returned below HTTP 400.
- Axe WCAG 2.1 A/AA audit initially found 28 color-contrast violations. Shared CSS fix `fc744ef6ef1ea266db667a07e9aa4f50af5b99d1` darkened the light-surface accent and corrected cookie-banner link contrast. Final axe run passed at 390×844 and 1280×900: 26 checks passed, zero violations. One-time QA workflows were removed after testing.
- Homepage issue #4 closed at 91/100 with evidence; keyboard-only, screen-reader, Lighthouse and production smoke checks remain in overall release tracker #88.
- MCP benchmark gap fixed: generated solution page and benchmark page committed in `445b21a1f762956f8c51826a510576f5eacc366e`; solution page now links to the benchmark, the file exists, and sitemap includes it. Issue #74 remains open pending independent technical review and runtime/accessibility QA.
- CI build-check run #81 (`52085485286`) passed after the shared CSS contrast correction. This is not production deployment evidence.

- Reviewed and synchronized the 17 whole-site generated outputs that remained after homepage/benchmark repair. Six separate output commits were created: About `a44e97d2b88c6a85de361f947f3e1750e16d09b6`, capability profile `3c7a2b8050a655ebf935bbeb6523375f5ba7e432`, technical docs `73ea237211e8febef4e52f6649efb90b8b5c1313`, privacy policy `95ef136f3234acf2a554cefeeef1825b6f12a157`, SLA `88a05ef246c0018ba40b644a6bc53832848afccc`, and shared brand/catalogue metadata (12 files) `797d2684773fc353da5c63e0f5208a88d9912db5`.
- Five release-critical pages (About, capability profile, technical docs, privacy policy, SLA) passed source/output parity and Playwright/axe at 390×844, 768×1024 and 1280×900: no overflow, one H1, internal links below HTTP 400, no page errors, zero WCAG 2.1 A/AA violations. MCP solution, benchmark and TORITECH MCP guide passed the same three viewport sizes with zero WCAG violations.
- Page issue statuses at the time of this log: #4 closed at 91/100; #52 closed at 90/100; #66 remains open below its 90/100 target for independent content/visual improvements; #48 reached 90/100 and is awaiting merge of this legal-entity audit correction before closure; #8 and #6 remain open at 84/100 pending legal review; #74 remains open at 84/100 pending repeatable independent benchmark evidence.
- **Legal-entity correction (27/12/2026):** the earlier audit conflated TORITECH with an unrelated company listing. The website and `tools/site_config.py` correctly identify `CÔNG TY TNHH TORITECH`, MST `0317545179`. Founder confirms the current GCN ĐKDN has been checked and the domain WHOIS record for `toritech.vn` corroborates the company information. The MaSoThue page supplied by Founder is a secondary cross-reference, not the primary legal proof. See `.github/skills/content-strategy/15-legal-entity-verification.md`. Remove the false legal-identity P0 from release tracking. Do not change the company name or MST.
- All temporary inspection/QA/sync workflows have been removed; the permanent build-check workflow is unchanged. Final CI run #102 passed with no blocking errors and no whole-site drift warnings. Legal-identity confirmation remains a P0 publication blocker.

- Capability profile enhancement: added a three-pillar map (AI Integration & Automation, AI Vision/VMS, operating TTDK/TAMOVE) and shared governance layer. Source `29498f082c7fee4ad580c6dfe999cfb68be5be40`, output `9492382659932d74b6a50d59f8ee31de469144b6`. Playwright/axe passed at 390×844, 768×1024 and 1280×900; no overflow, one H1, all internal links below HTTP 400, 26 axe checks and zero WCAG violations.
- Capability profile content/UX score is now 90/100, but issue #48 remains open because legal-entity tax code/address are unverified. Issue #66 is also open for the same legal-identity blocker.


- Corrective documentation commit: records the Founder-confirmed legal entity, corrects the earlier unrelated-entity match, and removes the false legal-identity release blocker. Existing production-facing legal name and MST were already correct; no public legal identity data was changed.


## Release scope update — 28/12/2026

- Commit `7c011e68736937a31e751a4271f0e83164e4f564` synchronizes the 25 generated HTML files reported by Issue #90. A second `tools/build.py` run produced no additional diff.
- GitHub Pages deployment run [#52193851560](https://github.com/chaunnt/TORITECH_CompanyWebsite/actions/runs/52193851560) for that commit completed with conclusion `success`. The main-branch deployment is automatic; a separate manual smoke test is not a mandatory release gate in the absence of a deployment failure or production incident.
- The Pages workflow currently runs `tools/tin_moi.py` and deploys the committed static site. Full-site `tools/build.py` generation remains a source/commit step, checked by `.github/workflows/build-check.yml` on pull requests. Do not describe the Pages workflow as rerunning the full site generator.
- The Gemini-reported insecure-link concern was audited with GitHub code search and source inspection. Current plain-HTTP strings are limited to W3C SVG/Sitemap namespace identifiers, vendor-bundle license comments, and the README-only localhost preview URL; no insecure external hyperlink or fetched resource was found. These namespace identifiers and license references must not be rewritten as HTTPS. A whole-repository CI guard was added and merged in PR #91; build-check run #52200667945 passed.
- The MCP solution and benchmark pages/methodology already exist. Founder confirms the MCP benchmark has not yet accumulated sufficient run logs. Keep Issue #74 open for technical-page review and later measured evidence, but treat repeatable benchmark logs as a non-blocking follow-up; publish no performance claims until logs support them.
- Legal entity verification is complete via PR #89: `CÔNG TY TNHH TORITECH`, MST `0317545179`. The former cross-match blocker is withdrawn.
- Remaining release work is content/IA classification, residual MCP wording in legacy artifacts, page-by-page evidence and metadata review, legal sign-off for privacy/DPA/SLA, full-site accessibility/link QA, and VERAN publishing handoff.


## Progress log — 28/12/2026 (follow-up)

- Closed #90 after generated-output synchronization at `7c011e6` and successful GitHub Pages run #93. Automatic Pages deployment is the production release mechanism; a separate manual smoke-test is not a gate by itself when deployment succeeds and no incident is reported.
- Closed #48 (capability profile, 90/100) and #66 (About page, 91/100) after recorded responsive/accessibility QA and correction of the mistaken legal-entity cross-match through PR #89.
- Merged PR #91 (`213cede`): CI now scans tracked website sources/generated pages for insecure HTTP references. The audit found no insecure external hyperlink or fetched resource. Remaining HTTP strings are standards namespace identifiers, vendor-license references and the README-only localhost preview URL; these are not external resources loaded by the public website.
- Merged PR #92 (`3958722`): corrected unverified automation/data-handling claims in the public-service model (#18) and MISA accounting model (#34); source project descriptions, generated listing pages, metadata and `llms.txt` were synchronized. Build-check run #52200361977 passed. The page-specific issues remain open for independent review, responsive/accessibility QA and final scorecards.
- Issue #74 remains open for technical-page review and future benchmark logs. Founder confirms the MCP benchmark has not yet accumulated sufficient run logs; no performance results are published and this is not a production deployment blocker.
- Remaining focus: #73 strategy/page classification, #67 residual MCP wording, #68 full-site metadata/SEO inventory, legal review for privacy/AI-MCP/DPA/SLA/Trust Center, remaining page audits and VERAN handoff.


## Progress log — 28/12/2026 (strategy and trust follow-up)

- PR #94 merged: `tools/du_an.py` now reads `tools/mcp_modules.json` and automatically places an inactive-public-catalogue notice on each listed module article when `dang_hoat_dong: false`. Eight module pages were synchronized. The QR vehicle-document page no longer presents the inactive public module as immediately connectable.
- PR #95 merged: corrected the tax-notification gateway (#20), household-business tax assistant (#44), and Zalo insurance automation (#45). Proposal status, partner dependencies, user consent, security controls, pricing and measurement assumptions are now qualified. Legal references on the tax-gateway model are explicitly preliminary and require review.
- Legal/trust issues #6, #7, #8, #12, #51, #53 and #54 remain open for named owner/legal/security review. Technical editing and CI success are not legal or security sign-off.
- Issues #18, #20, #34, #44 and #45 remain open for independent page review, responsive/accessibility QA and final scorecards. Their content corrections are merged and build-check passed.
- Current high-level status: build/deploy pipeline and HTTPS hygiene are in place; the remaining work is primarily strategy-wide page classification, full-site metadata/SEO QA, legal/trust sign-off, page-by-page acceptance and VERAN handoff.
