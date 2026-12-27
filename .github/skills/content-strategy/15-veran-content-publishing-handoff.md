# VERAN — TORITECH Website Content Publishing Handoff

**Purpose:** hand over routine editorial publishing to VERAN without changing the site's architecture, service boundaries or legal commitments.

**Current release branch:** `docs/enterprise-content-strategy-2027`  
**Release PR:** [#87](https://github.com/chaunnt/TORITECH_CompanyWebsite/pull/87)  
**Release tracker:** [Issue #88](https://github.com/chaunnt/TORITECH_CompanyWebsite/issues/88)

> This guide covers website publishing only. It does not change VERAN's separate responsibilities in other campaigns or authorize external partner outreach.

## 1. Roles and boundaries

### VERAN owns
- Editorial planning, article drafting, factual source collection and content freshness.
- Creating/updating project and article entries in the site's content catalogue.
- SEO title, description, headings, internal links, image alt text and publication date.
- Previewing the page and submitting a focused pull request.

### Release maintainer / Founder approval required for
- Architecture, shared layout/CSS, build scripts, redirects, navigation and deployment workflow.
- Legal entity name, enterprise/tax code, registered address and legal representative.
- Legal/privacy/security/SLA wording, data retention, subprocessors and data location.
- Public availability of APIs, MCP modules, integrations, pricing, signed partnerships or production status.
- Any claim that a prototype, demo or proposal is an operating service.

## 2. Source of truth

| File | Responsibility |
|---|---|
| `tools/projects.json` | Project/article catalogue, category, type, description, date and legacy route |
| `tools/add_work.py` | Adds a project page and records its publication date |
| `tools/tin_moi.py` | Builds the six newest dated items for the homepage |
| `tools/build.py` | Generates site HTML, metadata, shared header/footer, thumbnails and listing outputs |
| `tools/legal.py` | Legal/policy page content |
| `.github/skills/content-strategy/14-website-release-execution-plan.md` | Release sequence and acceptance criteria |

Do not edit generated HTML as the only source of a change. Edit the relevant source, run the build, and commit the generated output in the same PR.

## 3. Add a project/article page

Before adding:
1. Search `tools/projects.json` for the same title, artifact slug and destination.
2. Confirm the item is suitable for public publication. Official letters, submissions, proposals to authorities and confidential documents must not be copied into public pages.
3. Classify the item honestly:
   - `Mô hình tương tác`
   - `Mô phỏng 2.5D`
   - `Trang sản phẩm`
   - `Đề xuất dự án`
   - `Đề xuất kiến trúc`
   - `Ứng dụng web`
4. State whether it is operating, pilot, demo, prototype or proposal in the page copy. The `kind` value describes the artefact type; it does not prove production status.

Example (replace every placeholder with verified values):

```bash
python3 tools/add_work.py \
  --src /path/to/reviewed-page.html \
  --name ten-trang-khong-dau \
  --cat mcp \
  --slug <artifact-uuid> \
  --title "Tiêu đề trang" \
  --desc "Mô tả ngắn đã kiểm chứng" \
  --kind "Mô hình tương tác"

python3 tools/build.py
```

Allowed categories in the current catalogue are `vision`, `booking`, `mcp`, and `game`. The category taxonomy is part of the wider information-architecture work; do not invent new category keys without approval.

For a document that must not be published, use `--doc` so it is recorded in `skipped`. For a reviewed item intentionally excluded, use `--skip --reason "..."`. Never copy confidential source documents into `du-an/`.

## 4. Homepage latest posts

- Add a valid `date` field to the relevant `works` entry in `tools/projects.json`.
- The homepage displays up to six newest dated items.
- `tools/build.py` calls the latest-post generator when rebuilding the homepage. `tools/tin_moi.py` can refresh the marked latest-post block separately, but it is not a substitute for the full build after adding a page.
- Keep dates in `YYYY-MM-DD` format. Do not backdate content to make it appear more recent.

## 5. Article/page template

Use this structure for a new project story or technical article. Omit sections that do not apply; never fill gaps with invented claims.

1. **Title:** customer problem or outcome, not internal project jargon.
2. **Meta description:** one sentence describing who the page helps and what it explains.
3. **H1:** one clear customer-facing heading.
4. **Summary:** 2–3 sentences stating the problem, proposed/operating solution and status.
5. **Context:** the customer/operational problem and why it matters.
6. **How it works:** numbered steps or a simple workflow/architecture diagram.
7. **Status and scope:** explicitly state operating, pilot, demo, prototype or proposal; identify dependencies and exclusions.
8. **Evidence:** source links, measured results, date, sample size and measurement method. Label operator-reported or illustrative data.
9. **Data and trust:** data categories, controller/processor boundary, access, retention and third-party dependencies only where verified.
10. **Outcome and limitations:** what is improved, what is not yet measured, and what remains project-specific.
11. **CTA:** one relevant next action with a working internal destination.
12. **FAQ and related pages:** 3–5 real questions and 2–4 relevant internal links.

### Update cadence

- Check product/service status and broken links monthly.
- Review project descriptions, evidence dates and screenshots quarterly.
- Update legal, privacy, security and SLA wording immediately after an approved policy or contract change.
- Recheck pricing and partner/integration status before every publication.
- Do not silently change the publication date to make old content appear new.

## 6. Editorial and factual guardrails

- **MCP:** the TORITECH public module catalogue is not open for public connection. The NOVARIACE MCP endpoint is a separate service with OAuth; never present its endpoint or credentials as a TORITECH public endpoint or setup guide.
- **MoMo/ZaloPay:** describe as integration directions unless a signed partnership and approved wording are available.
- **TTDK/TAMOVE:** these are operating platforms. Do not imply every proposed integration or feature is already live.
- **AI Vision/VMS:** describe project scope, equipment, data sources and operating commitments per deployment.
- **Privacy/security:** do not promise universal encryption, logging, data residency, anonymization or fixed retention unless the exact control is verified for that service.
- **SLA:** do not publish uptime, response, RPO/RTO or backup targets unless included in a signed service appendix and supported by operations.
- **Pricing:** publish only approved current prices and define unit, VAT, period, eligibility and exclusions.
- **Legal entity:** the company name, tax code, address and representative shown on the current website are under verification. Do not edit, repeat or treat them as confirmed until the Founder provides the current GCN ĐKDN/official registry record.
- Use “vi phạm giao thông” rather than the retired term “phạt nguội” in new public copy.
- Do not use “Xuất MP4”. The old `showcase/` routes are redirects; publish new work under `du-an/`.

## 7. Page QA before opening a PR

- [ ] One clear H1; title and meta description describe the customer task/outcome.
- [ ] Claims are sourced; operating/demo/proposal status is explicit.
- [ ] Internal links resolve; no placeholder URL presented as a live endpoint.
- [ ] Images have meaningful alt text and are optimized.
- [ ] Mobile preview at 390px and tablet/desktop at 768px/1280px has no horizontal overflow.
- [ ] Keyboard focus, headings and link labels are reviewed.
- [ ] Run `python3 tools/build.py`.
- [ ] Run `python3 .github/scripts/build_check.py`.
- [ ] Commit source and generated outputs together; submit a focused PR and link the relevant issue.

The release CI currently builds 25 pages. A green build does not replace factual, legal or production verification.

## 8. Release status at handoff preparation

- PR #87 is open and unmerged.
- Latest build-check #108 passed with no blocking errors and no whole-site generated-output drift warnings.
- Homepage, About, profile, technical docs, privacy/SLA, MCP solution, benchmark and MCP guide have passed targeted responsive/link/accessibility checks.
- Legal-entity identity is a P0 blocker awaiting Founder confirmation.
- Privacy/DPA/SLA legal approval, repeatable independent MCP benchmark evidence, full-site keyboard/screen-reader/performance QA and production smoke test remain release gates.

**VERAN may prepare and review content on a branch. Do not merge or publish to production until the P0 legal-entity blocker and release gates in issue #88 are cleared.**
