# Skill: TORITECH Content Quality Gate

Use this gate for every TORITECH website page. **Every page must be scored before editing and again after editing.** A generic checklist is not a substitute for a page-specific assessment. A high score never overrides a critical failure.

## 1. Mandatory two-stage assessment

### Stage A — Baseline (before changing code/content)
1. Read the complete page, not only its metadata or first screen.
2. Inspect its assets, links, responsive behavior and relevant related pages.
3. Score every dimension below based on evidence visible in the current page.
4. Record concrete strengths, defects, missing information and unsupported claims.
5. Propose the target customer-facing title, H1 and meta description before implementing.
6. Post the baseline scorecard and proposed direction in the page's GitHub Issue. **Do not start implementation until the baseline and plan are recorded.**

### Stage B — Final (after implementation)
1. Re-score the same dimensions using the same rubric.
2. Record evidence of what changed and how it was verified.
3. Explain score increases/decreases; do not inflate scores to pass a gate.
4. List unresolved defects, assumptions, blockers and checks not performed.
5. Link the PR and final scorecard in the GitHub Issue.

## 2. Strategic alignment and evidence gate

Before assigning the seven-dimension score, the Baseline and Final review must also document the page's strategic fit using `.github/skills/toritech-ai-first-strategy.md`: Public Services, ERP, SME, enabling capability or legacy case study. Record existing verified capabilities, AI-connectivity opportunities, required integrations, conventional functions that must not be mislabeled as AI, and proposed narrative. Do not force a page into a market domain.

Apply `.github/skills/toritech-evidence-metrics-benchmark.md` to every quantitative claim. Every number must be labeled by evidence type and include source/method/date/scope/limitations. Unsupported performance, savings, security or adoption metrics are critical failures. Where evidence is absent, specify a benchmark plan rather than inventing a number.

Every legacy page must be reframed around how existing systems can be connected to AI where technically plausible. Preserve historical facts and distinguish current, tested, proposed and roadmap capabilities. Do not rename ordinary rules, dashboards, notifications or CRUD functions as AI without an actual AI component.

## 3. Scoring rubric (100 points)

| Dimension | Max | What earns the points |
|---|---:|---|
| Customer clarity and task-led messaging | 20 | Clear target audience, customer problem, concrete task/outcome, plain Vietnamese, understandable first screen and CTA. |
| Content completeness and workflow accuracy | 20 | Scope, actors, process, inputs/outputs, integrations, exceptions, prerequisites, limitations and human approvals where relevant. |
| Visual hierarchy and presentation quality | 15 | Strong information hierarchy, coherent sections, useful diagrams/visuals, scannability and visual consistency. |
| SEO metadata and internal linking | 10 | Unique title/description, canonical, OG/Twitter, H1/heading structure, useful internal links and image alt text. |
| GEO/AIO/entity clarity and answerability | 10 | Explicit entities and relationships, direct answers to likely questions, clear terminology and machine-readable content. |
| Evidence, trust, privacy and legal accuracy | 15 | Verifiable claims, clear status labels, sources, security/privacy/permission explanations and no unsupported guarantees. |
| HTML quality, responsiveness and accessibility | 10 | Semantic HTML, mobile/desktop layout, keyboard/focus/contrast/labels, working links/forms and no console errors. |

### Scoring anchors
- **0–25% of dimension:** absent, materially misleading, or broken.
- **26–50%:** present but weak, incomplete or inconsistent.
- **51–75%:** mostly correct with notable gaps.
- **76–90%:** strong; only minor issues remain.
- **91–100%:** excellent, complete and verified against the page's purpose.

Do not award points for content that merely exists if it is inaccurate, unclear or unsupported. If a check cannot be performed, mark it **Not verified**, explain why, and do not silently award full points.

## 4. Release gates
- **90–100:** ready for independent review/merge if all critical checks pass.
- **80–89:** minor revisions required.
- **70–79:** substantial revision required.
- **Below 70:** rework before review.
- Any critical failure blocks release regardless of score.
- A low baseline score is not a reason to rush or rewrite everything; prioritize issues by user impact, evidence and risk.

