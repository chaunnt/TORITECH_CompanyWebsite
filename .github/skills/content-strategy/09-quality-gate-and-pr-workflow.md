# 09 — Quality Gate, Approval & PR Workflow

## 1. Roles

**Claude**
- Reads all shared skills and this strategy package.
- Audits the current page, source files and evidence.
- Prepares briefs and issues.
- Researches, drafts and implements approved changes.
- Runs available checks and reports unavailable checks.
- Opens a PR and supplies baseline/final scorecards where required.
- Does not merge or publish.

**Founder**
- Approves strategy changes, claims requiring internal confirmation, new public pages, URL changes, sensitive examples, status labels and PR merge.
- Reviews the final diff and evidence.
- Merges only after release gates pass.

## 2. Mandatory pre-work

Before editing any public page:
1. Read `.github/skills/README.md` and every skill it lists.
2. Read this strategy package.
3. Read the complete target page and related pages.
4. Inspect the source of generated pages and the build workflow.
5. Check sitemap, canonical, redirects, llms.txt and internal links.
6. Review the page's current status and supporting evidence.
7. Check for confidential or prohibited content.
8. Search for existing pages targeting the same intent.

## 3. Issue brief

Every material page change must have a GitHub Issue with:
- Business reason and audience.
- Existing URL and current purpose.
- Proposed primary intent and pillar.
- Baseline scorecard.
- Current claims and evidence inventory.
- Proposed H1/title/meta.
- Content outline and link graph.
- Risks, dependencies and open Founder questions.
- Acceptance criteria and tests.

Do not start implementation before baseline and plan are recorded, consistent with the existing Content Quality Gate.

## 4. PR scope

- One PR should cover one coherent page or a small related set.
- Do not mix a content strategy change with unrelated generated HTML or build refactoring.
- Do not run a full-site build and commit unrelated generated files while `tools/` and generated HTML are known to be out of sync.
- Follow the existing build skill. If Claude cannot run Python, do not edit script-generated markers or generated hub/sitemap/llms files manually.
- Never include secrets, credentials, personal data, private customer records or skipped internal artifacts.

## 5. Required PR description

Include:
- Summary and reason.
- Files changed.
- Page URLs affected.
- Baseline and final scorecards.
- Source/evidence references and access dates.
- Claims added, changed or removed.
- Status labels and Founder inputs required.
- SEO metadata, canonical, schema and internal-link changes.
- Tests actually run.
- Checks not run and why.
- Build workflow result.
- Risks and follow-up issues.

## 6. Existing 90/100 quality gate

Use the exact existing seven-dimension Content Quality Gate. Every new or materially revised public page must score at least 90/100 and have no critical failure. Do not replace or dilute the existing rubric with a second score.

A scorecard must say what was actually inspected. Mark live crawl, Lighthouse, structured data validation, mobile rendering, link crawl and indexing as “Not verified” if not performed.

## 7. Critical failures

Block release for:
- Fabricated or unsupported claims, metrics, customer/partner names or certifications.
- Unclear production/demo/proposal status.
- Sensitive data, secrets or confidential documents.
- Incorrect legal statements or missing relevant legal/privacy section.
- Unsupported security, automation, uptime or cost guarantees.
- Duplicate/cannibalizing pages without a documented purpose.
- Broken canonical, redirect, sitemap or essential internal links.
- Unauthorized URL changes.
- Tables or horizontal-scroll content on public solution/project pages contrary to current owner rules.
- Missing baseline/final scorecards where required.
- Build/workflow failure.

## 8. Review and merge

- Claude opens the PR and requests Founder review.
- Claude may address review comments and push follow-up commits.
- Claude must not merge, push directly to main, deploy or publish as part of this strategy workflow.
- Founder approval is required before merge.
- After merge, verify the deployed URL, sitemap, canonical, links and page rendering where tools permit.
