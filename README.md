# TORITECH Company Website

Website tĩnh đa trang của thương hiệu **TORITECH**, tập trung vào kết nối AI với phần mềm, dữ liệu và quy trình; các năng lực ứng dụng gồm AI Vision/VMS, TTDK và TAMOVE.

- Website: https://toritech.vn/
- GitHub Pages preview: https://chaunnt.github.io/TORITECH_CompanyWebsite/
- Content strategy and publishing rules: `.github/skills/`
- VERAN publishing handoff: `.github/skills/content-strategy/15-veran-content-publishing-handoff.md`
- Release plan and acceptance criteria: `.github/skills/content-strategy/14-website-release-execution-plan.md`
- Release tracker: [Issue #88](https://github.com/chaunnt/TORITECH_CompanyWebsite/issues/88)

## Site structure

- `index.html`: homepage and latest published items.
- `du-an/`: canonical project, model and article pages.
- `du-an-*.html`: category/listing pages.
- `showcase/`: legacy routes that redirect to canonical `du-an/` pages; do not publish new content here.
- Legal and trust pages: terms, personal-data policy, AI/MCP privacy policy, DPA, SLA, public-service disclaimer, payment/refund and cookie policy.

The current project catalogue uses the category keys `vision`, `booking`, `mcp` and `game`. The information architecture is being reviewed; do not add new category keys without approval.

## Content sources

| Source | Purpose |
|---|---|
| `tools/projects.json` | Project/article catalogue, category, artefact type, description and publication date |
| `tools/add_work.py` | Adds a project page and records its publication date |
| `tools/tin_moi.py` | Generates the homepage's six newest dated items |
| `tools/build.py` | Generates HTML pages, metadata, shared header/footer, thumbnails and listings |
| `tools/legal.py` | Legal and policy page content |
| `tools/site_config.py` | Shared site configuration |

## Local build and preview

Python 3.12 and Pillow are used in CI.

```bash
python3 -m pip install pillow
python3 tools/build.py
python3 .github/scripts/build_check.py
python3 -m http.server 8000
```

Open http://localhost:8000 to preview the site.

**Important:** `tools/build.py` regenerates HTML and may overwrite manual HTML edits. Update the source generator or catalogue first, then rebuild and commit the generated output in the same PR. Do not commit a source-only change that leaves generated pages stale.

## Deployment

- `.github/workflows/build-check.yml` validates generated output and project-page markers on pull requests.
- `.github/workflows/pages.yml` publishes the static site from `main`; it does not run the build for you.
- Merge to `main` is the deployment trigger. Do not assume a feature/release branch is live.

## Release status

- Release PR [#87](https://github.com/chaunnt/TORITECH_CompanyWebsite/pull/87) is merged.
- Generated HTML was synchronized from `tools/build.py` in commit [`7c011e6`](https://github.com/chaunnt/TORITECH_CompanyWebsite/commit/7c011e68736937a31e751a4271f0e83164e4f564).
- GitHub Pages deployment run [#93](https://github.com/chaunnt/TORITECH_CompanyWebsite/actions/runs/52193851560) completed successfully for that commit.
- The Pages workflow deploys automatically on pushes to `main`. It runs `tools/tin_moi.py` before publishing; the full `tools/build.py` generation and parity check are performed before merge by the build-check workflow. Keep generated outputs committed with their source changes.
- The legal entity is confirmed as **CÔNG TY TNHH TORITECH**, MST **0317545179**; see `.github/skills/content-strategy/15-legal-entity-verification.md`.
- Privacy/DPA/SLA legal review and the full-site content, SEO, accessibility and handoff audit remain tracked in [Issue #88](https://github.com/chaunnt/TORITECH_CompanyWebsite/issues/88).
- The MCP benchmark method and page are published. Repeatable run logs are not yet available, so no performance guarantee or benchmark result should be claimed. This evidence collection is a follow-up, not a production deployment blocker.

For routine editorial publishing, follow the [VERAN handoff guide](.github/skills/content-strategy/15-veran-content-publishing-handoff.md) and issue #88.
