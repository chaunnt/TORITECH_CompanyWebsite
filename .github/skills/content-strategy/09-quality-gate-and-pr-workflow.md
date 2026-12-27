# 09 — Quality Gate, Approval & PR Workflow

## 1. Roles

**AUREN (ChatGPT)**
- Owns repository and website audits, baseline/final scorecards, content strategy, page taxonomy, URL/content architecture, SEO/GEO/AIO and editorial planning.
- Prepares approved article briefs and the editorial backlog.
- Reviews Claude's article drafts for evidence, factual accuracy, legal/privacy context, brand voice, SEO intent and internal links.
- Handles technical/site changes, metadata, navigation, structured data, build coordination and PR preparation.
- Reports unavailable checks and unresolved Founder inputs.

**Claude**
- Writing specialist only. Receives an approved brief and researches/writes/revises the requested article body.
- Does not independently audit the website, set strategy, choose page architecture/URLs, modify site templates/navigation/technical metadata, change sitemap/robots/llms.txt, run deployment, open/merge PRs or publish.
- Flags missing evidence or unclear claims to AUREN instead of inventing details.

**Founder**
- Approves strategic changes, sensitive claims, new public pages, URL changes and final PR merge.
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

## 8. Security-claim review boundary
For any security/privacy statement about AI or MCP, identify the component owner and evidence:
- TORITECH-controlled MCP components and the exact deployment scope.
- Customer-side configuration and responsibilities.
- Third-party AI/model-provider processing and its own terms/settings.

A TORITECH statement must not be worded as a guarantee about third-party model-provider storage, retention, training or internal security controls. Block publication of blanket claims unless architecture and operational evidence support the exact scope.

## 9. Review and merge

- AUREN prepares the implementation and opens the PR for Founder review.
- Claude supplies article drafts only; AUREN integrates approved copy into the site and handles review comments/technical fixes.
- Claude must not independently open PRs, push code, merge, deploy or publish.
- Founder approval is required before merge.
- After merge, verify the deployed URL, sitemap, canonical, links and page rendering where tools permit.
