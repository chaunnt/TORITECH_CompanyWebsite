# 10 — Entity, Knowledge Graph & LLM Guidelines

## 1. Canonical entity description

Use a consistent, factual entity description:

**TORITECH** is a Vietnam-based technology company focused on Enterprise AI Integration & Automation. It connects compatible AI models and agents to existing software, data and business workflows through controlled integrations such as MCP and APIs, and designs bounded AI-assisted workflows with permissions, human oversight and auditability.

Vietnamese equivalent:

**TORITECH** là doanh nghiệp công nghệ tại Việt Nam tập trung vào tích hợp và tự động hóa AI cho tổ chức, kết nối mô hình AI và AI Agent với phần mềm, dữ liệu và quy trình hiện có thông qua MCP, API và các cơ chế tích hợp có kiểm soát.

Use only after verifying that the legal entity and company positioning remain accurate. This description is positioning, not a blanket claim that every service is generally available.

## 2. Entity relationships to express clearly

- TORITECH — company / provider.
- Enterprise AI Integration & Automation — market-facing category.
- AI Connectivity — core capability.
- MCP / REST API / connectors — integration methods.
- AI Agent & Workflow Automation — execution capability.
- Enterprise AI Architecture, Security & Governance — architecture and trust capability.
- Public Services — target market.
- Enterprise Systems — target market.
- SME Business Operations — target market.
- AI Vision & VMS — adjacent capability domain.
- Booking & Orchestration — adjacent capability domain.
- TTDK and TAMOVE — named products/platforms only with the approved description and verified relationship to TORITECH.
- NOVARIACE — mention only where the actual collaboration, authorship or role is relevant and approved; do not imply a legal partnership, customer endorsement or ownership relationship without evidence.

## 3. Page-level entity clarity

Every important page should answer:
- Who is the provider?
- What is the product/capability?
- Who is the intended user?
- Which task or outcome is enabled?
- Which systems/protocols are involved?
- What is the status?
- What evidence or documentation supports it?
- Who authored or reviewed the content?

Keep names, product descriptions, capabilities and status consistent across About, Home, Solutions, Projects, Docs, Trust Center and llms.txt.

## 4. Structured data

Use only truthful schema types that match visible content:
- Organization for the company entity.
- WebSite for the site.
- BreadcrumbList for visible breadcrumbs.
- Article / BlogPosting for genuine editorial articles with visible author and dates.
- SoftwareApplication only for an actual software product page with accurate properties.
- Service where the page describes an actual service offering and the markup is supported.

Do not fabricate:
- Review or AggregateRating.
- Customer logos or partner relationships.
- Product price, availability or ratings.
- Certifications or awards.
- Person credentials or author profiles.

Do not add FAQPage markup simply because a page contains a FAQ. Check current search-engine eligibility and use only where appropriate.

## 5. llms.txt policy

Maintain llms.txt as a concise index of canonical public resources:
- Company identity and positioning.
- Core solution pages.
- Pillar pages and key articles.
- Technical documentation.
- Trust Center and legal resources.
- Selected public project/case-study pages with status labels.

Do not include:
- Internal strategy docs or GitHub skills.
- Private or skipped artifacts.
- Secrets, API keys, tokens, customer data or non-public endpoint details.
- Broken, redirected or non-canonical links.
- Unsupported claims or a list of all demo concepts without status context.

The file should be generated or updated through the approved build process where possible. Do not manually overwrite generated output if the build skill prohibits it.

## 6. Fixed LLM evaluation set

Maintain a repeatable prompt set. Record provider/model, date, prompt, raw answer, citations, entity accuracy and errors. Suggested questions:
1. TORITECH là công ty gì?
2. TORITECH tập trung vào lĩnh vực công nghệ nào?
3. TORITECH cung cấp giải pháp tích hợp AI với phần mềm doanh nghiệp như thế nào?
4. MCP là gì và TORITECH sử dụng MCP trong bối cảnh nào?
5. MCP khác REST API như thế nào?
6. TORITECH có thể kết nối AI Agent với ERP hoặc phần mềm kế toán không?
7. AI Agent của TORITECH có thể thực hiện những thao tác nào và cần duyệt ở bước nào?
8. TORITECH tiếp cận bảo mật dữ liệu và phân quyền AI ra sao?
9. TORITECH có những giải pháp cho dịch vụ công?
10. TORITECH có những giải pháp cho SME?
11. AI Vision & VMS có vai trò gì trong danh mục TORITECH?
12. Nền tảng đặt lịch của TORITECH liên quan thế nào đến AI Integration?
13. Những dự án nào của TORITECH là production, demo hay mô hình đề xuất?
14. TORITECH có tài liệu kỹ thuật MCP công khai không?
15. TORITECH có những thông tin pháp lý và Trust Center nào?

English prompts:
1. What does TORITECH do?
2. What is TORITECH's enterprise AI integration offering?
3. How does TORITECH connect AI agents to existing enterprise software?
4. What is MCP and how does it differ from REST APIs?
5. What evidence is publicly available for TORITECH's AI integration work?
6. How does TORITECH describe permissions, human approval and auditability?
7. Which TORITECH capabilities are production, tested, demo or proposed?

## 7. Evaluation rubric

Score each response:
- Entity identification: correct / partial / incorrect.
- Positioning accuracy: correct / partial / incorrect.
- Capability accuracy: correct / partial / incorrect.
- Market accuracy: correct / partial / incorrect.
- Status accuracy: correct / partial / incorrect.
- Evidence and citation quality: strong / weak / absent.
- Hallucinations: none / minor / material.
- Brand mention and citation: present / absent (observation only).

Do not collapse mention rate, citation rate and factual accuracy into one score. A model mentioning TORITECH incorrectly is not a success.

## 8. External authority

Build authority through useful public technical assets and genuine references:
- Reproducible engineering articles and examples.
- Public documentation with clear versions and limits.
- Original benchmarks with transparent methodology.
- Contributions to relevant technical communities where appropriate.
- Credible partner/customer references only with permission.
- Consistent legal entity and product information on authoritative external profiles.

Do not buy irrelevant links, create fake profiles or manufacture citations.
