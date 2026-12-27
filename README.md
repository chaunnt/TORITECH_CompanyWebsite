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

- Release PR: [#87](https://github.com/chaunnt/TORITECH_CompanyWebsite/pull/87) — open, not merged.
- Latest build-check #108 passed with no blocking errors or whole-site generated-output drift warnings.
- Production deployment has not been performed from this branch.
- Legal-entity details currently shown in the About/Profile pages are under verification. Do not copy or treat the tax code, registered address or representative as confirmed until matched against the current GCN ĐKDN/official registry record.
- Privacy/DPA/SLA legal approval, repeatable independent MCP benchmark evidence, full-site accessibility/performance QA and production smoke testing remain release gates.

For routine editorial publishing, follow the [VERAN handoff guide](.github/skills/content-strategy/15-veran-content-publishing-handoff.md) and issue #88.
