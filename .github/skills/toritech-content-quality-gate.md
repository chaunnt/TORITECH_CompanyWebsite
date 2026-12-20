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

## 2. Scoring rubric (100 points)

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

## 3. Release gates
- **90–100:** ready for independent review/merge if all critical checks pass.
- **80–89:** minor revisions required.
- **70–79:** substantial revision required.
- **Below 70:** rework before review.
- Any critical failure blocks release regardless of score.
- A low baseline score is not a reason to rush or rewrite everything; prioritize issues by user impact, evidence and risk.

## 4. Critical failures
- Fabricated facts, clients, metrics, certifications, integrations or deployment status.
- Demo/illustrative values presented as production results.
- Unsupported legal, security, privacy, performance or commercial guarantees.
- AI capability overstated; human approval or permissions omitted where material.
- Essential information exists only in an image, canvas, or inaccessible interaction.
- Broken primary navigation, CTA, form, canonical URL or key internal link.
- Personal, confidential or credential data exposed in page content or source.
- Page title/description materially misrepresent the page.

## 5. Page-specific checklist
### Customer communication
- [ ] The title says what the customer can accomplish, not merely the technology name.
- [ ] The H1 and first screen explain the target user, task and value.
- [ ] Acronyms are expanded or explained in plain language.
- [ ] Named AI platforms and third-party systems are listed only when compatibility is verified.
- [ ] Claims distinguish support/assistance from autonomous execution.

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

## 6. Required scorecard format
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

## 7. Review output
The independent reviewer must verify the scorecard against the actual page and PR. Record the review score, critical failures, evidence inspected and remaining blockers. Do not mark a page passed if its scorecard is missing or behavior/claims could not be verified.