## 5. Critical failures
- Fabricated facts, clients, metrics, certifications, integrations or deployment status.
- Unsupported numerical claims, unfair comparisons, missing benchmark method or presenting estimates/targets as measured outcomes.
- Strategic positioning contradicts the AI-First / AI Connectivity direction without an explicit approved exception.
- Legacy conventional features are falsely represented as AI capabilities.
- Data-residency, provider no-training, privacy, security or “no installation” guarantees exceed verified architecture, plan terms or deployment scope.
- Demo/illustrative values presented as production results.
- Unsupported legal, security, privacy, performance or commercial guarantees.
- AI capability overstated; human approval or permissions omitted where material.
- Essential information exists only in an image, canvas, or inaccessible interaction.
- Broken primary navigation, CTA, form, canonical URL or key internal link.
- Personal, confidential or credential data exposed in page content or source.
- Page title/description materially misrepresent the page.

## 6. Page-specific checklist
### Customer communication
- [ ] The title says what the customer can accomplish, not merely the technology name.
- [ ] The H1 and first screen explain the target user, task and value.
- [ ] Acronyms are expanded or explained in plain language.
- [ ] Named AI platforms and third-party systems are listed only when compatibility is verified.
- [ ] Claims distinguish support/assistance from autonomous execution.
- [ ] Page is mapped to Public Services, ERP, SME, enabling capability or legacy case study.
- [ ] Legacy capabilities are accurately reframed as AI-connectable only where technically plausible.
- [ ] Quantitative claims follow the Evidence & Metrics skill and include source, date, method, scope and limitations.
- [ ] MCP/API benchmarks separate protocol value from platform value: when feasible compare A manual, B AI GUI/Browser, C direct REST API, D MCP over the same backend/connector as C, and E the delivered platform/orchestration layer. C vs D must hold task, data, model, permissions and backend constant; D vs E must itemize added platform capabilities. Include failure cases, frozen timeout/retry rules and transparent cost allocation.

### Content and evidence
- [ ] Scope, actors, workflow, inputs, outputs and exceptions are clear.
- [ ] Permissions, human review and audit are explained where relevant.
- [ ] Facts are traceable to credible sources or explicitly marked as assumptions.
- [ ] Limitations and prerequisites are not hidden.

### Search and discovery
- [ ] Unique title and meta description.
- [ ] Correct canonical, OG and Twitter metadata.
- [ ] One H1 and logical heading hierarchy.
- [ ] Useful internal links, descriptive anchors and image alt text.
- [ ] Structured data is truthful and consistent with visible content.

### Engineering and UX
- [ ] Semantic HTML5, mobile responsive, no horizontal overflow.
- [ ] Keyboard navigation, focus, contrast and labels checked.
- [ ] Links, CTAs, forms, images and scripts work.
- [ ] No console errors or unintended regressions.

## 7. Required scorecard format
Post this in the GitHub Issue twice: once before edits (Baseline), once after edits (Final).

```text
PAGE: <path> | ISSUE: #<number>
ASSESSMENT: Baseline / Final
ASSESSOR: <Citizen/agent>
DATE:
TOTAL: <x>/100

1. Customer clarity: <x>/20 — evidence:
2. Content/workflow: <x>/20 — evidence:
3. Visual presentation: <x>/15 — evidence:
4. SEO/internal links: <x>/10 — evidence:
5. GEO/AIO/entity clarity: <x>/10 — evidence:
6. Evidence/trust/privacy/legal: <x>/15 — evidence:
7. HTML/responsive/accessibility: <x>/10 — evidence:

CRITICAL FAILURES: None / list
TOP 3 STRENGTHS:
TOP 5 DEFECTS / GAPS:
PROPOSED TITLE:
PROPOSED H1:
PROPOSED META DESCRIPTION:
PRIORITIZED CHANGE PLAN:
NOT VERIFIED / BLOCKERS:
```

For the Final scorecard, replace the proposed title/H1/meta with the actual values and add PR link, test results and a concise before/after score delta.

## 8. Review output
The independent reviewer must verify the scorecard against the actual page and PR. Record the review score, critical failures, evidence inspected and remaining blockers. Do not mark a page passed if its scorecard is missing or behavior/claims could not be verified.

