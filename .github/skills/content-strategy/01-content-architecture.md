# 01 — Content Architecture

## 1. Architecture principles

- Organize around customer problems and business tasks, not internal technology names.
- Separate commercial solution pages, educational knowledge articles, technical documentation, project evidence and trust/legal resources.
- Build topic clusters around three content pillars and three target markets.
- Keep adjacent legacy capabilities visible without making them competing brand pillars.
- Improve existing pages before adding new ones.
- Keep all current public URLs stable unless a Founder-approved migration plan says otherwise.

## 2. Content types and their jobs

### A. Brand and company pages
Examples: home, about, company profile, contact.
Purpose: define the entity, positioning, capabilities, legal identity, delivery model and next step.

### B. Solution pages
Purpose: convert a business problem into a clear service/solution proposition. Explain customer, task, capabilities, workflow, boundaries, deployment, security, proof and CTA. Do not turn these into tutorials or benchmark reports.

### C. Knowledge pillar pages
Purpose: serve as the canonical overview of a subject and link to the most useful supporting articles, solutions and documentation. Each pillar page must answer the central question and define the scope of its cluster.

### D. Knowledge articles
Purpose: answer a specific search intent or decision question in depth. Each article has one primary intent and one canonical destination.

### E. Technical documentation
Purpose: provide exact setup, configuration, API/MCP behavior, supported clients, request/response examples, limitations and troubleshooting. Keep credentials and sensitive endpoints private.

### F. Projects, case studies and models
Purpose: show evidence of work. Distinguish production, tested, demo, interactive model, proposed architecture and illustration. A project catalog entry is not proof of a paying customer or production deployment.

### G. Trust and legal resources
Purpose: explain security controls, data flows, privacy, legal terms, DPA, SLA and service boundaries. Legal pages are not marketing claims or compliance certifications.

### H. Industry / market pages
Purpose: translate a capability into the language, workflows and constraints of a target market: Public Services, Enterprise Systems or SME Business Operations.

## 3. Proposed logical site architecture

This is a content model, not an instruction to change current URLs immediately.

- Home
- Solutions
  - Enterprise AI Integration
  - MCP / AI Connectivity
  - AI Agent & Workflow Automation
  - Enterprise AI Architecture / Private Deployment (only if commercially supported)
  - AI Vision & VMS (adjacent capability)
  - Booking & Orchestration (adjacent capability)
- Industries
  - Public Services
  - Enterprise Systems
  - SME Business Operations
- Knowledge
  - AI Integration & MCP
  - AI Agent & Workflow Automation
  - Enterprise AI Architecture, Security & Governance
- Projects / Case Studies
  - Verified deployments
  - Tested integrations
  - Demos and interactive models
  - Proposed architectures
- Documentation
  - MCP setup and supported clients
  - API reference
  - Connector catalogue / registry (only verified public modules)
  - Troubleshooting
- Trust Center
  - Security and data governance
  - Privacy and legal resources
  - DPA / SLA / service terms
- Company
  - About
  - Company profile
  - Engineering / authors
  - Contact

## 4. Navigation recommendation

Do not add all topic pages to the top navigation. Keep the main navigation compact:
- Solutions
- Industries
- Projects
- Knowledge
- Documentation
- Trust Center
- About
- Contact / CTA

On the current static website, implement navigation changes only after the Founder approves a concrete page plan and confirms the build-source path.

## 5. Pillar page requirements

Each pillar landing page should include:
- Plain-language definition and customer problem.
- Scope: what is included and excluded.
- Core concepts and architecture.
- Typical workflows and use cases.
- Decision guidance and alternatives.
- Security, permissions and governance implications.
- Links to solution pages, technical docs and relevant case studies.
- FAQ that answers genuine buyer/developer questions.
- Named author/reviewer and last-updated date.
- CTA matched to the user's intent.

## 6. Bilingual architecture

Current site is Vietnamese-first and uses static HTML. Do not add bilingual blocks to every current page as a shortcut.

Recommended target:
- Vietnamese pages retain existing root-level URLs.
- English localized editions use `/en/<descriptive-slug>/` or another consistent scheme selected after reviewing the current static build.
- Use reciprocal hreflang only when both language versions are complete and canonicalized correctly.
- Do not publish an English placeholder or a thin translation just to populate the folder.
- Validate how `tools/build.py`, sitemap generation, canonical tags and navigation handle nested language paths before implementation.
- Until the build supports this safely, draft English versions in the editorial repository or branch and do not publish them.

## 7. URL and migration safeguards

Existing skills govern URL naming and redirects. In particular:
- New URL names must follow the current rule (five or more words, descriptive, lowercase, hyphen-separated, no accents) unless an explicit existing convention applies.
- Existing short URLs such as `dat-lich.html`, `ai-vision-vms.html` and `lien-he.html` must not be changed merely to satisfy the new naming rule.
- Never change an indexed URL without recording current URL, target URL, reason, redirect implementation, internal link updates and sitemap outcome.
- Do not delete or redirect confidential/skipped artifacts into public pages.
