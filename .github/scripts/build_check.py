# -*- coding: utf-8 -*-
"""Kiểm tra PR website sau khi chạy tools/build.py (dùng trong .github/workflows/build-check.yml).

Lỗi (job đỏ):
  1. File trong PR khác với bản build.py sinh ra  -> PR chưa chạy build hoặc sửa tay phần do script làm.
  2. Trang du-an/*.html trong PR thiếu marker <!-- toritech:meta|top|foot --> (trừ redirect noindex có canonical/refresh).
  3. Dòng .html PR thêm/sửa có từ cấm ("phạt nguội", "Xuất MP4", "showcase" ngoài thư mục showcase/).
Cảnh báo (không chặn):
  - projects.json đổi nhưng trang danh sách / llms.txt / sitemap.xml chưa được commit theo build.
  - Số file ngoài PR mà build thay đổi (lệch tools/ và HTML trên main – việc riêng).
"""
import os
import re
import subprocess
import sys

BASE = os.environ.get("BASE_REF", "main")


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True, check=True).stdout


pr_files = [f for f in git("diff", "--name-only", "--diff-filter=AMR", f"origin/{BASE}...HEAD").split("\n") if f]
built = set(f for f in git("diff", "--name-only").split("\n") if f)
built |= set(f for f in git("ls-files", "--others", "--exclude-standard").split("\n") if f)
BIN = (".jpg", ".jpeg", ".png", ".webp", ".gif", ".svg", ".ico")

errors, warns = [], []

# E-E-A-T / crawl hygiene: inspect tracked sources and generated pages for insecure URL references.
# W3C/Sitemap namespace identifiers are URIs, not fetched resources; localhost is dev-only.
SAFE_HTTP_LITERALS = (
    "http://www.w3.org/2000/svg",
    "http://www.sitemaps.org/schemas/sitemap/0.9",
    "http://www.google.com/schemas/sitemap-image/1.1",
)
for path in git("ls-files").splitlines():
    if path == ".github/scripts/build_check.py" or "/vendor/" in path or path.endswith(".min.js") or os.path.splitext(path)[1].lower() not in {".html", ".htm", ".css", ".js", ".mjs", ".md", ".json", ".xml", ".txt", ".py"}:
        continue
    try:
        with open(path, encoding="utf-8") as fh:
            for line_no, line in enumerate(fh, 1):
                candidate = line
                for safe in SAFE_HTTP_LITERALS:
                    candidate = candidate.replace(safe, "")
                if path == "README.md":
                    candidate = candidate.replace("http://localhost:8000", "")
                if "http://" in candidate:
                    errors.append(f"{path}:{line_no}: insecure HTTP reference: {candidate.strip()[:240]}. Replace external links/resources with HTTPS.")
    except (OSError, UnicodeError):
        continue

# Full-site metadata hygiene: every indexable HTML page needs a unique HTTPS canonical.
html_paths = [p for p in git("ls-files").splitlines() if p.lower().endswith((".html", ".htm"))]
canonical_owners = {}
metadata_pages = 0
redirect_stubs = 0
for path in html_paths:
    try:
        with open(path, encoding="utf-8") as fh:
            html = fh.read()
    except (OSError, UnicodeError):
        continue

    robots_tags = re.findall(r"<meta\\b[^>]*>", html, re.I)
    noindex = any(
        re.search(r"\\bname=[\\\"]robots[\\\"]", tag, re.I)
        and re.search(r"\\bcontent=[\\\"][^\\\"]*noindex", tag, re.I)
        for tag in robots_tags
    )
    is_redirect_stub = noindex and re.search(r"<meta\\b[^>]*http-equiv=[\\\"]refresh[\\\"]", html, re.I) and "location.replace(" in html
    if is_redirect_stub:
        redirect_stubs += 1
        continue

    metadata_pages += 1
    titles = re.findall(r"<title\\b[^>]*>(.*?)</title>", html, re.I | re.S)
    descriptions = re.findall(r"<meta\\b(?=[^>]*\\bname=[\\\"]description[\\\"])[^>]*\\bcontent=[\\\"]([^\\\"]*)", html, re.I)
    canonicals = re.findall(r"<link\\b(?=[^>]*\\brel=[\\\"]canonical[\\\"])[^>]*\\bhref=[\\\"]([^\\\"]*)", html, re.I)
    og_urls = re.findall(r"<meta\\b(?=[^>]*\\bproperty=[\\\"]og:url[\\\"])[^>]*\\bcontent=[\\\"]([^\\\"]*)", html, re.I)

    if len(titles) != 1 or not re.sub(r"<[^>]+>", "", titles[0]).strip():
        errors.append(f"`{path}`: cần đúng một thẻ <title> có nội dung.")
    if len(descriptions) != 1 or not descriptions[0].strip():
        errors.append(f"`{path}`: cần đúng một meta description có nội dung.")
    if len(canonicals) != 1 or not canonicals[0].strip():
        errors.append(f"`{path}`: cần đúng một canonical URL.")
        continue

    canonical = canonicals[0].strip()
    if not re.match(r"^https://toritech\\.vn(?:/|$)", canonical, re.I):
        errors.append(f"`{path}`: canonical phải là URL HTTPS chính thức của toritech.vn, hiện là {canonical}.")
    if canonical in canonical_owners:
        errors.append(f"`{path}`: canonical trùng với `{canonical_owners[canonical]}` ({canonical}).")
    else:
        canonical_owners[canonical] = path
    if og_urls and og_urls[0].strip() != canonical:
        warns.append(f"`{path}`: og:url khác canonical ({og_urls[0].strip()} != {canonical}).")
    if descriptions and descriptions[0].strip() and len(descriptions[0].strip()) > 220:
        warns.append(f"`{path}`: meta description dài {len(descriptions[0].strip())} ký tự; cân nhắc rút gọn, không nhồi từ khóa.")

