# 07 — Internal Linking & Topic Cluster Rules

## 1. Link graph

Each content pillar should connect:
- Pillar overview → all core supporting articles.
- Supporting article → its parent pillar.
- Supporting article → one relevant solution page.
- Solution page → relevant documentation, trust resources and proof pages.
- Case study/project → relevant pillar, solution and related projects.
- Market hub → relevant solutions and case studies across pillars.
- Trust Center → applicable policies, DPA, SLA and security explanations.

Do not force links where the subject is not genuinely related.

## 2. Link intent

Use links for one of five purposes:
1. **Learn:** definitions, background and deeper explanation.
2. **Evaluate:** comparison, architecture, security, cost and deployment.
3. **Verify:** docs, references, case studies and benchmark methodology.
4. **Act:** request assessment, demo or contact.
5. **Govern:** privacy, DPA, SLA, security and legal responsibilities.

Anchor text should describe the destination, not say only “click here” or “read more”.

## 3. Cannibalization controls

For each page record:
- One primary query / intent.
- One canonical URL.
- One parent topic.
- Related but distinct supporting queries.
- Pages it must not duplicate.

Typical distinctions:
- MCP solution page = customer problem, service scope, outcomes and buying decision.
- MCP guide = setup, compatibility, module list, permissions and connection steps.
- Technical docs = exact API/MCP examples and configuration.
- Knowledge article = independent explanation of one topic.
- Benchmark page = methodology, test conditions and results.
- Project page = a specific implementation/demo/model and its actual status.

Do not make separate pages for tiny keyword variants. Consolidate them into a stronger page unless search intent and content purpose materially differ.

## 4. Contextual cross-links

Examples:
- “MCP là gì?” → AI Integration pillar and MCP solution page.
- “MCP vs REST API” → technical docs and integration solution.
- “AI Agent phê duyệt nghiệp vụ” → AI Agent pillar, workflow solution and Trust Center.
- “RAG doanh nghiệp” → Enterprise AI Architecture pillar and relevant docs.
- MISA / accounting connector project → P1 integration and P2 workflow articles, if the project content supports those claims.
- AI Vision project → AI Vision solution and adjacent capability hub; only cross-link to AI Integration where a real connector or proposed integration is explained.
- Booking project → Booking solution and P2 workflow concepts where relevant.

## 5. Link quality

- Link to canonical URLs, not redirects.
- Avoid repeated exact-match anchors in every paragraph.
- Avoid footer link stuffing.
- Every important page should be reachable from a relevant hub.
- Avoid orphan articles.
- Validate every local path and fragment after build.
- Use breadcrumbs where appropriate and ensure structured data matches visible breadcrumbs.

## 6. Bilingual links

When English editions exist:
- Link language switchers to the true equivalent page, not the English home page.
- Use reciprocal hreflang and self-canonical tags.
- Do not use hreflang for incomplete or materially different pages.
- Keep language navigation accessible and consistent.
