# Skill: TORITECH Digital Presentation & Page Authoring

## Purpose
Create and improve TORITECH website pages that explain a solution clearly, build trust, and help a customer decide what to do next. Pages should be presentation-first, knowledge-complete, evidence-led, and machine-readable.

## 1. Start with the customer outcome
- Lead with the problem solved, task enabled, or business outcome—not an acronym, protocol, framework, or internal project code.
- Use plain Vietnamese and concrete verbs: kết nối, tra cứu, đối soát, quản lý, giám sát, đặt lịch, xử lý, hỗ trợ hạch toán.
- Explain who uses the solution, what they can do, and which systems it works with.
- Put technical terms (MCP, API, AI Agent, VMS, OCR, etc.) in a subtitle, explanation, architecture section, or technical details.
- Mention Claude, ChatGPT, Gemini, or named third-party products in a headline only when compatibility has been verified and the names genuinely help customer understanding.
- Avoid implying that AI performs a fully autonomous or legally binding action when human review/approval is required. Prefer “hỗ trợ”, “đề xuất”, “soạn”, “tra cứu” or “thực hiện theo quyền được cấp” as appropriate.

## 2. Editorial language for MCP
Preferred short label: **MCP – Kết nối AI với công cụ, dữ liệu và ứng dụng**.
Preferred customer-facing idea: **Để AI thực hiện công việc thực tế**.
Preferred explanation: **MCP giúp AI kết nối với phần mềm, dữ liệu và công cụ bên ngoài để thực hiện các tác vụ theo quyền được cấp.**
Technical explanation: **MCP (Model Context Protocol) là giao thức kết nối AI với công cụ, dữ liệu và ứng dụng bên ngoài.**

Do not lead every project title with “MCP”. For a concrete use case, use the task-led title, e.g. “Kết nối Claude, ChatGPT, Gemini với phần mềm kế toán MISA để hỗ trợ hạch toán” only if the integrations and capabilities are verified. If autonomous posting is not verified, do not say “tự động hạch toán”.

## 3. Recommended page flow
Adapt to the page's purpose; do not force every section onto every page.
1. Hero: customer-outcome headline, concise explanation, clear CTA, credible visual.
2. Context: who has the problem and why it matters.
3. Solution: what TORITECH provides and what it does not provide.
4. Workflow: actors, steps, approvals, exceptions and outputs.
5. Architecture/integrations: data flow, systems, interfaces and permissions.
6. Capabilities/use cases: concrete scenarios with realistic examples.
7. Benefits: measurable only when supported by evidence; otherwise describe qualitative outcomes.
8. Security/privacy/governance: data access, consent, retention, audit and human oversight.
9. Deployment/operation: prerequisites, limits, support model and rollout stages.
10. Evidence/FAQ/CTA: references, caveats, next step.

## 4. Presentation and visual storytelling
- Treat a long page as a sequence of coherent presentation sections, not an unstructured wall of text.
- Give each section one main takeaway, a clear heading, a useful visual or diagram, and supporting explanation.
- Choose visuals that explain: architecture, data flow, workflow, role/permission matrix, before/after comparison, timeline, dashboard, or evidence gallery.
- Every diagram must also have an accessible text equivalent; do not hide essential facts inside an image.
- Label illustrative/demo data clearly. Provide captions and meaningful alt text.
- Avoid decorative graphics that do not improve understanding.

## 5. Knowledge completeness
Where relevant, explain:
- Intended users and stakeholders.
- Problem, scope, and explicit non-goals.
- Components and responsibilities.
- Inputs, outputs, data ownership, data flow and lifecycle.
- Connected systems and integration prerequisites.
- Normal workflow, errors, retries, exceptions and human approval.
- Authentication, authorization, least privilege, logging and audit.
- Privacy, consent, retention and deletion.
- Operational limits, availability assumptions and support.
- Alternatives, dependencies, risks and unresolved questions.

Do not invent clients, deployments, performance figures, certifications, legal conclusions, integrations, pricing, or production status. Distinguish **đã vận hành**, **đang thử nghiệm**, **bản demo**, **đề xuất**, **minh họa**, **giả định** and **chưa xác minh**.

## 6. SEO, GEO, AIO and machine readability
- Give every page a unique, accurate title and meta description written for searchers.
- Use one clear H1; organize content with descriptive H2/H3 headings.
- Keep canonical URL, Open Graph and Twitter metadata aligned with the actual page.
- Use descriptive internal links and meaningful image alt text.
- Add structured data only when it accurately represents visible, verified content.
- State entities and relationships explicitly: TORITECH provides what, for whom, connected to which systems, for what task.
- Answer likely customer questions directly in natural language.
- Avoid keyword stuffing, repetitive boilerplate and unsupported superlatives.
- Never promise search ranking, AI citation, or rich-result eligibility.