not_built = [f for f in pr_files if f in built and not f.lower().endswith(BIN)]
for f in not_built:
    errors.append(f"`{f}`: khác với kết quả `python3 tools/build.py` – PR chưa chạy build hoặc sửa tay phần do script sinh.")

for f in pr_files:
    if not f.endswith(".html"):
        continue
    try:
        html = git("show", f"HEAD:{f}")
    except subprocess.CalledProcessError:
        continue
    if f.startswith("du-an/"):
        # Legacy noindex redirect stubs intentionally contain no generated page sections.
        is_redirect_stub = (
            'name="robots" content="noindex"' in html
            and 'http-equiv="refresh"' in html
            and "location.replace(" in html
        )
        if not is_redirect_stub:
            miss = [k for k in ("meta", "top", "foot") if f"<!-- toritech:{k} -->" not in html]
            if miss:
                errors.append(f"`{f}`: thiếu marker toritech:{', toritech:'.join(miss)} (không xoá/viết tay phần do build chèn).")
    added = "\n".join(l[1:] for l in git("diff", "-U0", f"origin/{BASE}...HEAD", "--", f).split("\n")
                      if l.startswith("+") and not l.startswith("+++"))
    text = re.sub(r"<[^>]+>", " ", added)  # chỉ xét dòng PR thêm/sửa, không chặn lỗi cũ của trang khác
    for word in ("phạt nguội", "Phạt nguội", "Xuất MP4"):
        if word in text:
            errors.append(f"`{f}`: có từ cấm \"{word}\".")
    if not f.startswith("showcase/") and re.search(r"\bshowcase\b", text, re.I):
        errors.append(f"`{f}`: có chữ \"showcase\" trong nội dung.")

if "tools/projects.json" in pr_files:
    listing = [f for f in built if (f in ("du-an.html", "llms.txt", "sitemap.xml") or re.fullmatch(r"du-an-[a-z-]+\.html", f)) and f not in pr_files]
    if listing:
        warns.append("`tools/projects.json` đổi nhưng chưa commit bản build của: " + ", ".join(f"`{f}`" for f in sorted(listing))
                     + ". Kiểm tra diff (có thể lẫn phần lệch build toàn site) rồi commit phần thuộc PR.")

others = sorted(f for f in built if f not in pr_files)
if others:
    warns.append(f"Build thay đổi thêm {len(others)} file ngoài PR (lệch giữa tools/ và HTML trên main – việc riêng, không chặn PR).")

out = ["## Kiểm tra build website", "", f"- Metadata audit: {metadata_pages} trang indexable, {redirect_stubs} redirect noindex đã loại khỏi kiểm tra canonical."]
out += ["### Lỗi", *[f"- {e}" for e in errors], ""] if errors else ["Không có lỗi chặn.", ""]
if warns:
    out += ["### Cảnh báo", *[f"- {w}" for w in warns], ""]
out += ["Agent/người không chạy được Python: tải artifact `build-output` (patch của các file trong PR sau khi build) "
        "hoặc nhờ người có Python chạy `python3 tools/build.py` rồi commit các file thuộc PR. "
        "Xem `.github/skills/toritech-build-script-them-du-an-artifact-va-deploy.md`."]
report = "\n".join(out)
print(report)
summary = os.environ.get("GITHUB_STEP_SUMMARY")
if summary:
    with open(summary, "a", encoding="utf-8") as fh:
        fh.write(report + "\n")
with open("build-pr-files.txt", "w", encoding="utf-8") as fh:
    fh.write("\n".join(f for f in pr_files if f in built))
sys.exit(1 if errors else 0)