## 9. Portfolio-wide quality threshold (owner requirement, 20/12/2026)
- The release target for every new or materially revised article/page is **at least 90/100** using the seven-dimension rubric above. A page scoring 89 or below is not ready for release; revise and rescore rather than averaging away a weak dimension.
- The portfolio target is an **average score greater than 90/100** across all published editorial/solution/project pages. Report both the individual page score and the current portfolio mean; do not claim the portfolio target is met until all in-scope pages have been assessed.
- Do not inflate scores to meet the target. Any critical failure blocks release regardless of score.
- Scorecards must state what was actually inspected. Mark Lighthouse, live rendering, structured-data validation, crawl/index status, link crawl and mobile testing as Not verified unless run.
- A 90+ score requires evidence-backed claims, useful internal links, complete page metadata, truthful structured data, a clear entity/author relationship, and accessible visual explanations where relevant.
- For project articles, verify that the generated footer contains both same-category recommendations and useful cross-category recommendations. The build must regenerate these links when a new article is added.


## 10. Public evidence and bounded automation claims

Every article with no internal benchmark must apply `.github/skills/toritech-public-evidence-claims.md`. It must use primary public sources where possible, cite the exact claim, label evidence class, state source scope/date/limitations, and omit unsupported claims. External provider documents, standards and SLAs are context—not TORITECH performance evidence.

The following wording gates are mandatory:
- “100% thay thế thao tác thủ công” is allowed only for a clearly enumerated workflow where every routine human action in scope is automated and verified. Disclose OTP/MFA, CAPTCHA, approvals, exceptions, recovery and audit responsibilities. Never imply 100% replacement of people or universal autonomy.
- “Sẵn sàng 24/7” must mean design intent or configured scheduling unless continuous availability has been monitored and measured. Do not claim 100% uptime or an SLA from the existence of a scheduler/cloud account.
- Separate fixed infrastructure charges, recurring AI subscription fees, plan limits, API usage billing, overages, variable third-party fees and one-time integration costs. Never describe all AI cost as fixed merely because a subscription exists.
- Verify whether the exact AI subscription permits the intended integration/automation. Do not assume a consumer subscription includes API calls or unattended server-side use.

A critical failure is any unqualified 100% automation, 24/7 uptime, fixed-total-cost or unlimited-subscription claim without evidence. A high page score cannot waive this gate.


## 10. Article structure, readability and legal basis (mandatory)

Apply the customer-first order in toritech-digital-presentation.md: problem, solution, customer capabilities and workflow first; technical architecture, benchmark and implementation details later. A human reader should understand the offer by scanning the hero, section headings and opening paragraphs.

> Owner decision 20/12/2026: legal pages (terms, cookie, DPA, SLA…) and the company profile (Hồ sơ năng lực) may keep short tables; solution and project articles may not. 2.5D canvas scenes are allowed and encouraged on solution pages as extra illustration, provided all text and figures also exist in static HTML.

Public articles and solution/project pages must use paragraph-first presentation. Do not use tables, dense bullet lists or horizontally scrolling containers. Replace tables with short titled paragraphs/cards. Ensure no content requires sideways scrolling on mobile. MCP connection and setup instructions belong only in toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html and prompt-ket-noi-mcp-dich-vu-cong.md; benchmark methodology and results belong only in benchmark-danh-gia-hieu-qua-mcp.html. Solution pages link to these pages rather than duplicating their content.

Every public article about software, data, AI integration or digital services must include a concise “Tuân thủ pháp luật và bảo vệ dữ liệu” section. Screen and cite applicable instruments from the shared Public Evidence skill, including Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15, Nghị định 356/2025/NĐ-CP, Luật An ninh mạng 116/2025/QH15 and Luật Dữ liệu 60/2024/QH15. Mention Luật An ninh dữ liệu 39/2026/QH16 as upcoming from 01/07/2027, not as already effective. Applicability must be explained in context; a list of laws is not a compliance certification.

Critical failures include benchmark results or code examples embedded in the solution article, tables in solution/project articles, horizontal-scroll layouts in any public page, and a missing legal-basis section on a software/data article.