## 7. Engineering and accessibility
- Use semantic HTML5 and preserve the repository's established architecture and conventions.
- Ensure responsive behavior for mobile, tablet and desktop.
- Maintain keyboard access, visible focus, readable contrast, labels and appropriate landmarks.
- Optimize images and avoid unnecessary dependencies or heavy scripts.
- Preserve working navigation, forms, analytics and existing integrations unless the issue explicitly changes them.
- Check console errors, broken links, image loading and layout overflow.

## 8. Handoff
For each completed page, report:
- File path and public URL.
- Customer problem and solution summary.
- Material content changes and sources/evidence.
- Metadata and structured-data changes.
- Assets/diagrams added or changed.
- Responsive, accessibility and functional QA performed.
- Remaining assumptions, limitations and follow-up work.

## 9. MCP and API product pages (mandatory when relevant)
- If TORITECH has both MCP and a common REST API, explain them as complementary interfaces: MCP for AI clients/agents and REST API for applications, services and conventional integrations. Do not describe MCP as the only integration path.
- Publish only verified public endpoint/base-path information. For the current NOVARIACE/TORITECH MCP service, use the exact path `/MCP` on the verified service host; link to the technical documentation for setup and authentication. Never publish secrets, real API keys, customer identifiers or unredacted payloads.
- Include a protocol-level request/response example and a REST API example when available. Clearly label sanitized/sample values; examples must be syntactically valid and must not imply an endpoint or method that has not been verified.
- Name NOVARIACE and TORITECH as authors/developers where this is the actual collaboration. Describe roles only when confirmed; do not imply a legal partnership, certification or customer endorsement.
- For live connectors, link to the specific implementation/use-case page and distinguish live, demo, tested, proposed and reference architecture.
- Include a static HTML5/SVG architecture/data-flow visual with an accessible text equivalent; include user/AI client, MCP/API boundary, connector/service layer, source systems/data stores, identity/permissions, approvals and audit where applicable.
- Link to at least one relevant page in the same category and one useful page in another category. Prefer contextually relevant pages, not generic link stuffing.
- After editing a page, run the repository build and internal-link audit; verify generated related links, sitemap, llms.txt and broken local anchors/paths.


## 10. Customer-first article structure and reading order (mandatory)

Public solution pages and project articles must be written for a busy human reader first, while retaining enough explicit context for search engines and AI systems. Put the customer problem and solution before technical details.

Recommended order:
1. Hero: plain-language outcome, intended customer and a clear next step.
2. Problem: what the customer currently struggles with and why it matters.
3. Solution: what TORITECH provides and what changes for the customer.
4. Capabilities: concrete tasks and use cases, grouped by customer role or workflow.
5. How it works: a short, understandable sequence from request to result.
6. Benefits: operational value, without unsupported percentages or guarantees.
7. Trust and legal basis: data handling, permissions, human approval, limitations and applicable legal references.
8. Deployment: prerequisites, operating model, exception handling and support.
9. Technical details: architecture, interfaces, integrations and constraints.
10. Benchmark: one short explanatory paragraph linking to the dedicated benchmark page. Do not reproduce test design, raw results or measurement tables in the solution article.
11. Documentation: link to the technical/testing documentation page for configuration, payloads, API routes and code samples. Do not place code samples in the solution article.
12. FAQ and CTA.

The order may be adapted to the solution, but problem → solution → customer capabilities must appear before technical architecture, code, detailed benchmark or implementation internals. Put the most important answer in the first screen and first paragraphs. Use descriptive headings and short paragraphs so a reader can scan the page without reading every word.

## 11. Paragraph-first presentation; no tables or horizontal scrolling

> Owner decision 20/12/2026: legal pages and the company profile (Hồ sơ năng lực) may keep short tables; solution and project articles may not.

- Public articles, solution pages and project pages use headings and ordinary paragraphs as the default content format. Do not use data tables, comparison tables or dense bullet lists in these pages.
- Replace tables with short titled sections or cards, each explained in one or more concise paragraphs. A comparison should be expressed as a series of clearly labelled paragraphs, not a table.
- Do not create horizontal scrolling containers, minimum-width diagrams, wide code blocks or responsive table wrappers. The public article must fit the viewport without sideways scrolling on mobile.
- Prefer static, responsive HTML/CSS visuals and simple diagrams that scale to the available width. Any visual must have a text equivalent. A 2.5D canvas scene is allowed and encouraged on every specific solution page as extra illustration (owner decision 20/12/2026), but all text and figures must also be present in static HTML; see `toritech-url-du-nghia-noi-dung-tinh-minh-hoa-2-5d-khong-xuat-mp4.md`.
- This rule concerns public editorial pages. Detailed code examples belong on the technical/testing documentation page, where code formatting is appropriate; benchmark methods and results belong on the dedicated benchmark page.

## 12. Technical material and benchmark separation

The solution article is not the API manual or test report. Link to toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html for MCP setup and the module list, and to prompt-ket-noi-mcp-dich-vu-cong.md for the agent install prompt. Link to benchmark-danh-gia-hieu-qua-mcp.html for methodology, test conditions and actual measurement updates. Keep the links visible and descriptive. The benchmark page is updated over time; do not duplicate its content in each solution article.