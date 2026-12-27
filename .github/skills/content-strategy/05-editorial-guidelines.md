# 05 — Editorial Guidelines (Vietnamese & English)

## 1. Editorial voice

- Expert, calm, specific, practical and transparent.
- Write for a business decision-maker first; explain engineering accurately without unnecessary jargon.
- Lead with the task or business problem, not the acronym.
- Prefer concrete verbs: connect, retrieve, reconcile, draft, classify, approve, route, monitor, audit.
- Explain abbreviations at first use.
- Avoid hype, generic AI futurism, exaggerated urgency and repetitive AI-generated phrasing.

## 2. Audience and article intent

Every brief must state:
- Primary reader and role.
- Problem or decision they are trying to solve.
- Search intent: informational, technical, commercial investigation or transactional.
- What the reader should understand or do after reading.
- Primary pillar and target market.
- Canonical page and internal-link destinations.
- Evidence available and evidence missing.

Do not write an article simply because a keyword exists.

## 3. Standard article brief

Before drafting, AUREN prepares and approves the brief. Claude receives it and writes only the article draft. The brief must include:
1. Working title and proposed H1.
2. Primary query and secondary query cluster.
3. Search intent and audience.
4. Unique angle / original contribution.
5. Outline with direct answer near the top.
6. Facts requiring primary sources.
7. TORITECH claims requiring internal confirmation.
8. Related solution, docs, trust and case-study links.
9. Proposed CTA.
10. Proposed Vietnamese and English URL strategy.
11. Duplication/cannibalization check.
12. Evidence/status labels.

The approved brief is included in the GitHub Issue for Founder visibility. Claude does not create or approve briefs.

## 4. Recommended structure

Adapt to article type. Do not force every section into every page.

- H1: one clear promise or question.
- Opening: answer the main question in the first 1–3 paragraphs.
- TL;DR: optional, only when it improves scanning.
- Definition / context.
- How it works: explain components and sequence.
- Practical example: clearly label synthetic, demo or real evidence.
- Architecture / workflow visual where useful.
- Alternatives and comparison: fair, scoped and evidence-based.
- Limitations, prerequisites and failure cases.
- Security, permissions and human approval where relevant.
- Legal and data protection context for software/data/AI articles, using current official sources.
- FAQ: only genuine unanswered questions; do not add filler.
- References: primary sources first, include publication/version/access dates when relevant.
- Author and technical reviewer.
- Last reviewed date.
- Contextual CTA.

Existing site-specific presentation rules still apply: solution/project pages are paragraph-first, no tables, no horizontal scroll, code samples and benchmark results stay on their dedicated resources, and every new or materially revised page must meet the existing Content Quality Gate.

## 5. Bilingual writing policy

Vietnamese:
- Natural Vietnamese, not literal English syntax.
- Explain technical terms in Vietnamese, then retain the English term in parentheses where useful.
- Use examples relevant to Vietnamese business and public-service workflows.
- Legal references must be checked against current Vietnamese official sources.

English:
- Write for international technical and enterprise readers, not as a word-for-word translation.
- Use accepted technical terminology and concise architecture explanations.
- Replace Vietnam-specific assumptions with explicit context; do not silently generalize local law or market practice.
- Preserve product names, technical API terms and verified compatibility claims.
- If an example depends on Vietnamese law or a local government workflow, label the jurisdiction.

Localization QA:
- One primary language per page.
- No mixed-language paragraphs except proper technical terms.
- Equivalent scope and evidence across both versions.
- Different title/meta descriptions tailored to each language's search intent.
- Reciprocal hreflang only after both pages are published and validated.
- No English page until the current build can support its URL, canonical, sitemap and navigation safely.

## 6. Evidence and citation

Use primary official documentation, standards, government sources and peer-reviewed research where appropriate. Cite the exact claim. Do not cite a search snippet if the underlying source is accessible.

Separate:
- TORITECH measured evidence.
- Customer/operator-provided observation.
- Vendor-published claim.
- Public standard/specification.
- Calculated estimate.
- Illustrative scenario.
- Target / not yet achieved.

No fabricated customer, partner, benchmark, price, deployment, certification or performance claim. Missing information must be written as `[FOUNDER INPUT REQUIRED: ...]` in internal drafts and must not appear as a public factual statement.

## 7. Customer-first and technically honest language

Explain:
- Who uses the capability.
- What task is performed.
- Which systems are connected.
- What data and tools are exposed.
- What the AI can and cannot do.
- Which operations require approval.
- What happens when a call fails or data is incomplete.
- How permissions, logs and audit work.

Do not say “fully autonomous” if the workflow includes human approval or exception handling. Do not imply that a completed tool call equals a correct business result.

## 8. Security and data-processing scope
When writing about MCP security, explicitly separate:
- TORITECH-controlled components: MCP server, connectors, APIs, authentication/authorization, tool permissions, transport, logs and any storage operated by TORITECH.
- Customer-controlled components: AI client configuration, credentials supplied by the customer, source-system permissions and deployment choices.
- Third-party model providers: prompt/inference processing, retention, training use and account-level controls are governed by that provider's terms and settings, not by TORITECH.

Describe the actual data flow and identify where each control applies. Do not imply that TORITECH can change or guarantee the internal storage/retention practices of an external AI provider. Avoid unqualified claims such as end-to-end encryption, zero retention, Vietnam-only storage, On-Premise, immutable audit logs or Zero Data Training. State only what is technically verified for the specific MCP deployment; otherwise mark `[FOUNDER INPUT REQUIRED]` and do not publish the claim.

## 9. SEO craft

- Unique title and meta description.
- One H1 and descriptive H2/H3 hierarchy.
- Primary query in title/H1/opening only where natural.
- Clear definitions and direct answers.
- Useful internal links with descriptive anchor text.
- Descriptive image alt text.
- Structured data only when accurate and visible on the page.
- No keyword-density targets or arbitrary word counts.
- No boilerplate FAQ blocks repeated across articles.
- No promise of rankings, AI citations or rich results.

## 9. Visual and page craft

Use diagrams to explain architecture, sequence, data flow, permission boundaries and human approval. Visuals must have a text equivalent and meaningful alt/caption. Label mockups and generated images as illustrative. Keep essential text and numbers in static HTML, not hidden in canvas or JavaScript.

## 10. Claude's writing workflow

1. Read the strategy index, this editorial guide, the quality/role-boundary guide and the approved brief.
2. Read the existing target and related pages supplied in the brief.
3. Research primary sources relevant to the assigned article; cite exact claims.
4. Draft only the requested article body in the approved language and scope.
5. Mark missing facts as `[FOUNDER INPUT REQUIRED: ...]`; never guess.
6. Return the draft, source list and unresolved questions to AUREN.

AUREN performs the audit, prepares the brief, checks cannibalization and internal links, reviews evidence/legal/privacy/security claims, scores quality, handles SEO/technical integration and prepares the PR. Founder approves sensitive claims and merges. Claude does not implement or publish.
