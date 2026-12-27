# -*- coding: utf-8 -*-
"""Sinh toàn bộ site tĩnh TORITECH (HTML5) ra thư mục gốc repo.
Chạy: python3 tools/build.py
"""
import json
import os
import sys
from html import escape

sys.path.insert(0, os.path.dirname(__file__))
from site_config import SITE_URL, COMPANY, EFFECTIVE, VERSION  # noqa: E402
import legal  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CO = COMPANY


def email_or(v, label="Đang cập nhật"):
    return f'<a href="mailto:{v}">{v}</a>' if v else f"<span>{label}</span>"


# ---------------------------------------------------------------- icons
I = {
    "eye": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>',
    "cal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18M8 14h2M14 14h2M8 18h2"/></svg>',
    "ai": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="7" width="10" height="10" rx="2"/><path d="M10 1v3M14 1v3M10 20v3M14 20v3M20 10h3M20 14h3M1 10h3M1 14h3"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="M9 12l2 2 4-4"/></svg>',
    "share": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>',
    "print": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9V2h12v7M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect x="6" y="14" width="12" height="8"/></svg>',
    "video": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="14" height="14" rx="2"/><path d="M22 8l-6 4 6 4V8z"/></svg>',
    "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h8M8 9h2"/></svg>',
    "arrow": "→",
}
LOGO = ('<svg viewBox="0 0 40 40" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#22d3ee"/><stop offset="1" stop-color="#14b8a6"/></linearGradient></defs>'
        '<path d="M20 3l15 8.5v17L20 37 5 28.5v-17z" fill="url(#lg)"/><path d="M20 3l15 8.5L20 20 5 11.5z" fill="#a5f3fc" opacity=".55"/>'
        '<path d="M13 15h14M20 15v13" stroke="#062029" stroke-width="3.2" stroke-linecap="round"/></svg>')


def tools_bar(video=None, video_name=None, share_url=None, title=None, print_btn=True):
    out = ['<div class="toolbar no-print-inner">']
    attr = f' data-share-url="{share_url}"' if share_url else ""
    attr += f' data-share-title="{escape(title)}"' if title else ""
    out.append(f'<button class="tool" type="button" data-share{attr}>{I["share"]}Chia sẻ</button>')
    if print_btn:
        out.append(f'<button class="tool" type="button" data-print>{I["print"]}In / PDF</button>')
    # Không tạo nút "Xuất MP4" (chủ sở hữu 20/12/2026); tham số video giữ lại để các lời gọi cũ không lỗi.
    out.append("</div>")
    return "".join(out)


# ---------------------------------------------------------------- navigation
# Hạng mục: mọi dự án phải thuộc 1 hạng mục. page = trang hạng mục; solution = trang giải pháp (nếu có)
CATS = {
    "vision": {"name": "AI Vision & VMS", "cls": "v", "page": "du-an-ai-vision-vms.html", "solution": "ai-vision-vms.html",
               "lead": "Giám sát bằng camera AI, quản lý video tập trung (VMS) và dữ liệu đăng kiểm, giao thông đô thị."},
    "booking": {"name": "Đặt lịch & Điều phối", "cls": "b", "page": "du-an-dat-lich.html", "solution": "dat-lich.html",
                "lead": "Đặt lịch hẹn quy mô lớn, điều phối dịch vụ, kiểm định, thanh toán và danh bạ cơ sở dịch vụ."},
    "mcp": {"name": "MCP & AI Agent", "cls": "m", "page": "du-an-mcp-ai-agent.html", "solution": "ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html",
            "lead": "Kết nối trợ lý AI với phần mềm và dữ liệu: dịch vụ công, văn thư, vận hành doanh nghiệp, theo quyền được cấp (MCP)."},
    "game": {"name": "Game & Giải trí", "cls": "g", "page": "du-an-game-giai-tri.html", "solution": None,
             "lead": "Game và ứng dụng giải trí chạy trực tiếp trên trình duyệt do TORITECH phát triển."},
             # Muốn ẩn một hạng mục khỏi tìm kiếm: thêm "noindex": True (noindex, bỏ khỏi menu, sitemap, llms.txt). Game giữ hiển thị theo chủ sở hữu 12/12/2026.
}

NAV = [
    ("Giải pháp AI", [
        ("ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html", "AI Integration & MCP", "Kết nối AI với phần mềm, dữ liệu và hệ thống"),
        ("du-an-mcp-ai-agent.html", "AI Agent & Workflow", "Tự động hoá tác vụ, quy trình có kiểm soát"),
        ("trust-center.html", "AI Architecture & Governance", "Kiến trúc, bảo mật và quản trị AI"),
    ]),
    ("Năng lực liền kề", [
        ("ai-vision-vms.html", "AI Camera Vision & VMS", "Thị giác máy tính, giám sát tập trung"),
        ("dat-lich.html", "Booking & Orchestration", "Đặt lịch, điều phối và giao dịch đa kênh"),
    ]),
    ("Thị trường & Dự án", [("du-an.html", "Tất cả dự án & mô hình", "Theo lĩnh vực và trạng thái")] + [(c["page"], c["name"], c["lead"].split(":")[0].split(",")[0]) for c in CATS.values() if not c.get("noindex")]),
    ("Tài liệu", [
        ("toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html", "Hướng dẫn TORITECH MCP", "Hướng dẫn kỹ thuật và danh mục module"),
        ("tai-lieu.html", "Tài liệu kỹ thuật", "Kiến trúc, API và tài liệu tích hợp"),
        ("ho-so-nang-luc.html", "Hồ sơ năng lực", "Thông tin phục vụ thẩm định"),
    ]),
    ("trust-center.html", "Trust Center"),
    ("ve-chung-toi.html", "Về TORITECH"),
]
LEGAL_LINKS = [
    ("dieu-khoan-su-dung.html", "Điều khoản sử dụng"),
    ("chinh-sach-bao-ve-du-lieu-ca-nhan.html", "Chính sách bảo vệ dữ liệu cá nhân"),
    ("chinh-sach-bao-mat-ai-mcp.html", "Chính sách bảo mật AI & MCP"),
    ("mien-tru-trach-nhiem-dich-vu-cong.html", "Miễn trừ trách nhiệm dữ liệu dịch vụ công"),
    ("thoa-thuan-xu-ly-du-lieu-dpa.html", "Thỏa thuận xử lý dữ liệu (DPA)"),
    ("cam-ket-chat-luong-sla.html", "Cam kết chất lượng dịch vụ (SLA)"),
    ("chinh-sach-thanh-toan-hoan-huy.html", "Chính sách thanh toán & hoàn huỷ"),
    ("chinh-sach-cookie.html", "Chính sách Cookie"),
]

LEGAL_GROUPS = [
    ("Quyền riêng tư & dữ liệu", [
        ("chinh-sach-bao-ve-du-lieu-ca-nhan.html", "Bảo vệ dữ liệu cá nhân"),
        ("chinh-sach-cookie.html", "Cookie"),
    ]),
    ("Bảo mật & quản trị AI", [
        ("chinh-sach-bao-mat-ai-mcp.html", "Bảo mật AI & MCP"),
        ("mien-tru-trach-nhiem-dich-vu-cong.html", "Dữ liệu dịch vụ công"),
        ("trust-center.html", "Trust Center"),
    ]),
    ("Điều khoản & chất lượng dịch vụ", [
        ("dieu-khoan-su-dung.html", "Điều khoản sử dụng"),
        ("thoa-thuan-xu-ly-du-lieu-dpa.html", "Thỏa thuận xử lý dữ liệu (DPA)"),
        ("cam-ket-chat-luong-sla.html", "Mức dịch vụ & hỗ trợ (SLA)"),
        ("chinh-sach-thanh-toan-hoan-huy.html", "Thanh toán, hoàn huỷ & gia hạn"),
    ]),
]


def legal_nav(exclude=None):
    groups = []
    for heading, links in LEGAL_GROUPS:
        items = "".join(f'<li><a href="{href}">{label}</a></li>' for href, label in links if href != exclude)
        if items:
            groups.append(f'<div class="legal-nav-group"><b>{heading}</b><ul>{items}</ul></div>')
    return "".join(groups)


def header(active):
    items = []
    for it in NAV:
        if isinstance(it[1], list):
            subs = "".join(f'<a href="{h}"><b>{t}</b><span>{d}</span></a>' for h, t, d in it[1])
            cur = any(active == h for h, _, _ in it[1])
            items.append(f'<li class="has-sub"><button type="button" aria-expanded="false"{" aria-current=page" if cur else ""}>{it[0]} ▾</button><div class="sub">{subs}</div></li>')
        else:
            cur = ' aria-current="page"' if active == it[0] else ""
            items.append(f'<li><a href="{it[0]}"{cur}>{it[1]}</a></li>')
    return f'''<a class="skip" href="#main">Bỏ qua điều hướng</a>
<header class="site-header"><div class="wrap hdr">
<a class="brand" href="./" aria-label="TORITECH – Trang chủ">{LOGO}<span>TORITECH<small>ENTERPRISE AI INTEGRATION &amp; AUTOMATION</small></span></a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav">☰</button>
<nav class="site-nav" id="nav" aria-label="Điều hướng chính"><ul>{"".join(items)}</ul>
<a class="btn btn-primary btn-sm nav-cta" href="lien-he.html">Liên hệ tư vấn</a></nav>
</div></header>'''


def footer():
    legal_li = legal_nav()
    return f'''<footer class="site-footer"><div class="wrap">
<div class="foot">
 <div class="entity"><a class="brand" href="./">{LOGO}<span>TORITECH</span></a><br>
  <p><b>{CO["legal_name"]}</b></p>
  <p>MST: {CO["tax_id"]} · cấp ngày {CO["tax_date"]}</p>
  <p>Người đại diện theo pháp luật: {CO["rep"]}</p>
  <p>Trụ sở: {CO["address"]}</p>
  <p>Hotline: <a href="tel:{CO["hotline_tel"]}">{CO["hotline"]}</a> · Zalo: <a href="https://zalo.me/{CO["zalo"]}" rel="noopener">{CO["hotline"]}</a></p>
  <p>Hỗ trợ kỹ thuật: {email_or(CO["email_support"])}</p>
  <p>Báo cáo bảo mật: {email_or(CO["email_security"], "qua hotline / trang Trust Center")}</p>
 </div>
 <div><h4>Giải pháp AI</h4><ul>
  <li><a href="ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html">AI Integration &amp; MCP</a></li>
  <li><a href="du-an-mcp-ai-agent.html">AI Agent &amp; Workflow</a></li>
  <li><a href="trust-center.html">Kiến trúc, bảo mật &amp; quản trị AI</a></li>
  <li><a href="du-an.html">Dự án &amp; mô hình ứng dụng</a></li></ul>
  <h4>Năng lực liền kề</h4><ul>
  <li><a href="ai-vision-vms.html">AI Camera Vision &amp; VMS</a></li>
  <li><a href="dat-lich.html">Booking &amp; Orchestration</a></li></ul></div>
 <div><h4>Tài nguyên</h4><ul>
  <li><a href="{trang_mcp.PATH}">Cài đặt TORITECH MCP</a></li><li><a href="tai-lieu.html#api">Tài liệu API / MCP</a></li><li><a href="tai-lieu.html#kien-truc">Kiến trúc hệ thống</a></li>
  <li><a href="tai-lieu.html#trang-thai">Trạng thái dịch vụ</a></li><li><a href="tai-lieu.html#faq">Câu hỏi thường gặp</a></li>
  <li><a href="ho-so-nang-luc.html">Hồ sơ năng lực</a></li><li><a href="trust-center.html">Trust Center</a></li></ul></div>
 <div><h4>Pháp lý &amp; Chính sách</h4>{legal_li}</div>
</div>
<div class="legal-strip"><span>© <span data-year>2026</span> {CO["legal_name"]}. Bảo lưu mọi quyền.</span>
<nav aria-label="Pháp lý"><a href="dieu-khoan-su-dung.html">Điều khoản</a><a href="chinh-sach-bao-ve-du-lieu-ca-nhan.html">Bảo vệ dữ liệu cá nhân</a><a href="chinh-sach-cookie.html">Cookie</a><button type="button" class="tool" style="padding:2px 10px;font-size:.78rem" data-cookie-reset>Tuỳ chọn cookie</button><a href="llms.txt">llms.txt</a></nav></div>
</div></footer>'''


OVERLAYS = '''<div class="overlay" id="share-sheet" hidden><div class="sheet-panel" role="dialog" aria-modal="true" aria-labelledby="sh-t" tabindex="-1">
<h3 id="sh-t">Chia sẻ trang này <button class="x" type="button" data-close aria-label="Đóng">×</button></h3>
<div class="nets">
<a data-net="facebook" href="#" rel="noopener"><i style="background:#1877f2">f</i>Facebook</a>
<button type="button" data-zalo><i style="background:#0068ff">Z</i>Zalo</button>
<a data-net="linkedin" href="#" rel="noopener"><i style="background:#0a66c2">in</i>LinkedIn</a>
<a data-net="x" href="#" rel="noopener"><i style="background:#0f1419">X</i>X / Twitter</a>
<a data-net="telegram" href="#" rel="noopener"><i style="background:#229ed9">✈</i>Telegram</a>
<a data-net="email" href="#"><i style="background:#475569">@</i>Email</a>
<button type="button" data-copy><i style="background:#0e7490">⧉</i>Sao chép</button>
<button type="button" data-share-native hidden><i style="background:#14b8a6">↗</i>Khác…</button>
</div>
<div class="copyrow"><input id="share-url" readonly aria-label="Liên kết"><button class="btn btn-dark btn-sm" type="button" data-copy>Sao chép</button></div>
</div></div>
<div id="cookie-banner" hidden role="region" aria-label="Thông báo cookie"><p>Website chỉ dùng cookie/bộ nhớ trình duyệt <b>thiết yếu</b> (ghi nhớ lựa chọn này). Chúng tôi không cài mã theo dõi quảng cáo. <a href="chinh-sach-cookie.html">Tìm hiểu thêm</a></p>
<div class="actions"><button class="btn btn-ghost btn-sm" type="button" data-cookie="essential">Chỉ thiết yếu</button><button class="btn btn-primary btn-sm" type="button" data-cookie="all">Đồng ý</button></div></div>'''


def org_jsonld():
    return {
        "@context": "https://schema.org", "@type": "Organization", "name": CO["short"], "legalName": CO["legal_name"],
        "url": SITE_URL, "logo": SITE_URL + "assets/img/logo.svg", "taxID": CO["tax_id"], "telephone": CO["hotline_tel"],
        "address": {"@type": "PostalAddress", "streetAddress": "139/21/2A Thạnh Lộc 27, Khu phố 3C, Phường An Phú Đông", "addressLocality": "Thành phố Hồ Chí Minh", "addressCountry": "VN"},
        "founder": {"@type": "Person", "name": CO["rep"]},
        "email": CO["email_support"],
        "contactPoint": [{"@type": "ContactPoint", "contactType": "customer support", "telephone": CO["hotline_tel"], "email": CO["email_support"], "availableLanguage": ["vi"], "areaServed": "VN"}],
    }


def layout(path, title, desc, body, active=None, jsonld=None, scenes=True, dark_hero=True, og_image=None, noindex=False, canonical=True):
    og = og_image or SITE_URL + "assets/img/og.png"
    url = SITE_URL + ("" if path == "index.html" else path)
    ld = [org_jsonld()] + (jsonld or [])
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    full_title = title if path == "index.html" else f"{title} | TORITECH"
    scripts = ""  # Không nạp scenes.js: bỏ JavaScript animation hiển thị dữ liệu (chủ sở hữu 20/12/2026)
    cfg = json.dumps({"email": CO["email_support"], "zalo": CO["zalo"]})
    return f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full_title)}</title>
<meta name="description" content="{escape(desc)}">
{f'<link rel="canonical" href="{url}">' if canonical else ''}{'<meta name="robots" content="noindex, follow">' if noindex else ''}
<meta name="theme-color" content="#0b1426">
<meta property="og:type" content="website"><meta property="og:site_name" content="TORITECH">
<meta property="og:title" content="{escape(full_title)}"><meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="vi_VN">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{escape(full_title)}"><meta name="twitter:description" content="{escape(desc)}"><meta name="twitter:image" content="{og}">
<link rel="icon" href="assets/img/logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css">
{ld_html}
<script>window.TORI_CFG={cfg};</script>
</head>
<body>
{header(active or path)}
<main id="main">
{body}
</main>
{footer()}
{OVERLAYS}
{scripts}
<script src="assets/js/site.js" defer></script>
</body>
</html>
'''


def page_hero(crumb, eyebrow, h1, lead, extra="", video=None, title=None):
    return f'''<section class="dark page-hero"><div class="wrap">
<div class="crumbs"><a href="./">Trang chủ</a> / {crumb}</div>
<span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p class="lead">{lead}</p>{extra}
{tools_bar(video=video, title=title or h1)}
</div></section>'''


def scene_block(key, anchor, title, problem, solution, bullets=None, flip=False, page="./", auto=False):
    bl = "".join(f"<li>{b}</li>" for b in (bullets or []))
    bl = f'<ul class="check" style="margin-bottom:16px">{bl}</ul>' if bl else ""
    # Bản tĩnh (20/12/2026): không dùng canvas/JavaScript animation; Vấn đề và Giải pháp luôn hiển thị trong HTML để người và LLM đọc được.
    return f'''<article class="scene scene-static" id="{anchor}">
<div class="scene-copy"><h3>{title}</h3>
<div class="ps"><div class="p"><b>Vấn đề</b>{problem}</div><div class="s"><b>Giải pháp TORITECH</b>{solution}</div></div>
{bl}
</div></article>'''


def cta_band(h="Sẵn sàng đánh giá giải pháp cho đơn vị của bạn?", p="Đặt lịch demo 30 phút với kỹ sư giải pháp, hoặc nhận hồ sơ năng lực và tiêu chuẩn kỹ thuật để thẩm định."):
    return f'''<section><div class="wrap"><div class="band reveal"><div><h2>{h}</h2><p>{p}</p></div>
<div class="actions"><a class="btn btn-dark" href="lien-he.html?topic=demo">Đặt lịch Demo</a><a class="btn btn-ghost" style="color:#fff;border-color:rgba(255,255,255,.5)" href="ho-so-nang-luc.html">Hồ sơ năng lực</a></div></div></div></section>'''


# ---------------------------------------------------------------- dự án (tools/projects.json)
import du_an  # noqa: E402
import tin_moi  # noqa: E402
import trang_mcp  # noqa: E402

with open(os.path.join(os.path.dirname(__file__), "projects.json"), encoding="utf-8") as _f:
    _PRJ = json.load(_f)
WORKS = _PRJ["works"]   # trang dự án HTML trong du-an/
DOCS = []  # công văn/đề xuất là tài liệu cơ mật: KHÔNG đăng lên website (chủ sở hữu 20/11/2026)
for _x in WORKS + DOCS:
    if _x.get("cat") not in CATS:
        raise SystemExit(f'projects.json: "{_x.get("title")}" thiếu hạng mục hợp lệ (cat ∈ {list(CATS)})')
MAIN_CATS = {k: c for k, c in CATS.items() if not c.get("noindex")}  # hạng mục thuộc trục giải pháp, được lập chỉ mục
PUBLIC = [w for w in WORKS if w["cat"] in MAIN_CATS]  # dự án đưa vào trang chủ, hồ sơ năng lực, sitemap, llms.txt


def work_card(w):
    c = CATS[w["cat"]]
    return f'''<article class="work reveal" data-cat="{w["cat"]}">
<a class="thumb" href="{w["href"]}"><span class="tag {c["cls"]}">{c["name"]}</span><img src="{du_an.thumb_rel(w)}" alt="Ảnh trang {escape(w["title"])}" loading="lazy" decoding="async" width="640" height="336"></a>
<div class="body"><span class="tag d" style="align-self:flex-start">{w["kind"]}</span><h3><a href="{w["href"]}">{w["title"]}</a></h3><p>{w["desc"]}</p>
<div class="meta"><a class="btn btn-dark btn-sm" href="{w["href"]}">Xem dự án →</a>
<button class="tool" type="button" data-share data-share-url="{w["href"]}" data-share-title="{escape(w["title"])}">{I["share"]}Chia sẻ</button></div></div></article>'''


def doc_card(d):
    c = CATS[d["cat"]]
    return f'''<article class="work reveal" data-cat="{d["cat"]}">
<div class="thumb"><span class="tag {c["cls"]}">{c["name"]}</span><div class="doc-thumb"><div>{I["doc"]}<b>Hồ sơ đề xuất gửi cơ quan quản lý</b></div></div></div>
<div class="body"><span class="tag d" style="align-self:flex-start">Công văn / Đề xuất</span><h3>{d["title"]}</h3><p>{d["desc"]}</p>
<div class="meta"><a class="btn btn-dark btn-sm" href="lien-he.html?topic=hoso">Yêu cầu bản đầy đủ</a></div></div></article>'''


def cat_cards(cat):
    return "".join(work_card(w) for w in WORKS if w["cat"] == cat), "".join(doc_card(d) for d in DOCS if d["cat"] == cat)


INTEGRATIONS = [
    ("Camera IP · ONVIF / RTSP", "đa hãng"), ("Đầu ghi NVR", "sẵn có; cơ sở đăng kiểm theo yêu cầu hình ảnh của QCVN 103:2024/BGTVT"),
    ("Ví điện tử", "các ví điện tử phổ biến"), ("Ngân hàng", "app ngân hàng số, cổng thanh toán"),
    ("Thu phí tự động", "ví thu phí ETC"), ("Hoá đơn điện tử", "theo NĐ 123/2020/NĐ-CP"),
    ("Thông báo đa kênh", "Zalo OA/ZNS, SMS, Email, Push"), ("Trợ lý AI hỗ trợ MCP", "Claude, Claude Code, Cursor và ứng dụng hỗ trợ MCP qua HTTP"),
    ("Lưu trữ & văn phòng", "Google Drive, OneDrive, Excel, Gmail, Outlook"), ("Dịch vụ công", "cổng BHXH điện tử, tra cứu cảnh báo thuế công khai, ứng dụng giao thông"),
]


def integrations_html():
    return ('<div class="logos">' + "".join(f"<span>{a}<em>{b}</em></span>" for a, b in INTEGRATIONS) + "</div>"
            '<p class="meta-line" style="margin-top:14px">Danh mục thể hiện khả năng tích hợp kỹ thuật; không phải danh sách đối tác đã ký kết.</p>')


FAQ_HOME = [
    ("TORITECH làm gì?", "TORITECH là công ty công nghệ AI-First, hiện tập trung xây dựng kết nối AI: các module và máy chủ MCP giúp trợ lý AI như Claude làm việc với phần mềm, cổng dịch vụ công và dữ liệu sẵn có của khách hàng, theo quyền được cấp. TORITECH không xây dựng mô hình AI nền tảng."),
    ("MCP là gì, có cần cài phần mềm riêng không?", "MCP (Model Context Protocol) là giao thức kết nối AI với công cụ, dữ liệu và ứng dụng bên ngoài. Danh mục module TORITECH MCP trên website chưa mở kết nối công khai. NOVARIACE MCP là dịch vụ riêng, có endpoint https://novariace.toritech.vn/MCP đang hoạt động với OAuth theo xác nhận ngày 27/12/2026. Endpoint, module và quyền truy cập của hai dịch vụ không dùng thay thế cho nhau."),
    ("AI và camera có làm lộ dữ liệu của chúng tôi không?", "Rủi ro phụ thuộc từng hệ thống, dữ liệu và cấu hình triển khai. Với MCP/API/connector do TORITECH trực tiếp kiểm soát, các biện pháp xác thực, phân quyền, xử lý dữ liệu và nhật ký được xác định trong hồ sơ kỹ thuật hoặc hợp đồng tương ứng. Khi dữ liệu được chuyển tới nhà cung cấp AI để suy luận, việc lưu giữ và xử lý nội bộ tuân theo điều khoản của nhà cung cấp đó."),
    ("Dữ liệu của khách hàng có được dùng để huấn luyện AI không?", "TORITECH không sử dụng dữ liệu khách hàng mà mình tiếp nhận hoặc xử lý trong các thành phần MCP/API/connector do TORITECH trực tiếp kiểm soát để huấn luyện, tinh chỉnh hoặc đánh giá mô hình AI của TORITECH. Việc nhà cung cấp AI bên thứ ba xử lý dữ liệu khi suy luận tuân theo điều khoản và cấu hình của họ. Xem Chính sách bảo mật AI & MCP."),
    ("Trợ lý AI có thể tự ý sửa, xoá dữ liệu không?", "Quyền đọc, tạo, sửa, xoá, gửi ra ngoài và cơ chế xác nhận phụ thuộc từng connector, hệ thống nguồn và cấu hình đã được phê duyệt. Không mặc định mọi kết nối có cùng quyền hoặc cùng phạm vi nhật ký; chi tiết cần được ghi trong hồ sơ kỹ thuật/hợp đồng."),
    ("Có tận dụng được camera và đầu ghi đang có không?", "Thường là có. Nền tảng VMS kết nối camera IP và đầu ghi qua chuẩn ONVIF/RTSP; thiết bị cần đáp ứng yêu cầu tối thiểu về luồng video, được kiểm tra ở bước khảo sát."),
    ("Thời gian triển khai thường mất bao lâu?", "Thời gian phụ thuộc hệ thống nguồn, phạm vi dữ liệu, quyền truy cập và kiểm thử. Danh mục module TORITECH MCP chưa mở kết nối công khai. NOVARIACE MCP là endpoint riêng đang hoạt động với OAuth; thời gian triển khai phụ thuộc phạm vi quyền, module và hệ thống nguồn được xác nhận. Kết nối mới hoặc dự án camera được ước tính sau khảo sát."),
    ("Có xuất hoá đơn VAT và hợp đồng theo quy định không?", "Có. TORITECH xuất hoá đơn điện tử theo quy định và ký hợp đồng kèm Phụ lục SLA và Thỏa thuận xử lý dữ liệu (DPA) khi khách hàng là bên kiểm soát dữ liệu."),
]


def faq_html(items):
    return "".join(f"<details class=\"reveal\"><summary>{q}</summary><p>{a}</p></details>" for q, a in items)


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


SC = {
    "vision": ("Camera nhiều nhưng không ai xem hết: người trực dán mắt vào màn hình, sự cố chỉ được phát hiện khi đã muộn; tra lại video mất hàng giờ.",
               "AI phân tích luồng video thời gian thực, nhận diện phương tiện, hành vi bất thường và đẩy cảnh báo; VMS gom mọi camera, đầu ghi về một màn hình giám sát tập trung."),
    "booking": ("Hàng nghìn người cùng truy cập một lúc: máy chủ quá tải, xe xếp hàng nhiều giờ, người dân không biết khi nào đến lượt.",
                "Mỗi lượt đặt giữ chỗ trên bộ đếm slot chung, phần nặng chạy ở Edge của đối tác; khung giờ được phân bổ đều, nhắc lịch qua Zalo, SMS, app ngân hàng."),
    "mcp": ("Nhân viên đăng nhập từng cổng, tải từng file, gõ lại số liệu giữa ERP, kế toán, thuế, BHXH – 10–15 phút mỗi đơn vị mỗi kỳ, dễ sai và khó truy vết.",
            "AI Agent thao tác qua MCP Server có phân quyền: đọc dữ liệu, tổng hợp, nhắc hạn, soạn báo cáo; lệnh quan trọng cần người duyệt, mọi hành động có Audit Log."),
    "notice": ("Mỗi vụ vi phạm sinh thông báo, biên bản, quyết định phải gửi người dân: văn thư gấp phong bì, ghi địa chỉ, gửi bưu cục; thư bị chuyển hoàn, chậm chấp hành.",
               "Văn thư chỉ cần scan cả tập. AI Agent đọc, phân loại theo biển số, gửi thông báo qua cổng đa kênh tới app ngân hàng, ví điện tử, ví thu phí ETC trong cùng ngày."),
    "trust": ("Video, ảnh khuôn mặt, CCCD, biển số nằm rải rác ở nhiều máy, không phân quyền, khó kiểm soát ai đã xem hay tải gì.",
              "Thiết kế kiểm soát theo từng triển khai: xác thực, phân quyền, tối thiểu hoá dữ liệu, nhật ký và phê duyệt khi các chức năng này được cấu hình. Phạm vi lưu trữ và hạ tầng được ghi rõ trong hồ sơ dịch vụ."),
}

# ================================================================ PAGES


def p_index():
    domains = '''<div class="grid g3">
<article class="pillar reveal" style="--acc:#0891b2"><span class="eyebrow">Lĩnh vực 1</span><h3>Dịch vụ công</h3>
<p style="margin:0">Trợ lý AI tra cứu, tải giấy tờ trên cổng dịch vụ công và ứng dụng của người dân, doanh nghiệp, sau khi người dùng tự liên kết tài khoản.</p>
<ul class="check"><li><a href="du-an/dvc-dvcbaohiemxahoi.html">Tra cứu, tải thông báo C12 bảo hiểm xã hội</a></li><li><a href="du-an/tra-cuu-giay-to-xe-va-giay-phep-lai-xe-bang-tro-ly-ai.html">Tra cứu giấy tờ xe và giấy phép lái xe</a></li><li><a href="du-an/doc-giay-chung-nhan-dang-kiem-phu-hieu-xe-tu-ma-qr-bang-tro-ly-ai.html">Đọc giấy chứng nhận đăng kiểm, phù hiệu xe từ mã QR</a></li></ul></article>
<article class="pillar reveal" style="--acc:#0d9488"><span class="eyebrow">Lĩnh vực 2</span><h3>Phần mềm quản trị doanh nghiệp</h3>
<p style="margin:0">Trợ lý AI đọc số liệu kế toán, email và hệ thống nội bộ theo quyền được cấp; thao tác gửi hoặc ghi dữ liệu cần người dùng xác nhận.</p>
<ul class="check"><li><a href="du-an/dvc-misaketoan.html">Hỏi số liệu tổng quan tài chính trên phần mềm kế toán MISA</a></li><li><a href="du-an/dvc-office365email.html">Đọc, lọc và soạn email Microsoft 365 doanh nghiệp</a></li><li><a href="ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html#doanh-nghiep">Kết nối AI với ERP, CRM, kho vận (theo dự án)</a></li></ul></article>
<article class="pillar reveal" style="--acc:#7c3aed"><span class="eyebrow">Lĩnh vực 3</span><h3>Công cụ cho SME vận hành kinh doanh</h3>
<p style="margin:0">Chủ cửa hàng, nhân viên chăm sóc khách hàng nhờ trợ lý AI soạn nội dung, tra cứu kênh nhắn tin, bớt việc lặp lại hằng ngày.</p>
<ul class="check"><li><a href="du-an/dvc-gptcontentwriter-soan-bai-dang-theo-nganh-bang-tro-ly-ai.html">Soạn bản nháp bài đăng theo ngành, người phụ trách duyệt</a></li><li><a href="du-an/dvc-portalvmg.html">Tra cứu số dư, lịch sử tin nhắn SMS</a></li><li><a href="toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html">Xem danh sách module TORITECH MCP</a></li></ul></article></div>'''

    how = "".join(f'<div class="card reveal"><div class="num">{i+1}</div><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate([
        ("Bạn hỏi bằng lời thường", "Trong trợ lý AI đang dùng, ví dụ: \u201ctháng này công ty đóng bảo hiểm xã hội bao nhiêu?\u201d hoặc \u201cxe nào của tôi sắp hết hạn đăng kiểm?\u201d."),
        ("Trợ lý gọi đúng công cụ", "Qua MCP, trợ lý chỉ thấy các công cụ và dữ liệu đã được bật cho tài khoản của bạn, không thấy toàn bộ hệ thống."),
        ("Bạn giữ quyền quyết định", "Bạn tự nhập tài khoản trên biểu mẫu liên kết, không gửi mật khẩu trong cuộc trò chuyện. Thao tác gửi, ghi hoặc phát sinh chi phí cần bạn xác nhận."),
        ("Kết quả và nhật ký", "Trợ lý trả lời gọn trong cuộc trò chuyện; phạm vi nhật ký phụ thuộc cấu hình của từng triển khai. Khi hệ thống nguồn lỗi, trợ lý báo lại thay vì đoán."),
    ]))

    capabilities = '''<div class="grid g3">
<article class="pillar reveal" style="--acc:#7c3aed"><div class="ico">''' + I["ai"] + '''</div><span class="eyebrow">Kết nối AI</span><h3>TORITECH MCP – kết nối trợ lý AI với phần mềm</h3>
<ul><li>Module kết nối cho dịch vụ công, kế toán, email, nhắn tin và nhiều hệ thống khác</li><li>Có hướng dẫn cài đặt cho Claude, Claude Code, Cursor; người dùng ChatGPT liên hệ để được tư vấn phương án</li><li>Danh mục TORITECH MCP chưa mở kết nối công khai; NOVARIACE MCP là endpoint riêng đang hoạt động với OAuth, theo phạm vi cấp quyền riêng</li></ul>
<a class="more" href="toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html">Cài đặt và danh sách module →</a></article>
<article class="pillar reveal" style="--acc:#0d9488"><div class="ico">''' + I["cal"] + '''</div><span class="eyebrow">Đang vận hành</span><h3>Nền tảng đặt lịch và điều phối dịch vụ</h3>
<ul><li>Vận hành TTDK – Đặt lịch đăng kiểm, kết nối nhiều trung tâm đăng kiểm trên cả nước</li><li>Đặt lịch đa kênh trên một bộ đếm chỗ chung, nhắc hẹn, thanh toán, đối soát</li><li>Hướng mở rộng (đề xuất): kết nối để trợ lý AI tra cứu lịch, hỗ trợ khách hàng</li></ul>
<a class="more" href="dat-lich.html">Tìm hiểu nền tảng đặt lịch →</a></article>
<article class="pillar reveal" style="--acc:#0891b2"><div class="ico">''' + I["eye"] + '''</div><span class="eyebrow">Thị giác máy tính</span><h3>Camera AI và quản lý video tập trung (VMS)</h3>
<ul><li>Nhận dạng phương tiện, biển số trên luồng video từ camera IP, đầu ghi sẵn có (ONVIF/RTSP)</li><li>Giám sát tập trung, phân quyền theo đơn vị, tìm lại sự kiện theo biển số, thời gian</li><li>Sự kiện từ camera có thể trở thành dữ liệu để trợ lý AI tổng hợp, theo quyền được cấp</li></ul>
<a class="more" href="ai-vision-vms.html">Tìm hiểu camera AI &amp; VMS →</a></article></div>'''

    scenes = "".join([
        scene_block("mcp", "giai-phap-mcp", "Bớt việc mở từng cổng, chép từng con số",
                    "Kế toán, nhân sự phải đăng nhập từng cổng dịch vụ công và phần mềm kế toán, tải từng file, chép số liệu sang báo cáo. Việc lặp lại mỗi kỳ, dễ nhầm và khó biết ai đã lấy dữ liệu gì.",
                    "Trợ lý AI dùng các module TORITECH MCP để tra cứu và tổng hợp theo quyền được cấp; người dùng tự liên kết tài khoản, thao tác ghi hoặc gửi cần xác nhận, phạm vi nhật ký theo cấu hình triển khai.",
                    ["Phân quyền theo từng công cụ và từng tài khoản", "Người dùng duyệt thao tác ghi, gửi, phát sinh chi phí", "Nhật ký theo cấu hình triển khai"]),
        scene_block("booking", "giai-phap-dat-lich", "Đặt lịch đông người mà không nghẽn",
                    "Nhiều người cùng đặt một khung giờ: hệ thống quá tải, khách đến trùng giờ, phải xếp hàng chờ.",
                    "Các kênh đặt lịch dùng chung một bộ đếm chỗ nên không bán trùng; khách nhận nhắc hẹn qua kênh quen thuộc. Đây là nền tảng đang vận hành cho TTDK.",
                    ["Một bộ đếm chỗ chung cho mọi kênh", "Nhắc hẹn qua Zalo, SMS, email", "Đối soát lượt đặt và thanh toán cuối ngày"], flip=True),
        scene_block("vision", "giai-phap-vision", "Camera nhiều nhưng không ai xem hết",
                    "Người trực phải nhìn nhiều màn hình, sự cố phát hiện muộn, tìm lại một đoạn video mất nhiều thời gian.",
                    "Camera AI nhận dạng phương tiện, biển số và gửi cảnh báo theo quy tắc đơn vị đặt ra; VMS gom camera, đầu ghi về một nơi. Người trực xác nhận cảnh báo trước khi xử lý.",
                    ["Dùng lại camera IP, đầu ghi đáp ứng yêu cầu luồng video", "Cảnh báo theo quy tắc nghiệp vụ, người trực xác nhận", "Tìm sự kiện theo biển số, thời gian, vị trí"]),
        scene_block("notice", "giai-phap-van-thu", "Mô hình đề xuất: văn thư số gửi thông báo tới điện thoại người dân",
                    "Thông báo, quyết định gửi người dân bằng thư giấy: gấp phong bì, ghi địa chỉ, thư bị chuyển hoàn, người nhận biết muộn.",
                    "Mô hình đề xuất: văn thư quét tập hồ sơ, AI đọc và phân loại, cán bộ kiểm tra rồi mới gửi qua kênh điện tử người dân đã đăng ký nhận. Việc kết nối với hệ thống của cơ quan cần được phê duyệt; chưa triển khai.",
                    ["AI đọc và phân loại, cán bộ kiểm tra trước khi gửi", "Gửi qua kênh người dân đã đăng ký nhận", 'Chi tiết ở trang mô hình <a href="du-an/van-thu-so-vi-pham-giao-thong.html">Văn thư số</a>'], flip=True),
    ])

    featured = "".join(work_card(w) for w in PUBLIC[:3])
    steps = "".join(f'<div class="card reveal"><div class="num">{i+1}</div><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate([
        ("Khảo sát", "Xác định việc cần trợ lý AI hỗ trợ, hệ thống đang dùng, dữ liệu liên quan và yêu cầu pháp lý của đơn vị."),
        ("Thiết kế & DPA", "Chọn module có sẵn hoặc kết nối mới; chốt quyền truy cập, bước duyệt, nơi đặt hệ thống (Cloud, Private Cloud, On-Premise) và thỏa thuận xử lý dữ liệu."),
        ("Thí điểm", "Bật kết nối cho một nhóm người dùng, đo bằng chỉ tiêu thống nhất từ đầu, ghi lại lỗi và trường hợp cần người xử lý."),
        ("Mở rộng & vận hành", "Nhân rộng theo lộ trình, theo dõi vận hành và báo cáo định kỳ theo cam kết dịch vụ đã ký."),
    ]))

    body = f'''<style>
#main p a:not(.btn), #main li a:not(.btn) {{ display:inline-block; min-height:24px; line-height:1.5; padding-block:2px; vertical-align:middle; }}
</style>
<section class="dark hero"><div class="wrap hero-grid">
<div><span class="eyebrow">Enterprise AI Integration &amp; Automation</span>
<h1>Kết nối AI với phần mềm, dữ liệu và quy trình để thực hiện <span class="hl">công việc thực tế</span></h1>
<p class="lead">TORITECH xây dựng các kết nối giúp trợ lý AI như Claude làm việc với phần mềm, cổng dịch vụ công và dữ liệu bạn đang dùng: tra cứu, tổng hợp, soạn nháp theo quyền được cấp, còn quyết định và thao tác quan trọng vẫn do người duyệt.</p>
<p class="lead" style="font-size:1rem"><b>MCP – Kết nối AI với công cụ, dữ liệu và ứng dụng.</b> MCP giúp AI kết nối với phần mềm, dữ liệu và công cụ bên ngoài để thực hiện các tác vụ theo quyền được cấp.</p>
<div class="cta-split">
 <div class="cta-box"><small>Doanh nghiệp · Người dùng</small><div class="actions"><a class="btn btn-primary btn-sm" href="lien-he.html?topic=demo">Đặt lịch Demo</a><a class="btn btn-ghost btn-sm" href="toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html">Khám phá TORITECH MCP</a></div></div>
 <div class="cta-box"><small>Cơ quan quản lý · Hạ tầng</small><div class="actions"><a class="btn btn-primary btn-sm" href="ho-so-nang-luc.html">Hồ sơ năng lực &amp; Tiêu chuẩn kỹ thuật</a></div></div>
</div>
{tools_bar(video="hero,vision,booking,mcp,notice,trust", video_name="toritech-gioi-thieu", title="TORITECH – Kết nối AI với phần mềm, dữ liệu và quy trình")}
</div>
<aside class="hero-facts" aria-label="Tóm tắt TORITECH"><h2>TORITECH đang làm gì</h2><ul>
<li><b>Đang vận hành:</b> <a href="ve-chung-toi.html#nang-luc">TTDK – Đặt lịch đăng kiểm</a> kết nối nhiều trung tâm đăng kiểm trên cả nước; TAMOVE – nền tảng giao thông số cho chủ xe.</li>
<li><b>Danh mục TORITECH MCP:</b> <a href="toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html">module và mô hình tích hợp tham khảo</a>, hiện chưa mở kết nối công khai. NOVARIACE MCP là endpoint riêng đang hoạt động với OAuth.</li>
<li><b>Mô hình &amp; kiến trúc tham chiếu:</b> camera AI cho đăng kiểm và giao thông đô thị, văn thư số – xem <a href="du-an.html">Dự án &amp; Mô hình</a>.</li>
</ul></aside>
</div></section>

<section id="content-pillars"><div class="wrap">
<div class="sec-head reveal"><span class="eyebrow">Ba trụ cột nội dung &amp; giải pháp</span><h2>Enterprise AI Integration &amp; Automation</h2>
<p class="lead">TORITECH tập trung vào ba lớp năng lực bổ trợ nhau: kết nối hệ thống, tự động hoá quy trình bằng AI Agent, và kiến trúc – quản trị để triển khai có kiểm soát.</p></div>
<div class="grid g3">
<article class="pillar reveal" style="--acc:#0891b2"><span class="eyebrow">P1 · AI Integration &amp; MCP</span><h3>Kết nối AI với phần mềm và dữ liệu</h3>
<p>Thiết kế MCP Server, API và connector để trợ lý AI truy cập đúng công cụ, đúng dữ liệu và đúng phạm vi được cấp.</p>
<ul class="check"><li>Kiến trúc MCP, API và tích hợp ERP/CRM</li><li>Xác thực, phân quyền và least privilege</li><li>Kiểm thử connector và luồng dữ liệu</li></ul>
<a class="more" href="ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html">Khám phá AI Integration →</a></article>
<article class="pillar reveal" style="--acc:#0d9488"><span class="eyebrow">P2 · AI Agent &amp; Workflow Automation</span><h3>Tự động hoá quy trình nghiệp vụ</h3>
<p>Đưa AI Agent vào các tác vụ nhiều bước, phối hợp công cụ và xử lý ngoại lệ; người có thẩm quyền vẫn giữ quyền duyệt.</p>
<ul class="check"><li>Agent gọi công cụ và kiểm tra kết quả</li><li>Human-in-the-loop cho thao tác có tác động</li><li>Đo completion, lỗi và can thiệp của con người</li></ul>
<a class="more" href="du-an-mcp-ai-agent.html">Xem dự án AI Agent →</a></article>
<article class="pillar reveal" style="--acc:#7c3aed"><span class="eyebrow">P3 · Enterprise AI Architecture, Security &amp; Governance</span><h3>Kiến trúc, bảo mật và quản trị AI</h3>
<p>Đánh giá luồng dữ liệu, quyền truy cập, nhà cung cấp AI, nhật ký và trách nhiệm vận hành theo từng triển khai.</p>
<ul class="check"><li>Data governance và quản lý rủi ro</li><li>Kiểm soát truy cập, audit và ứng phó sự cố</li><li>Trust Center và tài liệu theo phạm vi dịch vụ</li></ul>
<a class="more" href="trust-center.html">Xem Trust Center →</a></article>
</div></div></section>

<section id="linh-vuc"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Ba lĩnh vực ứng dụng</span><h2>Trợ lý AI làm được gì khi được kết nối?</h2><p class="lead">Phần lớn ví dụ dưới đây là module đang demo, mỗi module có bài viết mô tả đúng các thao tác thật; kết nối ERP, CRM làm theo từng dự án.</p></div>{domains}</div></section>

<section style="padding-top:0" id="cach-hoat-dong"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Cách hoạt động</span><h2>Trợ lý AI làm việc với phần mềm của bạn như thế nào?</h2><p class="lead">MCP là cách kết nối, không tự làm AI thông minh hơn và không tự bảo đảm an toàn. An toàn đến từ cách phân quyền, bước duyệt và cách vận hành kết nối.</p></div><div class="grid g4">{how}</div></div></section>

{tin_moi.khoi_tin(PUBLIC, CATS)}

<section id="nang-luc"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Năng lực liền kề &amp; bằng chứng triển khai</span><h2>Những nền tảng bổ trợ cho hệ sinh thái AI</h2><p class="lead">AI Camera Vision &amp; VMS và Booking &amp; Orchestration là các năng lực kỹ thuật liền kề, đồng thời là kinh nghiệm xây dựng hệ thống thực tế. Chúng không thay thế ba trụ cột Enterprise AI Integration &amp; Automation.</p></div>{capabilities}</div></section>

<section class="dark" id="van-de-giai-phap"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Vấn đề → Giải pháp</span><h2>Bốn bài toán thực tế và cách TORITECH tiếp cận</h2><p class="lead">Mỗi khối nêu vấn đề đang gặp, giải pháp tương ứng và ai là người quyết định.</p></div>
<div class="stack">{scenes}</div></div></section>

<section id="trust"><div class="wrap" style="max-width:880px">
<div class="reveal"><span class="eyebrow">Bảo mật &amp; quản trị</span><h2>“AI và camera có làm lộ dữ liệu không?”</h2>
<p class="lead">Câu hỏi đầu tiên của mọi cơ quan và doanh nghiệp. Dưới đây là những gì TORITECH cam kết và những gì phụ thuộc vào nhà cung cấp trợ lý AI hoặc cách triển khai.</p>
<ul class="check"><li><b>Xác thực và phân quyền</b> – phương thức xác thực, phạm vi công cụ và dữ liệu được xác định theo từng dịch vụ, connector và thỏa thuận.</li><li><b>Tối thiểu hoá dữ liệu</b> – chỉ chuyển tiếp dữ liệu cần thiết cho tác vụ trong phạm vi được phép.</li><li><b>Không huấn luyện bởi TORITECH</b> – TORITECH không dùng dữ liệu khách hàng do mình kiểm soát trong thành phần MCP/API/connector để huấn luyện mô hình AI của TORITECH; nhà cung cấp AI bên thứ ba xử lý theo điều khoản và cấu hình của họ.</li><li><b>Vị trí và lưu giữ</b> – hệ thống lưu trữ, bên xử lý phụ và thời hạn lưu được xác định theo từng dịch vụ, phụ lục và kiến trúc thực tế; không mặc định mọi dữ liệu đều lưu tại Việt Nam.</li><li><b>Nhật ký và phê duyệt</b> – phạm vi ghi nhận và yêu cầu người duyệt phụ thuộc cấu hình đã xác nhận; xem hồ sơ kỹ thuật và hợp đồng tương ứng.</li></ul>
<p style="margin-top:18px"><a class="btn btn-dark" href="trust-center.html">Vào Trust Center</a> <a class="btn btn-ghost" style="margin-left:8px" href="chinh-sach-bao-mat-ai-mcp.html">Chính sách bảo mật AI &amp; MCP</a></p></div>
</div></section>

<section style="padding-top:0"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Khả năng tích hợp</span><h2>Kết nối với hệ thống sẵn có</h2></div>{integrations_html()}</div></section>

<section style="background:#eef3fa"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Dự án &amp; Mô hình</span><h2>Dự án và mô hình tiêu biểu</h2><p class="lead">Mỗi dự án ghi rõ trạng thái: đang vận hành, demo hay mô hình đề xuất.</p></div>
<div class="grid g3">{featured}</div><p style="margin-top:22px"><a class="btn btn-dark" href="du-an.html">Xem tất cả dự án →</a></p></div></section>

<section><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Mô hình hợp tác</span><h2>Triển khai theo 4 bước, bắt đầu bằng thí điểm</h2></div><div class="grid g4">{steps}</div></div></section>

<section style="padding-top:0"><div class="wrap" style="max-width:880px"><div class="sec-head reveal"><span class="eyebrow">Câu hỏi thường gặp</span><h2>Giải đáp trước khi ra quyết định</h2></div>{faq_html(FAQ_HOME)}</div></section>
{cta_band(p="Đặt lịch demo với kỹ sư giải pháp, hoặc nhận hồ sơ năng lực và tiêu chuẩn kỹ thuật để thẩm định.")}'''
    return layout("index.html", "Kết nối AI với phần mềm, dữ liệu và quy trình | TORITECH",
                  "TORITECH xây dựng kết nối để trợ lý AI làm việc với phần mềm, dữ liệu và quy trình sẵn có cho dịch vụ công, doanh nghiệp và SME, theo quyền được cấp, có người duyệt.",
                  body, jsonld=[faq_ld(FAQ_HOME), {"@context": "https://schema.org", "@type": "WebSite", "name": "TORITECH", "url": SITE_URL, "inLanguage": "vi-VN", "publisher": {"@type": "Organization", "name": CO["short"], "legalName": CO["legal_name"], "url": SITE_URL}}])


def spec_table(rows):
    return '<div class="prose" style="max-width:none;padding:0;border:0;background:none"><table><thead><tr><th>Hạng mục</th><th>Mô tả</th></tr></thead><tbody>' + "".join(f"<tr><td><b>{a}</b></td><td>{b}</td></tr>" for a, b in rows) + "</tbody></table></div>"


def related(cat):
    w, d = cat_cards(cat)
    c = CATS[cat]
    return f'<section style="background:#eef3fa"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Dự án liên quan</span><h2>Dự án &amp; hồ sơ: {c["name"]}</h2></div><div class="grid g3">{w}{d}</div><p style="margin-top:22px"><a class="btn btn-dark" href="{c["page"]}">Xem hạng mục {c["name"]} →</a></p></div></section>'


def roles(mgr, eng):
    li = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    return f'''<div class="grid g2"><div class="card reveal"><h3>Dành cho lãnh đạo / quản lý</h3><ul class="check">{li(mgr)}</ul></div>
<div class="card reveal"><h3>Dành cho đội kỹ thuật / vận hành</h3><ul class="check">{li(eng)}</ul></div></div>'''


def p_vision():
    caps = "".join(f'<div class="card reveal"><h3>{a}</h3><p>{b}</p></div>' for a, b in [
        ("Phân tích video thời gian thực", "Nhận diện phương tiện, biển số, đối tượng và hành vi trên luồng RTSP; quy tắc cảnh báo cấu hình theo nghiệp vụ."),
        ("VMS – quản lý tập trung", "Gom camera, đầu ghi từ nhiều cơ sở về một bản đồ; xem trực tiếp, xem lại, tìm sự kiện theo thời gian, vị trí."),
        ("Tận dụng hạ tầng sẵn có", "Kết nối camera IP và đầu ghi NVR qua ONVIF/RTSP; không yêu cầu thay thiết bị nếu đạt yêu cầu tối thiểu."),
        ("Bảo vệ dữ liệu hình ảnh", "Làm mờ khuôn mặt, biển số khi chia sẻ; thời hạn lưu trữ cấu hình được; mọi lượt xem/tải đều có nhật ký."),
        ("Báo cáo điều hành", "Dashboard tỷ lệ camera trực tuyến, số sự kiện, thời gian xử lý; xuất báo cáo định kỳ cho cơ quan quản lý."),
        ("Triển khai linh hoạt", "Cloud tại Việt Nam, Private Cloud hoặc On-Premise trong trung tâm dữ liệu của đơn vị."),
    ])
    body = page_hero("Giải pháp / AI Camera Vision &amp; VMS", "Trụ cột 1", "AI Camera Vision &amp; Hệ thống quản lý video tập trung (VMS)",
                     "Biến hệ thống camera rời rạc thành một trung tâm giám sát chủ động: AI xem thay mắt người, VMS gom mọi luồng về một nơi, cảnh báo đúng người, đúng lúc.", video="vision", title="AI Camera Vision & VMS") + f'''
<section><div class="wrap stack">{scene_block("vision", "minh-hoa", "Từ camera rời rạc đến giám sát chủ động", *SC["vision"], page="ai-vision-vms.html")}</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Năng lực cốt lõi</span><h2>Những gì hệ thống làm được</h2></div><div class="grid g3">{caps}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Theo vai trò</span><h2>Lợi ích cho từng nhóm người dùng</h2></div>
{roles(["Nắm toàn cảnh hoạt động của mọi cơ sở trên một bản đồ", "Phát hiện sớm vi phạm, xe dừng sai vị trí, khu vực bất thường", "Báo cáo minh bạch, có số liệu cho thanh tra, kiểm tra"],
       ["Kết nối ONVIF/RTSP, không khoá chặt theo hãng thiết bị", "API/Webhook đẩy sự kiện sang hệ thống nghiệp vụ", "Giám sát sức khoẻ camera, đầu ghi, đường truyền"])}</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Thông số &amp; tiêu chuẩn</span><h2>Thông tin kỹ thuật</h2></div>
{spec_table([("Giao thức", "ONVIF Profile S/T, RTSP, RTMP; xuất sự kiện qua Webhook/REST"), ("Tiêu chuẩn chuyên ngành", "Đáp ứng yêu cầu hình ảnh giám sát của QCVN 103:2024/BGTVT đối với cơ sở đăng kiểm (theo thiết bị hiện có của cơ sở)"),
             ("Bảo vệ dữ liệu", "Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15, Nghị định 356/2025/NĐ-CP; làm mờ/ẩn danh; thời hạn lưu trữ cấu hình"),
             ("Mô hình triển khai", "Cloud đặt tại Việt Nam · Private Cloud · On-Premise"), ("Phân quyền", "RBAC theo đơn vị, khu vực, vai trò; SSO khi tích hợp")])}</div></section>
{related("vision")}{cta_band()}'''
    return layout("ai-vision-vms.html", "AI Camera Vision & VMS", "Phân tích video thời gian thực, VMS quản lý tập trung, kết nối camera IP/NVR sẵn có theo ONVIF/RTSP, bảo vệ dữ liệu hình ảnh theo Luật BVDLCN.", body)


def p_booking():
    caps = "".join(f'<div class="card reveal"><h3>{a}</h3><p>{b}</p></div>' for a, b in [
        ("Chịu tải cao", "Mỗi lượt đặt chỉ là một lệnh giữ chỗ nhẹ trên bộ đếm slot chung; danh sách giờ trống phát qua snapshot 30–60 giây cho các kênh tự cache."),
        ("Đa kênh, không chia quota", "App, website, Zalo mini app, app ngân hàng, ví điện tử cùng giữ chỗ trên một bộ đếm – ai đặt trước được trước, không nơi thừa nơi thiếu."),
        ("Thông báo tự động", "Xác nhận, nhắc lịch, đổi giờ, mã QR check-in qua Zalo, SMS, Email, push notification."),
        ("Thanh toán & xác thực", "Tích hợp ví điện tử, ngân hàng, cổng thanh toán; hoá đơn điện tử; xác thực người dùng theo kênh đối tác."),
        ("Đối soát & toàn vẹn", "Sự kiện có số thứ tự và chuỗi hash, ký bằng khoá đối tác; Core phát hiện thiếu/trùng/sửa và đối soát cuối ngày."),
        ("Điều hành theo dữ liệu", "Dashboard công suất từng cơ sở, khung giờ cao điểm, tỷ lệ đến đúng hẹn; gợi ý điều tiết cho cơ quan quản lý."),
    ])
    body = page_hero("Giải pháp / Nền tảng Đặt lịch", "Trụ cột 2", "Nền tảng Đặt lịch hẹn &amp; Điều phối dịch vụ quy mô lớn",
                     "Kinh nghiệm từ đặt lịch đăng kiểm ô tô sau đợt ùn tắc 2022–2023: thiết kế để hàng triệu người đặt lịch qua kênh quen thuộc mà không nghẽn.", video="booking", title="Nền tảng đặt lịch quy mô lớn") + f'''
<section><div class="wrap stack">{scene_block("booking", "minh-hoa", "Từ hàng dài chờ đợi đến khung giờ rõ ràng", *SC["booking"], page="dat-lich.html")}</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Năng lực cốt lõi</span><h2>Thiết kế cho giờ cao điểm</h2></div><div class="grid g3">{caps}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Theo vai trò</span><h2>Lợi ích cho từng nhóm người dùng</h2></div>
{roles(["Giảm ùn tắc tại cơ sở, người dân biết trước giờ phục vụ", "Số liệu công suất theo thời gian thực để điều tiết", "Mở rộng kênh tiếp cận qua ngân hàng, ví điện tử mà không mất quyền kiểm soát dữ liệu"],
       ["Kiến trúc Core – Edge, Edge chạy trên hạ tầng đối tác", "Outbox → ingest một chiều, sự kiện ký số, đối soát tự động", "API chuẩn REST, webhook, môi trường sandbox cho đối tác"])}</div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Thông số kỹ thuật</span><h2>Kiến trúc tóm tắt</h2></div>
{spec_table([("Giữ chỗ", "Bộ đếm slot dùng chung theo trạm/ngày/khung giờ: UPDATE … SET reserved = reserved + 1 WHERE reserved &lt; capacity"), ("Giờ trống", "Snapshot do Core xuất mỗi 30–60 giây, Edge tự cache"),
             ("Đồng bộ", "Outbox gom lô đẩy về Core; số thứ tự liên tục, chuỗi hash, chữ ký đối tác"), ("Đối soát", "Cuối ngày: số lượng, tổng tiền, hash cuối chuỗi; lệch thì yêu cầu gửi lại đoạn thiếu"),
             ("Thông báo", "Zalo OA/ZNS, SMS, Email, push app đối tác"), ("Dữ liệu cá nhân", "Thu thập tối thiểu (SĐT, biển số); đồng ý rõ ràng; thời hạn lưu trữ theo chính sách")])}</div></section>
{related("booking")}{cta_band()}'''
    return layout("dat-lich.html", "Nền tảng Đặt lịch & Điều phối dịch vụ", "Nền tảng đặt lịch chịu tải cao, đa kênh qua ngân hàng và ví điện tử, thông báo tự động, thanh toán và đối soát cho dịch vụ công và trung tâm vận hành.", body)


FAQ_MCP = [
    ("MCP khác gì so với AI thao tác trên màn hình?", "AI thao tác trên màn hình tương tác với giao diện như người dùng. MCP cung cấp các công cụ đã được định nghĩa để AI sử dụng trực tiếp. Cách nào phù hợp phụ thuộc hệ thống, phạm vi tích hợp, quyền truy cập và yêu cầu công việc; MCP không mặc nhiên nhanh hơn hoặc chính xác hơn trong mọi trường hợp."),
    ("Thông tin đăng nhập được bảo vệ thế nào?", "Thông tin đăng nhập cần được cung cấp qua cơ chế xác thực được phê duyệt, không gửi mật khẩu hoặc mã xác minh trong cuộc trò chuyện. Cách lưu, thời hạn phiên và khả năng thu hồi phụ thuộc cấu hình của từng connector."),
    ("Nếu hệ thống nguồn thay đổi thì sao?", "Connector cần được kiểm tra và cập nhật tương ứng. Trong thời gian chưa tương thích, hệ thống nên thông báo lỗi và dừng thao tác có rủi ro thay vì tự suy đoán kết quả."),
    ("Có cần bật máy tính để AI làm việc không?", "Nếu connector và lịch chạy được triển khai trên hạ tầng luôn hoạt động, người dùng không cần để máy tính cá nhân mở. Việc thực thi vẫn phụ thuộc kết nối, dịch vụ nguồn, giới hạn tài khoản và giám sát vận hành."),
    ("Dùng được với trợ lý AI nào?", "Về nguyên tắc, MCP tương thích với trợ lý AI có hỗ trợ giao thức và cho phép cấu hình máy chủ bên ngoài. Endpoint NOVARIACE MCP https://novariace.toritech.vn/MCP đang hoạt động với OAuth theo xác nhận ngày 27/12/2026. Danh mục module TORITECH MCP trên website là dịch vụ riêng và chưa mở kết nối công khai."),
    ("Đây có phải kênh chính thức của cơ quan nhà nước không?", "Không. TORITECH cung cấp giải pháp kết nối kỹ thuật, không đại diện cơ quan nhà nước và không thay đổi kết quả thủ tục. Kết quả chính thức vẫn do cơ quan có thẩm quyền quyết định.")
];

MCP_FEATURED = [  # (href, nhãn trạng thái) – 4–6 mục tiêu biểu; phần còn lại xem ở trang hạng mục
    ("du-an/dvc-connector-ai.html", "Tổng quan connector"),
    ("du-an/dvc-dvcbaohiemxahoi.html", "Demo miễn phí"),
    ("du-an/dvc-misaketoan.html", "Demo miễn phí"),
    ("du-an/dvc-office365email.html", "Demo miễn phí"),
    ("du-an/dvc-portalvmg.html", "Demo miễn phí"),
    ("du-an/doi-soat-hoa-don-dau-vao.html", "Mô hình minh hoạ · dữ liệu giả lập"),
]


def p_mcp():
    def block(anchor, title, lead, details, eyebrow):
        paragraphs = "".join(f"<p>{x}</p>" for x in details)
        return f'<article class="card reveal" id="{anchor}"><span class="eyebrow">{eyebrow}</span><h3>{title}</h3><p>{lead}</p>{paragraphs}</article>'

    blocks = "".join([
        block("dvc", "AI hỗ trợ dịch vụ công", "Giảm việc đăng nhập nhiều cổng, tra cứu lặp lại và tải hồ sơ theo từng kỳ.",
              ["Có thể kết nối cổng dịch vụ công để tra cứu thông tin, trạng thái hồ sơ và tải tài liệu theo quyền được cấp.",
               "Có thể phối hợp công cụ văn phòng để lưu trữ, tổng hợp và chuẩn bị báo cáo. Việc gửi email hoặc thao tác ghi chỉ bật khi đã được cấu hình và cho phép."], "Dành cho kế toán, đại lý và doanh nghiệp"),
        block("doanh-nghiep", "AI làm việc cùng phần mềm doanh nghiệp", "Khai thác dữ liệu vận hành từ những phần mềm đơn vị đang sử dụng.",
              ["Kết nối hệ thống kế toán, quản trị, bán hàng, nhân sự, kho và chăm sóc khách hàng để tra cứu, tổng hợp và giải thích dữ liệu.",
               "Các thao tác tạo mới, sửa, xoá hoặc gửi thông tin ra ngoài được giới hạn theo quyền và có thể yêu cầu người có thẩm quyền xác nhận."], "Dành cho ban điều hành và bộ phận vận hành"),
        block("nhan-su", "Trợ lý AI cho nhân viên", "Giúp nhân viên xử lý công việc lặp lại và tìm thông tin nội bộ nhanh hơn.",
              ["Nhân viên có thể yêu cầu tra cứu quy trình, biểu mẫu, hồ sơ và thông tin nghiệp vụ bằng ngôn ngữ thông thường.",
               "Công việc đã tích hợp có thể chạy theo lịch, kể cả ngoài giờ. Trường hợp cần xác minh, phê duyệt hoặc xử lý ngoại lệ vẫn được chuyển cho người phụ trách."], "Dành cho nhân sự, văn thư và hành chính"),
    ])
    by_href = {w["href"]: w for w in PUBLIC}
    featured = "".join(work_card(by_href[h]).replace('<span class="tag d" style="align-self:flex-start">', f'<span class="tag d" style="align-self:flex-start">{escape(st)}</span> <span class="tag d" style="align-self:flex-start">', 1)
                       for h, st in MCP_FEATURED if h in by_href)
    body = page_hero("Giải pháp / Kết nối AI với phần mềm", "AI Connectivity – Kết nối AI với công việc", 'Kết nối AI với phần mềm để <span class="hl">giải quyết công việc thực tế</span>',
                     "TORITECH kết nối trợ lý AI với phần mềm, dữ liệu và quy trình hiện có. Người dùng giao việc bằng ngôn ngữ thông thường; AI tra cứu, tổng hợp hoặc thực hiện các bước đã được cho phép, thay vì tự thao tác lặp lại trên nhiều màn hình.",
                     extra='<p class="meta-line" style="margin-top:12px;color:#cbd5e1"><b>Dịch vụ kết nối:</b> NOVARIACE × TORITECH · NOVARIACE MCP: https://novariace.toritech.vn/MCP (OAuth; quyền truy cập theo phạm vi được cấp) · API cho ứng dụng và hệ thống nghiệp vụ. Danh mục module TORITECH MCP là dịch vụ riêng, hiện chưa mở công khai.</p><div class="actions" style="margin-top:14px"><a class="btn btn-primary btn-sm" href="lien-he.html?topic=mcp">Trao đổi giải pháp</a> <a class="btn btn-ghost btn-sm" href="#giai-phap">Khám phá khả năng</a></div>',
                     title="Kết nối AI với phần mềm và dữ liệu") + f'''
<section id="van-de"><div class="wrap"><div class="sec-head"><span class="eyebrow">Vấn đề</span><h2>Phần mềm có dữ liệu, nhưng nhân viên vẫn phải tự làm từng bước</h2><p class="lead">Nhiều công việc hằng ngày đòi hỏi nhân viên mở nhiều hệ thống, đăng nhập, tìm hồ sơ, tải tệp, đối chiếu thông tin rồi tổng hợp kết quả. Công việc lặp lại tốn thời gian và dễ phát sinh sai sót.</p></div><div class="grid g2"><article class="card"><h3>Quá nhiều thao tác</h3><p>Nhân viên phải chuyển qua lại giữa cổng dịch vụ, phần mềm nội bộ, email và tệp báo cáo để hoàn thành một yêu cầu.</p></article><article class="card"><h3>Dữ liệu phân tán</h3><p>Thông tin nằm trong các hệ thống riêng biệt. Muốn có câu trả lời tổng hợp, người dùng thường phải tự tìm, tải và ghép dữ liệu.</p></article></div></div></section>
<section id="giai-phap"><div class="wrap"><div class="sec-head"><span class="eyebrow">Giải pháp</span><h2>Giao việc cho AI, để AI thực hiện các bước đã được cho phép</h2><p class="lead">TORITECH bổ sung lớp kết nối để trợ lý AI làm việc với phần mềm đang có. Doanh nghiệp không cần thay toàn bộ hệ thống; việc kết nối được triển khai theo từng quy trình và phạm vi quyền cụ thể.</p></div><div class="grid g3">{blocks}</div></div></section>
<section id="quy-trinh"><div class="wrap"><div class="sec-head"><span class="eyebrow">Cách hoạt động</span><h2>Từ yêu cầu đến kết quả trong phần mềm</h2></div><div class="grid g2">
<article class="card"><div class="num">01</div><h3>Người dùng giao việc</h3><p>Người dùng mô tả công việc cần làm bằng ngôn ngữ thông thường.</p></article>
<article class="card"><div class="num">02</div><h3>AI chọn cách kết nối</h3><p>AI có thể gọi công cụ qua MCP hoặc, với tích hợp phù hợp, ứng dụng có thể gọi API trực tiếp mà không qua MCP.</p></article>
<article class="card"><div class="num">03</div><h3>Phần mềm xử lý dữ liệu</h3><p>Hệ thống nghiệp vụ tiếp nhận yêu cầu và truy cập dữ liệu riêng theo quyền được cấp.</p></article>
<article class="card"><div class="num">04</div><h3>Trả kết quả và lưu dấu vết</h3><p>AI trình bày kết quả. Thao tác nhạy cảm có thể cần người xác nhận; nhật ký phụ thuộc khả năng và cấu hình hệ thống.</p></article>
</div></div></section>
<section id="loi-ich"><div class="wrap"><div class="sec-head"><span class="eyebrow">Giá trị mang lại</span><h2>Giảm thao tác, tận dụng phần mềm sẵn có và chủ động thời gian</h2></div><div class="grid g3">
<article class="card"><h3>Giảm việc lặp lại</h3><p>Tự động hóa các bước thường lệ đã tích hợp, để nhân viên tập trung vào ngoại lệ và quyết định nghiệp vụ.</p></article>
<article class="card"><h3>Làm việc ngoài giờ</h3><p>Có thể cấu hình lịch chạy tự động 24/7. Khả năng thực thi còn phụ thuộc hệ thống nguồn, kết nối, giới hạn tài khoản và giám sát.</p></article>
<article class="card"><h3>Giữ phần mềm hiện có</h3><p>Bổ sung khả năng kết nối AI theo từng nhu cầu, không cần thay toàn bộ hệ thống đang sử dụng.</p></article>
</div></div></section>
<section id="pham-vi"><div class="wrap"><div class="sec-head"><span class="eyebrow">Phạm vi triển khai</span><h2>Tự động hóa theo quy trình, có giới hạn và có người chịu trách nhiệm</h2></div>
<p>Trong phạm vi đã tích hợp và kiểm thử, AI có thể hỗ trợ thực hiện các bước thao tác thường lệ đã xác định, giúp nhân viên giảm việc lặp lại và dành thời gian cho kiểm tra, xử lý ngoại lệ và quyết định nghiệp vụ. Giải pháp không thay thế toàn bộ nhân sự hoặc tự động xử lý mọi tình huống.</p>
<p>Những bước cần OTP, xác minh bổ sung, CAPTCHA, phê duyệt hoặc quyết định chuyên môn sẽ được dừng lại hoặc chuyển cho người có thẩm quyền. Phạm vi tự động hóa được xác định theo từng hệ thống, tài khoản và quy trình.</p>
<p>Giải pháp có thể được cấu hình hoạt động theo lịch, kể cả ngoài giờ hành chính. Đây là khả năng vận hành được thiết kế, không phải cam kết uptime 100%.</p></div></section>
<section id="bao-mat"><div class="wrap"><div class="sec-head"><span class="eyebrow">Bảo mật và quyền truy cập</span><h2>Dữ liệu vẫn do hệ thống nguồn quản lý</h2></div>
<p>Hệ thống nghiệp vụ tiếp tục quản lý dữ liệu gốc và thực thi các quy tắc nghiệp vụ. AI chỉ được truy cập chức năng, dữ liệu trong phạm vi đã cấp; quyền đọc, tạo, sửa, xóa hoặc gửi thông tin ra ngoài cần được phân định riêng và kiểm soát theo từng tác vụ.</p>
<p>Trước khi triển khai, các bên cần thống nhất dữ liệu nào được truy cập, dữ liệu nào có thể chuyển tới nhà cung cấp AI, thời gian lưu giữ, cách xử lý nhật ký và quy trình thu hồi quyền. Không mặc định mọi dữ liệu đều nằm nguyên trong hệ thống khách hàng khi sử dụng dịch vụ AI bên ngoài.</p>
<p>Đối với thao tác ảnh hưởng đến hồ sơ, tài chính hoặc quyền lợi của người khác, có thể yêu cầu người phụ trách xác nhận trước khi thực hiện.</p></div></section>
<section id="can-cu-phap-ly"><div class="wrap"><div class="sec-head"><span class="eyebrow">Tuân thủ pháp luật</span><h2>Rà soát quy định về dữ liệu và an ninh mạng</h2></div>
<p>Việc kết nối phần mềm và xử lý dữ liệu cần được xem xét theo loại dữ liệu, mục đích, vai trò của từng bên và môi trường triển khai. Các căn cứ thường cần rà soát gồm <a href="https://vanban.chinhphu.vn/?docid=214590&amp;pageid=27160" rel="noopener">Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15</a> và <a href="https://vanban.chinhphu.vn/?classid=1&amp;docid=216387&amp;pageid=27160" rel="noopener">Nghị định 356/2025/NĐ-CP</a>, cùng có hiệu lực từ ngày 01/01/2026. Nghị định 356/2025/NĐ-CP thay thế Nghị định 13/2023/NĐ-CP.</p>
<p>Về an ninh mạng, cần đối chiếu <a href="https://vanban.chinhphu.vn/?classid=1&amp;docid=216499&amp;pageid=27160" rel="noopener">Luật An ninh mạng số 116/2025/QH15</a>, có hiệu lực từ ngày 01/07/2026. Hoạt động xây dựng, quản trị và sử dụng dữ liệu cũng cần xem xét <a href="https://chinhphu.vn/?classid=1&amp;docid=212488&amp;pageid=27160&amp;typegroupid=3" rel="noopener">Luật Dữ liệu số 60/2024/QH15</a> và văn bản sửa đổi, hướng dẫn có liên quan.</p>
<p><a href="https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/12/luat39.signed.pdf" rel="noopener">Luật An ninh dữ liệu (số 39/2026/QH16)</a> đã được ban hành và có hiệu lực từ ngày 01/07/2027; các hệ thống thuộc phạm vi điều chỉnh cần chuẩn bị rà soát theo lộ trình. Việc liệt kê căn cứ không thay thế đánh giá pháp lý cho từng trường hợp và không đồng nghĩa giải pháp tự động được chứng nhận tuân thủ.</p></div></section>
<section id="kien-truc" class="mcp-architecture">
<div class="wrap"><div class="sec-head"><span class="eyebrow">Kiến trúc kết nối</span><h2>Một hệ thống nghiệp vụ, hai cách để AI kết nối</h2><p class="lead">Người dùng giao việc cho trợ lý AI. Tùy kiến trúc tích hợp, AI có thể sử dụng MCP để gọi công cụ hoặc ứng dụng có thể gọi API trực tiếp. Cả hai cách đều đi tới hệ thống nghiệp vụ — nơi tiếp tục quản lý dữ liệu riêng và quyền truy cập.</p></div>
<div class="arch-board" role="group" aria-label="Sơ đồ hai luồng kết nối AI: qua MCP hoặc gọi API trực tiếp; cả hai đều truy cập hệ thống nghiệp vụ và dữ liệu riêng theo quyền được cấp.">
<div class="arch-top"><div class="arch-node"><strong>Người dùng</strong><small>Giao yêu cầu bằng ngôn ngữ thông thường</small></div><div class="arch-arrow" aria-hidden="true">↔</div><div class="arch-node ai"><strong>Trợ lý AI</strong><small>Hiểu yêu cầu, chọn công cụ phù hợp</small></div></div>
<div class="arch-branch-title">Hai phương thức tích hợp</div>
<div class="arch-paths">
<div class="arch-path"><h3>Luồng A · Qua MCP</h3><div class="arch-chain"><div class="arch-node ai"><strong>Trợ lý AI</strong><small>Yêu cầu công cụ</small></div><div class="arch-arrow" aria-hidden="true">↔</div><div class="arch-node mcp"><strong>MCP Server</strong><small>Cung cấp công cụ và chuyển tiếp yêu cầu</small></div><div class="arch-arrow" aria-hidden="true">↔</div><div class="arch-node"><strong>Phần mềm</strong><small>API / dịch vụ nghiệp vụ</small></div></div></div>
<div class="arch-path"><h3>Luồng B · Gọi API trực tiếp</h3><div class="arch-chain"><div class="arch-node ai"><strong>Ứng dụng / AI</strong><small>Gọi theo tích hợp riêng</small></div><div class="arch-arrow" aria-hidden="true">↔</div><div class="arch-node mcp"><strong>API</strong><small>Điểm giao tiếp trực tiếp</small></div><div class="arch-arrow" aria-hidden="true">↔</div><div class="arch-node"><strong>Phần mềm</strong><small>API / dịch vụ nghiệp vụ</small></div></div></div>
</div>
<div class="arch-data"><div class="arch-node"><strong>Hệ thống nghiệp vụ</strong><small>Kiểm tra quyền, thực hiện quy tắc và xử lý yêu cầu</small></div><div class="arch-arrow" aria-hidden="true">↔</div><div class="arch-node"><strong>Dữ liệu riêng</strong><small>Tiếp tục được quản lý trong hệ thống nguồn</small></div></div>
<div class="arch-guard"><b>Kiểm soát xuyên suốt:</b> quyền truy cập được cấp theo phạm vi; thao tác nhạy cảm có thể cần người xác nhận; nhật ký được ghi theo khả năng và cấu hình của hệ thống.</div>
</div>
<p class="arch-note" style="margin-top:14px">MCP không phải nơi lưu trữ dữ liệu nghiệp vụ và không tự tạo quyền truy cập. API trực tiếp là một phương án khác khi ứng dụng và hệ thống đã có tích hợp phù hợp.</p>
</div></section>
<section id="benchmark"><div class="wrap"><div class="sec-head"><span class="eyebrow">Kết quả đo kiểm</span><h2>Benchmark được công bố riêng, cập nhật theo vận hành</h2><p class="lead">Trang giải pháp tập trung vào vấn đề, cách giải quyết và khả năng ứng dụng. Phương pháp đo, kết quả chạy thử và giới hạn được lưu tại trang benchmark riêng.</p></div><div class="card"><h3>Tham khảo phương pháp và kết quả đo</h3><p>Trang benchmark ghi nhận điều kiện thử nghiệm, cách so sánh, kết quả thực tế và giới hạn áp dụng. Số liệu chưa được kiểm chứng độc lập sẽ được ghi rõ trạng thái.</p><p><a class="btn btn-dark btn-sm" href="benchmark-danh-gia-hieu-qua-mcp.html">Xem trang Benchmark MCP / API</a></p></div></div></section>
<section id="tai-lieu"><div class="wrap"><div class="sec-head"><span class="eyebrow">Tài liệu dành cho đội tích hợp</span><h2>Hướng dẫn kết nối và ví dụ thử nghiệm được tách riêng</h2></div><p>Thông tin cấu hình, địa chỉ kết nối, ví dụ trao đổi dữ liệu và mẫu gọi API được đặt trong tài liệu kỹ thuật. Khách hàng có thể bắt đầu bằng việc trao đổi quy trình cần tự động hóa.</p><p><a class="btn btn-ghost btn-sm" href="tai-lieu.html#thu-nghiem-mcp">Mở tài liệu kết nối và thử nghiệm MCP / API</a></p></div></section>
<section id="tac-gia"><div class="wrap"><div class="card"><span class="eyebrow">Phát triển giải pháp</span><h2>NOVARIACE × TORITECH</h2><p>Giải pháp kết nối AI/MCP được phát triển bởi NOVARIACE và TORITECH. Phạm vi công việc, vai trò triển khai và trách nhiệm của từng bên được xác định theo từng sản phẩm và thỏa thuận cụ thể.</p><p>MCP Server (endpoint cấp theo từng triển khai) · <a href="du-an/dvc-connector-ai.html">Mô hình DVC Connector</a> · <a href="tai-lieu.html#thu-nghiem-mcp">Tài liệu kết nối</a></p></div></div></section>
<section><div class="wrap" style="max-width:880px"><div class="sec-head"><span class="eyebrow">Câu hỏi thường gặp</span><h2>Giải đáp về kết nối AI với phần mềm</h2></div>{faq_html(FAQ_MCP)}</div></section>
<section style="background:#eef3fa"><div class="wrap"><div class="sec-head"><span class="eyebrow">Mô hình và ứng dụng</span><h2>Các trường hợp kết nối AI tiêu biểu</h2><p class="lead">Mỗi mô hình có phạm vi và trạng thái riêng; vui lòng xem mô tả của từng trường hợp trước khi áp dụng.</p></div><div class="grid g3">{featured}</div><p style="margin-top:22px"><a class="btn btn-dark" href="{CATS["mcp"]["page"]}">Xem các mô hình kết nối AI →</a></p></div></section>
{cta_band("Bắt đầu từ một quy trình cần tự động hóa", "Trao đổi với TORITECH để xác định phần mềm, dữ liệu, quyền truy cập và cách triển khai phù hợp.")}
'''
    return layout("ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html", "Kết nối AI với phần mềm và dữ liệu (MCP / API)", "Kết nối trợ lý AI với phần mềm, dữ liệu và quy trình hiện có qua MCP hoặc API để tra cứu, tổng hợp và thực hiện công việc theo quyền được cấp.", body, jsonld=[faq_ld(FAQ_MCP), {"@context": "https://schema.org", "@type": "TechArticle", "headline": "Kết nối AI với phần mềm và dữ liệu qua MCP / API", "description": "Giải pháp kết nối AI với phần mềm và dữ liệu qua MCP hoặc API của NOVARIACE và TORITECH.", "inLanguage": "vi-VN", "author": [{"@type": "Organization", "name": "NOVARIACE", "url": "https://novariace.toritech.vn/"}, {"@type": "Organization", "name": "TORITECH", "url": "https://toritech.vn/"}], "publisher": {"@type": "Organization", "name": "TORITECH", "url": "https://toritech.vn/"}, "mainEntityOfPage": SITE_URL + "ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html"}])


def p_benchmark():
    body = page_hero("Tài liệu / Đo kiểm", "Benchmark · MCP / API", "Đánh giá hiệu quả kết nối AI",
                     "Trang theo dõi phương pháp và kết quả đo kiểm của các quy trình kết nối AI. Kết quả được cập nhật khi có lượt chạy thực tế và đủ thông tin về điều kiện thử nghiệm.",
                     title="Benchmark kết nối AI qua MCP và API – TORITECH") + f'''
<section><div class="wrap"><div class="note"><b>Trạng thái:</b> đang tích lũy kết quả thực tế. Nội dung ở đây không phải cam kết hiệu năng chung cho mọi hệ thống hoặc khách hàng.</div>
<div class="sec-head"><span class="eyebrow">Mục tiêu đo kiểm</span><h2>So sánh các cách hoàn thành cùng một công việc</h2><p class="lead">Mục tiêu là hiểu giá trị của từng cách triển khai, không mặc định MCP luôn nhanh hơn hoặc tốt hơn. Mỗi lượt đo cần cùng nghiệp vụ, dữ liệu được phép, quyền truy cập và tiêu chí xác nhận.</p></div>
<article class="card"><h3>Nhóm A – Nhân viên thao tác trực tiếp</h3><p>Ghi nhận thời gian và công sức khi nhân viên tự đăng nhập, tra cứu, tải tệp và tổng hợp kết quả bằng cách làm hiện tại.</p></article>
<article class="card"><h3>Nhóm B – AI thao tác trên màn hình</h3><p>Ghi nhận khi AI tương tác với giao diện như người dùng, bao gồm thời gian chờ, lỗi giao diện và các bước cần người can thiệp.</p></article>
<article class="card"><h3>Nhóm C – AI gọi API trực tiếp</h3><p>Đánh giá cách AI hoặc ứng dụng gọi giao diện kết nối thông thường trực tiếp tới hệ thống, nếu có thể thực hiện cùng nghiệp vụ và cùng quyền.</p></article>
<article class="card"><h3>Nhóm D – AI sử dụng MCP</h3><p>Đối chiếu với nhóm C trên cùng hệ thống và cùng phần xử lý phía sau. Khác biệt cần đo là cách AI tìm và gọi công cụ.</p></article>
<article class="card"><h3>Nhóm E – Nền tảng NOVARIACE × TORITECH</h3><p>Ghi nhận phần giá trị tăng thêm từ điều phối công việc, kiểm soát quyền, phê duyệt, nhật ký và vận hành tập trung khi các chức năng này thực sự được bật.</p></article>
<p>So sánh nhóm C và D giúp tách riêng tác động của cách kết nối MCP. So sánh nhóm D và E giúp xem xét giá trị của lớp điều phối và quản trị. Nếu một phương án không thể thực hiện cùng nghiệp vụ, cần ghi rõ không thể so sánh thay vì tạo kết luận thiếu công bằng.</p></div></section>
<section><div class="wrap"><div class="sec-head"><span class="eyebrow">Tình huống cần kiểm tra</span><h2>Đo cả trường hợp bình thường và khi có sự cố</h2></div>
<p>Thử nghiệm cần bao gồm phiên đăng nhập còn hiệu lực, phiên hết hạn, yêu cầu xác minh bổ sung, CAPTCHA, hệ thống nguồn thay đổi cách hiển thị hoặc cấu trúc dữ liệu, kết nối chậm, giới hạn truy cập, xử lý một phần thành công và yêu cầu bị gửi lặp.</p>
<p>Không tìm cách vượt CAPTCHA hoặc cơ chế xác minh. Khi cần OTP, phê duyệt hay xác nhận của người dùng, phải ghi nhận thời gian chờ và phần việc con người thực hiện. Các lượt lỗi và lượt cần can thiệp vẫn phải được tính vào kết quả.</p></div></section>
<section><div class="wrap"><div class="sec-head"><span class="eyebrow">Chỉ số theo dõi</span><h2>Đo thời gian, kết quả đúng và chi phí thực tế</h2></div>
<p>Mỗi đợt đo ghi nhận tổng thời gian hoàn thành, thời gian người dùng thao tác, thời gian AI xử lý, thời gian chờ, số lần thử lại và số lần cần con người can thiệp. Khi có đủ mẫu, báo cáo thêm thời gian trung vị và các mốc phân vị cao.</p>
<p>Kết quả phải được đối chiếu độc lập với hệ thống nguồn. Một lần gọi thành công không đồng nghĩa công việc đã hoàn thành đúng. Cần ghi nhận kết quả sai, thiếu, trùng, xử lý một phần và các trường hợp phải khôi phục.</p>
<p>Chi phí được tính trên mỗi công việc hoàn thành đúng, gồm nhân công, dịch vụ AI, kết nối, hạ tầng, kiểm tra lại, xử lý lỗi và phần chi phí triển khai được phân bổ. Subscription, phí sử dụng theo lượt và khoản vượt hạn mức phải được tách riêng.</p></div></section>
<section><div class="wrap"><div class="sec-head"><span class="eyebrow">Ghi nhận bước đầu</span><h2>Tra cứu C12 – quan sát từ một lượt chạy</h2></div>
<p>Trong một lượt kiểm tra C12 gồm tra cứu tám kỳ và tải một tệp, operator ghi nhận tổng thời gian khoảng 11 giây và khoảng 2.000 token ước tính. Thời gian thành phần gồm đăng nhập lại khoảng 5 giây, tra cứu khoảng 3,2 giây và tải một tệp khoảng 2,9 giây. Một lần gọi ban đầu báo phiên hết hạn trước khi đăng nhập lại.</p>
<p>Token được ước tính từ độ dài dữ liệu, không phải số liệu sử dụng do nhà cung cấp AI báo cáo. Thời gian được tính từ mốc ghi nhận trước và sau mỗi lần gọi, có trừ độ trễ lượt theo phương pháp operator mô tả. Email trong các lượt thử chỉ được đọc; không có email nào được gửi. Tệp PDF được tải riêng bằng công cụ ngoài MCP nên không tính token MCP.</p>
<p><b>Giới hạn:</b> đây là quan sát do operator cung cấp trong một lượt chạy, không phải kết quả kiểm định độc lập, không đủ để tính p50/p95, tỷ lệ thành công dài hạn, uptime hoặc chi phí trên mỗi tác vụ thành công. Các lượt đo tiếp theo sẽ được bổ sung khi có nhật ký và điều kiện đo đầy đủ.</p></div></section>
<section><div class="wrap"><div class="sec-head"><span class="eyebrow">Nguyên tắc công bố</span><h2>Không biến ước tính thành kết quả đo</h2></div>
<p>Mỗi kết quả công bố phải ghi ngày đo, môi trường, hệ thống và phiên bản, số lượt chạy, cách tính, điều kiện truy cập, giới hạn và nguồn dữ liệu. Số liệu do operator cung cấp, ước tính từ độ dài dữ liệu hoặc tài liệu do nhà cung cấp công bố phải được gắn nhãn đúng bản chất.</p>
<p>Chỉ sử dụng tài khoản được ủy quyền và dữ liệu giả lập hoặc dữ liệu đã được phép. Không đưa mật khẩu, mã xác minh, cookie, khóa truy cập hoặc dữ liệu cá nhân vào báo cáo công khai.</p>
<p>Trang giới thiệu giải pháp chỉ dẫn tới trang benchmark này; phương pháp và kết quả đo sẽ được cập nhật tập trung tại đây.</p>
<p><a class="btn btn-ghost btn-sm" href="ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html">Quay lại trang giải pháp</a> <a class="btn btn-ghost btn-sm" href="tai-lieu.html#thu-nghiem-mcp">Tài liệu thử nghiệm và ví dụ tích hợp</a></p></div></section>'''
    return layout("benchmark-danh-gia-hieu-qua-mcp.html", "Benchmark đánh giá hiệu quả kết nối AI", "Phương pháp và ghi nhận đo kiểm khi kết nối AI với phần mềm qua MCP và API.", body, scenes=False)



def p_toritech_mcp():
    body, faq = trang_mcp.noi_dung(sys.modules[__name__])
    url = SITE_URL + trang_mcp.PATH
    ld = [{"@context": "https://schema.org", "@type": "TechArticle", "headline": trang_mcp.TITLE, "description": trang_mcp.DESC, "inLanguage": "vi", "url": url,
           "datePublished": "2026-12-25", "author": {"@type": "Organization", "name": CO["short"], "url": SITE_URL}, "publisher": {"@type": "Organization", "name": CO["legal_name"], "url": SITE_URL}}, faq_ld(faq)]
    return layout(trang_mcp.PATH, trang_mcp.TITLE, trang_mcp.DESC, body, jsonld=ld, scenes=False)


def p_trust():
    pol = "".join(f'<a class="card reveal" style="text-decoration:none" href="{h}"><h3>{t} →</h3><p>{d}</p></a>' for h, t, d in [
        ("chinh-sach-bao-ve-du-lieu-ca-nhan.html", "Bảo vệ dữ liệu cá nhân & sinh trắc học", "Mục đích xử lý, thời hạn lưu video/ảnh, ẩn danh hoá, quy trình tiếp nhận yêu cầu xoá dữ liệu."),
        ("chinh-sach-bao-mat-ai-mcp.html", "Bảo mật & Quản trị AI / MCP", "Phạm vi bảo mật của MCP do TORITECH kiểm soát và ranh giới trách nhiệm với nhà cung cấp AI bên thứ ba."),
        ("mien-tru-trach-nhiem-dich-vu-cong.html", "Miễn trừ trách nhiệm dữ liệu dịch vụ công", "Vai trò trung gian công nghệ; dữ liệu gốc thuộc cổng thông tin chính thức tại thời điểm truy vấn."),
        ("thoa-thuan-xu-ly-du-lieu-dpa.html", "Thỏa thuận xử lý dữ liệu (DPA)", "Trách nhiệm của TORITECH với tư cách bên xử lý dữ liệu cho VMS, SaaS đặt lịch và MCP."),
        ("cam-ket-chat-luong-sla.html", "Cam kết chất lượng dịch vụ (SLA)", "Uptime, thời gian phản hồi sự cố, RTO/RPO, sao lưu và tiêu chuẩn kỹ thuật áp dụng."),
        ("chinh-sach-cookie.html", "Chính sách Cookie", "Website chỉ dùng bộ nhớ trình duyệt thiết yếu, không mã theo dõi quảng cáo."),
    ])
    arch = "".join(f'<div class="card reveal"><div class="num">{i+1}</div><h3>{a}</h3><p>{b}</p></div>' for i, (a, b) in enumerate([
        ("Xác thực kết nối", "Quản lý định danh kết nối và khả năng thu hồi thông tin xác thực theo cấu hình triển khai."),
        ("Phân quyền công cụ", "Giới hạn tool và phạm vi dữ liệu theo quyền được khách hàng cấp; không mặc định cho phép mọi thao tác."),
        ("Tối thiểu hoá dữ liệu", "Chỉ chuyển tiếp những trường dữ liệu cần thiết cho tác vụ và được phép trong luồng tích hợp."),
        ("Bảo vệ thông tin xác thực", "Không đưa mật khẩu, API key hoặc token vào nội dung phản hồi cho mô hình; biện pháp lưu trữ phụ thuộc kiến trúc triển khai."),
        ("Nhật ký và truy vết", "Phạm vi sự kiện được ghi nhận, thời hạn lưu và quyền truy xuất được xác định theo cấu hình và thỏa thuận từng triển khai."),
        ("Phê duyệt thao tác", "Các thao tác có tác động tới hệ thống nguồn có thể được giới hạn hoặc yêu cầu xác nhận theo chính sách khách hàng."),
    ]))
    body = page_hero("Bảo mật &amp; Tuân thủ", "Trust &amp; Governance Center", "Bảo mật &amp; Tuân thủ",
                     "Tài liệu về quản trị dữ liệu và các biện pháp bảo mật thuộc phạm vi TORITECH trực tiếp thiết kế, phát triển hoặc vận hành. Các cam kết kỹ thuật trong mục này tập trung vào lớp MCP, API và connector; không thay thế hoặc bảo đảm thay cho chính sách xử lý dữ liệu của nhà cung cấp mô hình AI bên thứ ba.",
                     video="trust", title="Bảo mật & Tuân thủ – TORITECH") + f'''
<section><div class="wrap stack"><article class="scene scene-static" id="minh-hoa">
<div class="scene-copy"><h3>Kiểm soát bảo mật tại lớp tích hợp MCP</h3>
<div class="ps"><div class="p"><b>Phạm vi kiểm soát</b>MCP Server, API, connector, xác thực, quyền gọi công cụ, dữ liệu được chuyển tiếp và nhật ký do TORITECH trực tiếp quản lý theo từng triển khai.</div><div class="s"><b>Ranh giới tích hợp</b>Khi dữ liệu được gửi tới nhà cung cấp AI để suy luận, chính sách lưu giữ, huấn luyện và xử lý nội bộ của nhà cung cấp đó do điều khoản và cấu hình của họ điều chỉnh; TORITECH không tuyên bố kiểm soát phần này.</div></div>
</div></article></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Kiến trúc bảo mật</span><h2>Nguyên tắc kiểm soát trong phạm vi MCP</h2></div><div class="grid g3">{arch}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Chính sách &amp; văn bản</span><h2>Bộ tài liệu tuân thủ</h2></div><div class="grid g3">{pol}</div></div></section>
<section style="padding-top:0"><div class="wrap grid g2">
<div class="card reveal" id="quyen-chu-the"><h3>Thực hiện quyền của chủ thể dữ liệu</h3><p style="margin-bottom:10px">Công dân có thể yêu cầu xem, chỉnh sửa, xoá, hạn chế xử lý hoặc rút lại sự đồng ý đối với dữ liệu cá nhân.</p>
<ul class="check"><li>Gửi yêu cầu qua hotline/Zalo {CO["hotline"]} hoặc biểu mẫu Liên hệ (chọn “Yêu cầu về dữ liệu cá nhân”)</li><li>Xác minh danh tính người yêu cầu</li><li>Phản hồi trong thời hạn luật định</li><li>Nếu TORITECH là bên xử lý thay cho khách hàng, yêu cầu được chuyển tới bên kiểm soát dữ liệu</li></ul>
<p style="margin-top:12px"><a class="btn btn-dark btn-sm" href="lien-he.html?topic=dulieu">Gửi yêu cầu</a></p></div>
<div class="card reveal" id="bao-cao-lo-hong"><h3>Báo cáo lỗ hổng bảo mật</h3><p style="margin-bottom:10px">Chúng tôi trân trọng các nhà nghiên cứu báo cáo lỗ hổng một cách có trách nhiệm.</p>
<ul class="check"><li>Liên hệ: {email_or(CO["email_security"], "hotline/Zalo " + CO["hotline"])}</li><li>Mô tả lỗ hổng, bước tái hiện, phạm vi ảnh hưởng</li><li>Không truy cập, sửa, xoá dữ liệu của người khác; không tấn công từ chối dịch vụ</li><li>Chúng tôi xác nhận tiếp nhận và thông báo tiến độ xử lý</li></ul></div>
</div></section>{cta_band("Cần bộ hồ sơ tuân thủ cho thẩm định?", "Nhận DPA mẫu, phụ lục SLA, mô tả kiến trúc bảo mật và danh mục tiêu chuẩn kỹ thuật.")}
'''
    return layout("trust-center.html", "Bảo mật & Tuân thủ – Trust Center", "Phạm vi kiểm soát bảo mật của TORITECH đối với MCP, API và connector do TORITECH phát triển hoặc vận hành; tài liệu về dữ liệu cá nhân và tuân thủ.", body)

def p_projects():
    secs, table = [], []
    for k, c in MAIN_CATS.items():
        w, d = cat_cards(k)
        n = sum(1 for x in WORKS + DOCS if x["cat"] == k)
        secs.append(f'''<section id="{k}"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Hạng mục</span><h2><a href="{c["page"]}">{c["name"]}</a></h2><p class="lead">{c["lead"]}</p></div>
<div class="grid g3">{w}{d}</div><p style="margin-top:22px"><a class="btn btn-dark" href="{c["page"]}">Mở hạng mục {c["name"]} →</a></p></div></section>''')
        table += [f'<tr><td><a href="{c["page"]}">{c["name"]}</a></td><td>{x["title"]}</td><td>{x.get("kind", "Công văn / Đề xuất")}</td></tr>' for x in WORKS + DOCS if x["cat"] == k]
    jump = '<div class="filters" role="navigation" aria-label="Hạng mục">' + "".join(f'<a class="tool" href="{c["page"]}">{c["name"]}</a>' for c in MAIN_CATS.values()) + "</div>"
    side = "".join(f'<a href="{c["page"]}">{c["name"]}</a>' for c in CATS.values() if c.get("noindex"))
    body = page_hero("Dự án &amp; Mô hình", "Portfolio", "Dự án &amp; mô hình trình diễn",
                     "Các dự án và mô hình trình diễn của TORITECH, chia theo hạng mục. Mở từng dự án để xem trực tiếp.", extra=jump, title="Dự án & Hồ sơ – TORITECH") + "".join(secs) + f'''
<section><div class="wrap"><div class="prose reveal" style="max-width:none"><h2>Danh mục theo hạng mục</h2><table><thead><tr><th>Hạng mục</th><th>Tên</th><th>Loại</th></tr></thead><tbody>{"".join(table)}</tbody></table>
<p class="meta-line">Dữ liệu trong các dự án trình diễn là dữ liệu mẫu hoặc dữ liệu công khai của cơ sở kinh doanh (địa chỉ, giờ làm việc, hotline); thông tin cá nhân đã được che hoặc thay bằng dữ liệu giả lập.</p>{f'<p class="meta-line">Ngoài các hạng mục giải pháp trên, TORITECH có khu trình diễn giải trí riêng, không thuộc danh mục giải pháp cho cơ quan và doanh nghiệp: {side}.</p>' if side else ''}</div></div></section>{cta_band()}'''
    return layout("du-an.html", "Dự án & Mô hình", "Dự án và mô hình trình diễn của TORITECH theo hạng mục: AI Vision & VMS, Đặt lịch & Điều phối, MCP & AI Agent, Game & Giải trí.", body, scenes=False)


def p_category(k):
    c = CATS[k]
    w, d = cat_cards(k)
    first = next((x for x in WORKS if x["cat"] == k), None)
    sol = f'<a class="btn btn-ghost btn-sm" style="color:#fff;border-color:rgba(255,255,255,.4)" href="{c["solution"]}">Giải pháp {c["name"]} →</a>' if c["solution"] else ""
    others = '<div class="filters" role="navigation" aria-label="Hạng mục khác"><a class="tool" href="du-an.html">Tất cả</a>' + "".join(f'<a class="tool" href="{o["page"]}"{" aria-current=page" if o is c else ""}>{o["name"]}</a>' for o in CATS.values() if o is c or not o.get("noindex")) + "</div>"
    body = page_hero(f'<a href="du-an.html">Dự án</a> / {c["name"]}', "Hạng mục dự án", c["name"], c["lead"], extra=f'<div class="actions" style="margin:14px 0">{sol}</div>{others}', title=f'Dự án {c["name"]} – TORITECH')
    body += f'<section><div class="wrap"><div class="grid g3">{w}</div></div></section>' if w else ""
    body += f'<section id="ho-so" style="background:#eef3fa"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Hồ sơ đề xuất</span><h2>Công văn &amp; đề xuất</h2><p class="lead">Bản tóm tắt; bản đầy đủ cung cấp theo yêu cầu.</p></div><div class="grid g3">{d}</div></div></section>' if d else ""
    items = [{"@type": "ListItem", "position": i + 1, "url": SITE_URL + x["href"], "name": x["title"]} for i, x in enumerate(x for x in WORKS if x["cat"] == k)]
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": f'Dự án {c["name"]}', "url": SITE_URL + c["page"], "mainEntity": {"@type": "ItemList", "itemListElement": items}}]
    return layout(c["page"], f'Dự án {c["name"]}', f'{c["lead"]} Danh sách dự án và mô hình của TORITECH.', body + cta_band(), active="du-an.html", jsonld=ld, scenes=False,
                  og_image=SITE_URL + du_an.img_rel(first) if first else None, noindex=bool(c.get("noindex")))


MCP_LINK = f'<p>Cần cài đặt cho Claude, Claude Code hoặc xem danh sách module dịch vụ công, kế toán, email, Zalo? Xem trang <a href="{trang_mcp.PATH}">TORITECH MCP – Hướng dẫn kết nối và danh sách module</a>.</p>'


def p_docs():
    body = page_hero("Tài liệu tích hợp", "Dành cho đội tích hợp kỹ thuật · ví dụ tham khảo", "Tài liệu kết nối trợ lý AI với phần mềm",
                     "Tài liệu kiến trúc và ví dụ tham khảo cho đội tích hợp. Danh mục module TORITECH MCP chưa mở kết nối công khai. NOVARIACE MCP là endpoint riêng đang hoạt động với OAuth; quyền truy cập được cấp theo phạm vi dịch vụ.", title="Tài liệu kết nối trợ lý AI với phần mềm") + f'''
<section><div class="wrap legal"><aside><b>Mục lục</b><a href="#kien-truc">Kiến trúc hệ thống</a><a href="#api">Kết nối MCP</a><a href="#thu-nghiem-mcp">Tài liệu thử nghiệm MCP/API</a><a href="#dat-lich-api">API đặt lịch</a><a href="#vms-api">Sự kiện VMS</a><a href="#trang-thai">Trạng thái dịch vụ</a><a href="#faq">Câu hỏi thường gặp</a></aside>
<div class="prose">
<h2 id="kien-truc">1. Kiến trúc hệ thống</h2>
<p>Giải pháp kết nối AI gồm trợ lý AI, lớp kết nối và phần mềm nghiệp vụ. Trợ lý AI có thể sử dụng MCP để gọi công cụ hoặc ứng dụng có thể gọi API trực tiếp. Phần mềm nghiệp vụ tiếp tục quản lý dữ liệu riêng và kiểm soát quyền truy cập.</p>
<p>Với hệ thống camera và quản lý video, việc kết nối phụ thuộc thiết bị, luồng hình ảnh và phạm vi triển khai. Với hệ thống đặt lịch, việc kết nối phụ thuộc cấu hình cơ sở, khung giờ, trạng thái đặt chỗ và quyền của từng đối tác.</p>
<h2 id="api">2. Kết nối MCP Server và API chung</h2>
<p><b>Trạng thái:</b> Danh mục module TORITECH MCP chưa mở kết nối công khai. NOVARIACE MCP là endpoint riêng đang hoạt động với OAuth theo xác nhận ngày 27/12/2026; quyền truy cập và hướng dẫn sử dụng phải theo phạm vi được NOVARIACE cấp. Tài liệu trên trang này không phải hướng dẫn cấu hình cho endpoint NOVARIACE.</p>
<p>TORITECH đồng thời cung cấp API chung cho ứng dụng, hệ thống phía máy chủ và đối tác. MCP phù hợp khi trợ lý AI cần tìm và sử dụng công cụ; API phù hợp khi ứng dụng cần kết nối trực tiếp. Hai cách kết nối có thể bổ trợ nhau.</p>
<p>Thông tin xác thực được cấp theo từng khách hàng và phạm vi sử dụng. Không gửi mật khẩu, mã xác minh hoặc khóa truy cập trong cuộc trò chuyện, tài liệu công khai hay ví dụ mã nguồn. Khi nghi ngờ thông tin truy cập bị lộ, cần thu hồi và cấp lại theo quy trình quản trị.</p>
{MCP_LINK}
<h2 id="thu-nghiem-mcp">3. Ví dụ giao thức tham khảo</h2>
<p>Ví dụ dưới đây chỉ minh họa cấu trúc thông điệp, không phải endpoint đang hoạt động. Chỉ thử nghiệm trong môi trường, tài khoản và thời điểm đã được TORITECH xác nhận bằng văn bản.</p>
<h3>Kiểm tra danh sách công cụ MCP</h3>
<pre style="background:#0b1426;color:#e2e8f0;padding:16px;border-radius:12px;white-space:pre-wrap;overflow-wrap:anywhere;overflow-x:hidden;font-size:.85rem">POST /MCP
Content-Type: application/json

{{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{{}}}}

Response (rút gọn):
{{"jsonrpc":"2.0","id":1,"result":{{"tools":[{{"name":"example_tool","description":"Mô tả công cụ được cấp"}}]}}}}</pre>
<p>example_tool là tên minh họa, không phải danh sách công cụ đang được cung cấp. Khi thử nghiệm, chỉ gọi công cụ xuất hiện trong danh sách của tài khoản được cấp quyền.</p>
<h3>Ví dụ gọi API TaskBoard</h3>
<p>API dưới đây là một đường dẫn cụ thể dùng để gửi yêu cầu lên hàng đợi điều phối. Chỉ sử dụng trên môi trường và tài khoản đã được cho phép; không gửi dữ liệu cá nhân hoặc thông tin xác thực thật trong ví dụ.</p>
<pre style="background:#0b1426;color:#e2e8f0;padding:16px;border-radius:12px;white-space:pre-wrap;overflow-wrap:anywhere;overflow-x:hidden;font-size:.85rem">POST API_ENDPOINT_DO_DUOC_CAP_TRONG_HO_SO_KY_THUAT
Content-Type: application/json

{{"requestTitle":"Yêu cầu kiểm tra mẫu","requesterName":"Demo Agent","requestCategory":"OTHER"}}</pre>
<p>Đây là ví dụ rút gọn, không đại diện toàn bộ danh mục API. Trường bắt buộc, xác thực và phản hồi thực tế phải theo tài liệu tích hợp được cấp. Không gửi yêu cầu thử nghiệm vào hệ thống thật nếu chưa được chủ hệ thống chấp thuận.</p>
<p>Không đặt mã nguồn, ví dụ gọi API hoặc dữ liệu thử nghiệm trong trang giới thiệu giải pháp. Kết quả đo hiệu năng được cập nhật tại <a href="benchmark-danh-gia-hieu-qua-mcp.html">trang Benchmark MCP / API</a>.</p>
<h2 id="dat-lich-api">4. API đặt lịch</h2>
<p>Ứng dụng có thể kiểm tra khung giờ còn trống, giữ chỗ, xác nhận, hủy hoặc đổi lịch theo quyền được cấp. Việc ghi nhận lịch sử cập nhật và thời hạn lưu được xác định theo cấu hình hệ thống, phạm vi tích hợp và thỏa thuận với đối tác.</p>
<p>Tài liệu tích hợp đầy đủ và môi trường thử nghiệm được cấp cho đối tác sau khi thống nhất phạm vi và điều kiện kết nối.</p>
<h2 id="vms-api">5. Sự kiện VMS</h2>
<p>Sự kiện từ hệ thống camera có thể được chuyển tới ứng dụng khác theo cấu hình, ví dụ trạng thái thiết bị, cảnh báo khu vực hoặc sự kiện được hệ thống nhận diện. Hình ảnh và nhật ký dùng trong tài liệu minh họa phải được làm mờ hoặc thay bằng dữ liệu giả lập.</p>
<h2 id="trang-thai">6. Trạng thái dịch vụ</h2>
<p>Thông tin vận hành, lịch bảo trì và mức hỗ trợ được xác định theo từng dịch vụ và thỏa thuận với khách hàng. Không suy diễn cam kết của một nhà cung cấp hạ tầng thành cam kết sẵn sàng của toàn bộ giải pháp.</p>
<h2 id="faq">7. Câu hỏi thường gặp</h2>{faq_html(FAQ_HOME[4:7])}
</div></div></section>'''
    return layout("tai-lieu.html", "Tài liệu tích hợp AI với phần mềm và API", "Kiến trúc và ví dụ tham khảo để kết nối trợ lý AI với phần mềm qua MCP hoặc API. Endpoint, quyền truy cập và môi trường thử nghiệm được cấp riêng theo từng dự án.", body, scenes=False)



def entity_table():
    rows = [("Tên doanh nghiệp", CO["legal_name"]), ("Tên viết tắt", CO["short"]), ("Mã số doanh nghiệp / MST", f'{CO["tax_id"]} – cấp ngày {CO["tax_date"]}'),
            ("Người đại diện theo pháp luật", CO["rep"]), ("Địa chỉ trụ sở", CO["address"]), ("Ngành nghề", CO["industries"]),
            ("Hotline / Zalo", CO["hotline"]), ("Email hỗ trợ", CO["email_support"] or "Đang cập nhật"), ("Email bảo vệ dữ liệu", CO["email_dpo"] or "Đang cập nhật")]
    return "<table><tbody>" + "".join(f"<tr><th style='width:34%'>{a}</th><td>{b}</td></tr>" for a, b in rows) + "</tbody></table>"


FAQ_ABOUT = [
    ("TORITECH là công ty gì?", "CÔNG TY TNHH TORITECH là công ty công nghệ tập trung vào Enterprise AI Integration & Automation: kết nối AI với phần mềm và dữ liệu, tự động hóa tác vụ và quy trình, cùng kiến trúc, bảo mật và quản trị AI. AI Vision/VMS và Booking/Orchestration là các năng lực ứng dụng bổ trợ."),
    ("TORITECH phục vụ những ai?", "Ba thị trường trọng tâm là dịch vụ công, hệ thống doanh nghiệp và hoạt động vận hành của doanh nghiệp vừa và nhỏ (SME). Phạm vi triển khai và vai trò của từng bên được xác định theo từng dự án."),
    ("MCP là gì và TORITECH dùng MCP để làm gì?", "MCP (Model Context Protocol) là giao thức kết nối AI với công cụ, dữ liệu và ứng dụng bên ngoài. TORITECH dùng MCP để trợ lý AI tra cứu, tổng hợp, soạn việc trên cổng dịch vụ công, phần mềm kế toán, công cụ văn phòng theo quyền được cấp; lệnh ghi, gửi ra ngoài cần người có thẩm quyền duyệt."),
    ("TTDK có phải ứng dụng của Cục Đăng kiểm Việt Nam không?", "Không. TTDK – Đặt lịch đăng kiểm là nền tảng của doanh nghiệp, giúp chủ xe đặt lịch hẹn tại trung tâm đăng kiểm; việc kiểm định và cấp chứng nhận vẫn do trung tâm đăng kiểm thực hiện. Hãy dùng TTDK qua website ttdk.com.vn hoặc các kênh được công bố tại đó."),
    ("TORITECH có đại diện cơ quan nhà nước không?", "Không. Với dịch vụ công, TORITECH là bên trung gian kết nối kỹ thuật, không đại diện cơ quan nhà nước và không thay đổi kết quả thủ tục. Chi tiết tại trang Miễn trừ trách nhiệm dữ liệu dịch vụ công."),
    ("Làm sao nhận hồ sơ năng lực hoặc đặt lịch demo?", "Gọi hoặc nhắn Zalo 0343 902 960, gửi email chau.nguyen@toritech.vn, hoặc xem bản tóm tắt tại trang Hồ sơ năng lực (có nút In / PDF)."),
]


def p_about():
    what = "".join(f'<a class="card reveal" href="{h}" style="display:block;text-decoration:none;color:inherit"><span class="eyebrow">{e}</span><h3>{t}</h3><p>{d}</p><p style="margin-top:10px;color:var(--acc,#0e7490);font-weight:600">{c} →</p></a>' for h, e, t, d, c in [
        ("ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html", "AI Integration &amp; MCP", "Kết nối AI với phần mềm, dữ liệu và công cụ",
         "Tích hợp trợ lý AI với hệ thống nghiệp vụ qua MCP, API và connector theo phạm vi quyền được cấp. Trang giải pháp mô tả cách tiếp cận; trạng thái từng connector được xác nhận riêng.", "Xem năng lực tích hợp AI"),
        ("du-an-mcp-ai-agent.html", "AI Agent &amp; Workflow Automation", "Tự động hóa tác vụ và quy trình",
         "Thiết kế luồng công việc có bước kiểm tra, phê duyệt và chuyển ngoại lệ cho người phụ trách; mức tự động hóa phụ thuộc tích hợp và kiểm thử từng dự án.", "Xem mô hình AI Agent"),
        ("trust-center.html", "Enterprise AI Architecture, Security &amp; Governance", "Kiến trúc, bảo mật và quản trị AI",
         "Xác định ranh giới hệ thống, luồng dữ liệu, quyền truy cập, giám sát và trách nhiệm giữa TORITECH, khách hàng và nhà cung cấp mô hình AI.", "Xem Trust Center"),
    ])
    live = "".join(f'<div class="card reveal"><span class="eyebrow">{e}</span><h3>{t}</h3><p>{d}</p><p style="margin-top:10px"><a href="{h}" rel="noopener" target="_blank" style="font-weight:600">{lk} ↗</a></p></div>' for e, t, d, h, lk in [
        ("Đang vận hành · Đặt lịch đăng kiểm", "TTDK – Đặt lịch đăng kiểm",
         "Chủ xe chọn trung tâm đăng kiểm, ngày giờ phù hợp và nhận nhắc hẹn; kết nối nhiều trung tâm đăng kiểm trên cả nước. Có ứng dụng TTDK và mini app trên Zalo (ra mắt tháng 6/2023 theo báo Người Đô Thị).",
         "https://ttdk.com.vn/", "ttdk.com.vn"),
        ("Đang vận hành · Giao thông số", "TAMOVE – Nền tảng giao thông số",
         "Gom các tiện ích cho chủ xe vào một nơi: đặt lịch đăng kiểm, bảo hiểm điện tử và hỗ trợ cứu hộ 24/7.",
         "https://tamove.vn/", "tamove.vn"),
    ])
    vals = "".join(f'<div class="card reveal"><h3>{a}</h3><p>{b}</p></div>' for a, b in [
        ("Thực chiến", "Giải pháp xuất phát từ bài toán vận hành thật: ùn tắc đăng kiểm, văn thư xử phạt, thao tác dịch vụ công lặp lại."),
        ("An toàn theo thiết kế", "Yêu cầu bảo vệ dữ liệu, phân quyền và khả năng ghi nhật ký được xác định từ giai đoạn thiết kế theo từng triển khai."),
        ("Mở và tương thích", "Dùng chuẩn mở (ONVIF, RTSP, MCP, REST) để khách hàng không bị khoá chặt vào một nhà cung cấp. MCP (Model Context Protocol) là giao thức kết nối AI với công cụ, dữ liệu và ứng dụng bên ngoài."),
    ])
    body = page_hero("Về chúng tôi", "Về TORITECH", 'TORITECH kết nối AI với phần mềm và tự động hóa quy trình',
                     "TORITECH kết nối AI với phần mềm và dữ liệu, tự động hóa tác vụ và quy trình, đồng thời xây dựng kiến trúc, bảo mật và quản trị AI. AI Vision/VMS, TTDK và TAMOVE là các năng lực ứng dụng và nền tảng bổ trợ.",
                     extra='<div class="actions" style="margin-top:18px"><a class="btn btn-primary btn-sm" href="lien-he.html?topic=demo">Liên hệ tư vấn</a> <a class="btn btn-ghost btn-sm" href="ho-so-nang-luc.html">Xem hồ sơ năng lực</a></div>',
                     title="Về TORITECH") + f'''
<section><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">TORITECH làm gì, cho ai</span><h2>Ba năng lực cốt lõi</h2></div><div class="grid g3">{what}</div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Sản phẩm đang vận hành</span><h2>Nền tảng người dân và doanh nghiệp đang dùng</h2></div><div class="grid g2">{live}</div>
<p class="meta-line" style="margin-top:14px">TTDK và TAMOVE là nền tảng của doanh nghiệp, không phải ứng dụng của Cục Đăng kiểm Việt Nam hay cơ quan nhà nước. Việc kiểm định và cấp chứng nhận do trung tâm đăng kiểm thực hiện.</p></div></section>
<section style="padding-top:0"><div class="wrap" style="max-width:960px"><div class="sec-head reveal"><span class="eyebrow">Bối cảnh</span><h2>Vì sao chúng tôi làm nền tảng đặt lịch đăng kiểm</h2></div>
<div class="prose"><p>Cuối năm 2022 đến đầu năm 2023, ngành đăng kiểm rơi vào khủng hoảng: nhiều trung tâm tạm đóng cửa phục vụ điều tra, chủ xe xếp hàng từ rạng sáng, có nơi chờ nhiều ngày. Theo VnExpress (13/3/2023), tính đến 12/3/2023 có 52 trung tâm tạm đóng cửa; Hà Nội còn 6/31 trung tâm mở cửa với năng lực kiểm định khoảng 14%, TP HCM duy trì 10/19 trung tâm, đáp ứng 49% nhu cầu.</p>
<p>Khi năng lực kiểm định bị giới hạn, cách phân bổ chỗ trở thành vấn đề chính: đặt lịch hẹn trước giúp chủ xe biết giờ đến, giúp trung tâm điều tiết lượng xe theo năng lực thật thay cho hàng chờ ngoài cổng. Đó là bài toán TTDK được xây dựng để giải.</p>
<p class="meta-line">Nguồn: <a href="https://vnexpress.net/khung-hoang-dang-kiem-4579502.html" rel="noopener" target="_blank">VnExpress – Khủng hoảng đăng kiểm (13/3/2023)</a>.</p></div></div></section>
<section style="padding-top:0"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Nguyên tắc</span><h2>Cách chúng tôi làm việc</h2></div><div class="grid g3">{vals}</div></div></section>
<section style="padding-top:0"><div class="wrap legal"><aside><b>Nội dung</b><a href="#phap-nhan">Thông tin pháp nhân</a><a href="#nang-luc">Năng lực &amp; mốc chính</a><a href="#vai-tro">Vai trò và giới hạn</a><a href="#hoi-dap">Hỏi – đáp</a><a href="#lien-he">Liên hệ</a></aside>
<div class="prose"><h2 id="phap-nhan">Thông tin pháp nhân</h2>{entity_table()}
<p class="meta-line">Thông tin công bố theo quy định về thương mại điện tử (Luật Thương mại điện tử số 122/2025/QH15 và văn bản hướng dẫn).</p>
<h2 id="nang-luc">Năng lực</h2><ul>
<li><b>Đang vận hành:</b> TTDK – nền tảng đặt lịch đăng kiểm ô tô kết nối nhiều trung tâm đăng kiểm trên cả nước (<a href="https://ttdk.com.vn/" rel="noopener" target="_blank">ttdk.com.vn</a>), có mini app trên Zalo từ tháng 6/2023 – xem thêm <a href="du-an-dat-lich.html">các dự án đặt lịch &amp; điều phối</a>.</li>
<li><b>Đang vận hành:</b> TAMOVE – nền tảng giao thông số cho chủ xe (<a href="https://tamove.vn/" rel="noopener" target="_blank">tamove.vn</a>).</li>
<li><b>Định hướng tích hợp:</b> các kênh thanh toán và ví điện tử như MoMo, ZaloPay; tình trạng hợp tác và phạm vi kết nối được xác nhận theo từng dự án, không mặc định là quan hệ đối tác đã ký kết.</li>
<li><b>Đã xây dựng:</b> connector kết nối AI với dịch vụ công (BHXH) và công cụ văn phòng – xem <a href="du-an/dvc-connector-ai.html">DVC Connector</a>.</li>
<li><b>Mô hình đề xuất:</b> kiến trúc dữ liệu đăng kiểm và giám sát camera cho cấp tỉnh/thành – xem <a href="du-an/kien-truc-du-lieu-dang-kiem.html">mô hình kiến trúc dữ liệu đăng kiểm</a>.</li></ul>
<p class="meta-line">Các trang dự án là mô hình trình diễn, dữ liệu mẫu hoặc giả lập, trừ khi ghi rõ khác.</p>
<h3>Mốc chính</h3><ul>
<li><b>10/2022 – 3/2023:</b> khủng hoảng đăng kiểm; nhu cầu đặt lịch trước để tránh xếp hàng tăng mạnh.</li>
<li><b>31/10/2022:</b> CÔNG TY TNHH TORITECH được cấp mã số doanh nghiệp 0317545179.</li>
<li><b>6/2023:</b> mini app TTDK Đặt lịch đăng kiểm ra mắt trên Zalo (<a href="https://nguoidothi.net.vn/tu-nay-co-the-gia-han-dat-lich-dang-kiem-phuong-tien-nhanh-chong-tren-zalo-39994.html" rel="noopener" target="_blank">Người Đô Thị, 26/6/2023</a>).</li>
<li><b>2026:</b> mở rộng sang kết nối trợ lý AI với dịch vụ công, phần mềm kế toán và công cụ văn phòng (MCP).</li></ul>
<p><a class="btn btn-dark" href="ho-so-nang-luc.html">Xem hồ sơ năng lực</a></p>
<h2 id="vai-tro">Vai trò và giới hạn</h2><ul>
<li>Với dịch vụ công, TORITECH là bên trung gian kết nối kỹ thuật, không đại diện cơ quan nhà nước – xem <a href="mien-tru-trach-nhiem-dich-vu-cong.html">Miễn trừ trách nhiệm dữ liệu dịch vụ công</a>.</li>
<li>Trợ lý AI chỉ thao tác trong phạm vi quyền được cấp; lệnh ghi, sửa, xoá, gửi ra ngoài cần người có thẩm quyền duyệt – xem <a href="chinh-sach-bao-mat-ai-mcp.html">Chính sách bảo mật AI &amp; MCP</a>.</li>
<li>Danh mục tích hợp trên website thể hiện khả năng kỹ thuật, không phải danh sách đối tác đã ký kết.</li></ul>
<h2 id="hoi-dap">Hỏi – đáp</h2>{faq_html(FAQ_ABOUT)}
<h2 id="lien-he">Liên hệ</h2><p>Hotline/Zalo: <a href="tel:{CO["hotline_tel"]}">{CO["hotline"]}</a> · Trụ sở: {CO["address"]}</p>
<p>Yêu cầu về dữ liệu cá nhân và báo cáo bảo mật hiện nhận qua cùng hộp thư {CO["email_dpo"]}; ghi rõ chủ đề "Yêu cầu về dữ liệu cá nhân" hoặc "Báo cáo bảo mật" để được chuyển đúng người xử lý – <a href="lien-he.html?topic=dulieu">gửi yêu cầu về dữ liệu cá nhân</a>.</p><p><a class="btn btn-primary" href="lien-he.html">Gửi yêu cầu tư vấn</a></p></div></div></section>'''
    return layout("ve-chung-toi.html", "Về chúng tôi – Kết nối AI và tự động hóa quy trình",
                  "TORITECH kết nối trợ lý AI với phần mềm, dữ liệu và công cụ; tự động hóa tác vụ, đồng thời phát triển AI Vision/VMS, TTDK và TAMOVE cho doanh nghiệp và cơ quan quản lý.",
                  body, scenes=False, jsonld=[faq_ld(FAQ_ABOUT), {"@context": "https://schema.org", "@type": "AboutPage", "url": SITE_URL + "ve-chung-toi.html", "name": "Về TORITECH",
                  "about": {"@type": "Organization", "name": CO["short"], "legalName": CO["legal_name"], "taxID": CO["tax_id"], "url": SITE_URL},
                  "mentions": [{"@type": "WebSite", "name": "TTDK – Đặt lịch đăng kiểm", "url": "https://ttdk.com.vn/"}, {"@type": "WebSite", "name": "TAMOVE – Nền tảng giao thông số", "url": "https://tamove.vn/"}]}])


def p_profile():
    prod = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in [
        ("AI Camera Vision & VMS", "Phân tích video thời gian thực, quản lý camera/đầu ghi, cảnh báo và báo cáo; phạm vi thiết bị, chức năng và tích hợp được xác định theo từng dự án.", "Sở/ngành, cơ sở đăng kiểm, trung tâm vận hành"),
        ("Nền tảng Đặt lịch & Điều phối", "Nền tảng đang vận hành qua TTDK/TAMOVE; các kênh thanh toán, thông báo và kết nối đối tác phụ thuộc phạm vi triển khai.", "Trung tâm đăng kiểm, kiểm định khí thải, dịch vụ công"),
        ("Kết nối AI với dịch vụ công (MCP)", "Connector C12 BHXH đã được xây dựng ở dạng demo; danh mục module TORITECH MCP chưa mở kết nối công khai. Quyền và phạm vi thử nghiệm được cấp riêng.", "Doanh nghiệp, kế toán dịch vụ, đại lý"),
        ("Kết nối AI với phần mềm doanh nghiệp (MCP)", "Mô hình tích hợp AI với ERP, CRM, kế toán, thuế và kho vận theo dự án; không phải danh mục module TORITECH đang mở công khai.", "Doanh nghiệp vừa và lớn"),
        ("Trợ lý AI cho nhân viên / Văn thư số", "Mô hình tự động hóa tác vụ lặp lại, số hóa và chuẩn bị thông báo; thao tác gửi hoặc cập nhật cần quyền và phê duyệt theo quy trình.", "Cơ quan, đơn vị hành chính"),
    ])
    std = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in [
        ("Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15; Nghị định 356/2025/NĐ-CP", "Xử lý dữ liệu cá nhân, dữ liệu nhạy cảm (hình ảnh, CCCD, biển số)"),
        ("Luật Dữ liệu số 60/2024/QH15", "Quản trị, chia sẻ dữ liệu số"),
        ("Luật Giao dịch điện tử số 20/2023/QH15", "Văn bản, chữ ký, thông báo điện tử"),
        ("Luật Thương mại điện tử số 122/2025/QH15", "Công bố thông tin trên website, giao dịch trực tuyến"),
        ("QCVN 103:2024/BGTVT", "Cơ sở vật chất kỹ thuật, vị trí cơ sở đăng kiểm (hình ảnh giám sát)"),
        ("ONVIF Profile S/T, RTSP", "Kết nối camera IP, đầu ghi NVR đa hãng"),
        ("Model Context Protocol (MCP)", "Giao thức kết nối AI với công cụ, dữ liệu và ứng dụng bên ngoài"),
        ("OAuth 2.0, TLS", "Xác thực, mã hoá kênh truyền"),
    ])
    body = page_hero("Hồ sơ năng lực", "Dành cho cơ quan quản lý &amp; đối tác hạ tầng", "Năng lực triển khai giải pháp số và AI",
                     "Tài liệu tham chiếu để thẩm định pháp nhân, năng lực AI Vision/VMS, nền tảng đặt lịch, kết nối AI với phần mềm, mô hình triển khai và tiêu chuẩn áp dụng. Bấm “In / PDF” để lưu thành tệp PDF.", title="Hồ sơ năng lực TORITECH") + f'''
<section><div class="wrap">
<div class="prose" style="max-width:none"><h2>Ba nhóm năng lực cốt lõi</h2></div>
<div class="grid g3">
  <article class="card"><span class="eyebrow">01 · AI Integration</span><h3>Kết nối AI và tự động hóa</h3><p>Kết nối trợ lý AI với phần mềm, dữ liệu và quy trình qua MCP/API. Endpoint, quyền truy cập và module được xác nhận theo từng dự án; danh mục TORITECH MCP chưa mở công khai.</p></article>
  <article class="card"><span class="eyebrow">02 · AI Vision / VMS</span><h3>Phân tích video và điều hành</h3><p>Phân tích video, phát hiện sự kiện, cảnh báo và báo cáo. Thiết bị, chức năng, nguồn dữ liệu và chỉ tiêu vận hành được xác định theo phạm vi dự án.</p></article>
  <article class="card"><span class="eyebrow">03 · Mobility Platforms</span><h3>TTDK và TAMOVE</h3><p>Nền tảng đang vận hành phục vụ đặt lịch và dịch vụ liên quan đến phương tiện. Kênh thanh toán, thông báo và kết nối đối tác phụ thuộc thỏa thuận từng dịch vụ.</p></article>
</div>
<div class="card" style="margin-top:18px"><b>Lớp quản trị xuyên suốt</b><p>Phân quyền, quyền sở hữu dữ liệu, nhật ký, vị trí lưu trữ, nhà cung cấp phụ, thời hạn lưu và SLA/DPA được xác định theo từng triển khai; không mặc định giống nhau cho mọi sản phẩm.</p></div>
</div></section>
<section><div class="wrap"><div class="prose" style="max-width:none">
<h2>1. Thông tin pháp nhân</h2>{entity_table()}
<h2>2. Danh mục sản phẩm</h2><table><thead><tr><th>Sản phẩm</th><th>Chức năng chính</th><th>Đối tượng</th></tr></thead><tbody>{prod}</tbody></table>
<h2>3. Mô hình triển khai</h2><table><thead><tr><th>Mô hình</th><th>Phù hợp</th></tr></thead><tbody>
<tr><td>SaaS / Cloud</td><td>Có thể xem xét theo từng dịch vụ; vị trí lưu trữ và nhà cung cấp hạ tầng phải được ghi trong hợp đồng/phụ lục.</td></tr><tr><td>Private Cloud</td><td>Phương án cho khách hàng có yêu cầu hạ tầng riêng; cần thẩm định kỹ thuật và thống nhất phạm vi.</td></tr><tr><td>On-Premise</td><td>Chỉ áp dụng khi kiến trúc và điều kiện vận hành được xác nhận; không mặc định mọi dịch vụ đều sẵn sàng hoặc dữ liệu luôn nằm trong hạ tầng nội bộ.</td></tr></tbody></table><p class="meta-line">Các mô hình trên là phương án tham chiếu, không phải cam kết mọi sản phẩm có đủ ba cách triển khai. Vị trí dữ liệu, bên xử lý phụ, biện pháp bảo mật và SLA được xác định theo từng dịch vụ.</p>
<h2>4. Tiêu chuẩn &amp; căn cứ áp dụng</h2><table><thead><tr><th>Văn bản / tiêu chuẩn</th><th>Phạm vi</th></tr></thead><tbody>{std}</tbody></table>
<h2>5. Dự án, mô hình và bản trình diễn</h2><p class="meta-line">Phân loại bên dưới mô tả dạng tài liệu/artefact, không đồng nghĩa dự án đang vận hành hoặc connector đã mở công khai. Xem từng trang để biết phạm vi và trạng thái cụ thể.</p><ul>{"".join(f"<li><span class='eyebrow'>{w.get('kind', 'Tài liệu')}</span> <a href='{w['href']}'><b>{w['title']}</b></a></li>" for w in PUBLIC + DOCS)}</ul>
<h2>6. Bộ tài liệu tuân thủ</h2><ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in LEGAL_LINKS)}</ul>
<div class="note">Hợp đồng, phụ lục SLA, DPA và hồ sơ pháp lý (giấy chứng nhận đăng ký doanh nghiệp…) được cung cấp bản chính thức khi có yêu cầu thẩm định.</div>
</div></div></section>{cta_band("Cần trao đổi trực tiếp với kỹ sư giải pháp?", "Chúng tôi sẵn sàng trình bày kiến trúc và demo trên hạ tầng thử nghiệm của đơn vị.")}'''
    return layout("ho-so-nang-luc.html", "Hồ sơ năng lực – Giải pháp số và AI", "Hồ sơ năng lực TORITECH: pháp nhân, AI Vision/VMS, nền tảng đặt lịch, kết nối AI với phần mềm, mô hình triển khai và tiêu chuẩn áp dụng.", body, scenes=False)


def p_contact():
    em = CO["email_support"]
    body = page_hero("Liên hệ", "Liên hệ tư vấn", "Đặt lịch Demo &amp; Liên hệ tư vấn",
                     "Gửi email hoặc gọi/Zalo trực tiếp cho kỹ sư giải pháp. Chúng tôi phản hồi trong giờ làm việc.", title="Liên hệ TORITECH") + f'''
<section><div class="wrap grid g3" style="align-items:stretch">
<a class="card contact-ch reveal" id="ct-email" href="mailto:{em}?subject=Li%C3%AAn%20h%E1%BB%87%20t%C6%B0%20v%E1%BA%A5n%20TORITECH"><span class="eyebrow">Email</span><h3>{em}</h3><p>Mô tả ngắn bài toán, quy mô, thời gian mong muốn. Có thể đính kèm tài liệu.</p><span class="btn btn-primary btn-sm">Gửi email →</span></a>
<a class="card contact-ch reveal" href="tel:{CO["hotline_tel"]}"><span class="eyebrow">Điện thoại</span><h3>{CO["hotline"]}</h3><p>Gọi trực tiếp trong giờ làm việc để đặt lịch demo hoặc trao đổi nhanh.</p><span class="btn btn-dark btn-sm">Gọi ngay →</span></a>
<a class="card contact-ch reveal" href="https://zalo.me/{CO["zalo"]}" rel="noopener" target="_blank"><span class="eyebrow">Zalo</span><h3>{CO["hotline"]}</h3><p>Nhắn Zalo để gửi hình ảnh, tài liệu hoặc hẹn lịch gọi video.</p><span class="btn btn-ghost btn-sm">Nhắn Zalo →</span></a>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="card"><h3>Thông tin pháp nhân</h3><div class="prose" style="padding:0;border:0">{entity_table()}</div></div></div></section>
<script>(function(){{var T={{demo:"Đặt lịch Demo giải pháp",vision:"Tư vấn AI Camera Vision & VMS",booking:"Tư vấn nền tảng đặt lịch",mcp:"Tư vấn kết nối AI với phần mềm (MCP)",hoso:"Yêu cầu hồ sơ năng lực",dulieu:"Yêu cầu về dữ liệu cá nhân"}};var t=new URLSearchParams(location.search).get("topic");if(t&&T[t]){{var a=document.getElementById("ct-email");a.href="mailto:{em}?subject="+encodeURIComponent(T[t]+" – TORITECH");}}}})();</script>'''
    return layout("lien-he.html", "Liên hệ tư vấn & Đặt lịch Demo", f"Liên hệ TORITECH qua email {em} hoặc hotline/Zalo {CO['hotline']} để đặt lịch demo camera AI, nền tảng đặt lịch, kết nối AI với phần mềm.", body, scenes=False)


def p_legal(path, title, desc, sections, intro):
    toc = "".join(f'<a href="#s{i+1}">{i+1}. {h}</a>' for i, (h, _) in enumerate(sections))
    secs = "".join(f'<h2 id="s{i+1}">{i+1}. {h}</h2>{c}' for i, (h, c) in enumerate(sections))
    body = page_hero("Pháp lý / " + title, "Pháp lý &amp; Chính sách", title, intro, title=title) + f'''
<section><div class="wrap legal"><aside><b>Mục lục</b>{toc}<hr style="border:0;border-top:1px solid #e2e8f0;margin:12px 0">{legal_nav(path)}</aside>
<div class="prose"><p class="meta-line">Phiên bản {legal.PHIEN_BAN.get(path, (VERSION, EFFECTIVE))[0]} · Hiệu lực từ {legal.PHIEN_BAN.get(path, (VERSION, EFFECTIVE))[1]} · {("Mẫu điều khoản; phạm vi dịch vụ, dữ liệu, hệ thống lưu trữ và bên xử lý phụ phải được điền, xác nhận tại phụ lục trước khi ký." if path == "thoa-thuan-xu-ly-du-lieu-dpa.html" else "Áp dụng đối với thành phần MCP/API/connector do " + CO["legal_name"] + " trực tiếp thiết kế, phát triển hoặc vận hành trong phạm vi dịch vụ được thỏa thuận." if path == "chinh-sach-bao-mat-ai-mcp.html" else "Áp dụng cho website và dịch vụ của " + CO["legal_name"])}</p>{secs}
<div class="note">Trường hợp hợp đồng hoặc phụ lục đã ký với khách hàng có quy định khác, quy định trong hợp đồng được ưu tiên áp dụng.</div></div></div></section>'''
    return layout(path, title, desc, body, scenes=False)


def p_404():
    body = '<section class="dark page-hero" style="min-height:50vh"><div class="wrap"><span class="eyebrow">404</span><h1>Không tìm thấy trang</h1><p class="lead">Đường dẫn có thể đã thay đổi. Quay lại trang chủ hoặc xem các giải pháp.</p><div class="actions"><a class="btn btn-primary" href="./">Về trang chủ</a><a class="btn btn-ghost" href="du-an.html">Dự án &amp; Hồ sơ</a></div></div></section>'
    # Trang 404 không lập chỉ mục, không canonical (được phục vụ ở mọi đường dẫn không tồn tại)
    html = layout("404.html", "Không tìm thấy trang", "Trang không tồn tại.", body, scenes=False, noindex=True, canonical=False)
    # 404 có thể được phục vụ ở đường dẫn con → dùng base tuyệt đối
    return html.replace("<head>\n", f'<head>\n<base href="{SITE_URL}">\n', 1)


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    return path


# Cho phép rõ ràng bot tìm kiếm và bot AI (tìm kiếm, trích dẫn). Lưu ý: tường lửa/CDN phải không chặn các bot này.
AI_BOTS = ["Googlebot", "Bingbot", "Google-Extended", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot",
           "Claude-User", "PerplexityBot", "Perplexity-User", "Applebot", "Applebot-Extended", "CCBot", "DuckDuckBot", "coccocbot-web"]
# /cdn-cgi/: đường dẫn do Cloudflare tự sinh (vd. /cdn-cgi/l/email-protection khi bật Email Obfuscation) – không phải trang
# của site; để bot thu thập sẽ thành lỗi "Duplicate without user-selected canonical" trên Search Console.
ROBOTS = ("# robots.txt – TORITECH (sinh bởi tools/build.py)\n# Bản đồ năng lực cho AI: {site}llms.txt\n\n"
          + "".join(f"User-agent: {b}\n" for b in AI_BOTS) + "Allow: /\nDisallow: /cdn-cgi/\n\n"
          + "User-agent: *\nAllow: /\nDisallow: /cdn-cgi/\n\nSitemap: {site}sitemap.xml\n")


SITE_REDIRECTS = {"mcp.html": "ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html"}  # 20/12/2026: URL tối thiểu 5 từ, khớp tiêu đề


def main():
    du_an.ensure_images(WORKS)
    pages = {
        "index.html": p_index(), "ai-vision-vms.html": p_vision(), "dat-lich.html": p_booking(), "ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html": p_mcp(),
        "benchmark-danh-gia-hieu-qua-mcp.html": p_benchmark(),
        trang_mcp.PATH: p_toritech_mcp(), "trust-center.html": p_trust(), "du-an.html": p_projects(), "tai-lieu.html": p_docs(), "ve-chung-toi.html": p_about(),
        "ho-so-nang-luc.html": p_profile(), "lien-he.html": p_contact(), "404.html": p_404(),
    }
    for path, title, desc, intro, sections in legal.pages(CO):
        pages[path] = p_legal(path, title, desc, sections, intro)
    for k in CATS:
        pages[CATS[k]["page"]] = p_category(k)
    for p, c in pages.items():
        write(p, c)
    du_an.inject_chrome(WORKS, DOCS, CATS, CO, SITE_URL, LOGO)
    du_an.write_redirects(WORKS, SITE_URL)
    # Trang site đổi URL (đường dẫn cũ -> mới): sinh trang chuyển hướng để giữ link đã chia sẻ và chỉ mục Google.
    for old, new in SITE_REDIRECTS.items():
        url = SITE_URL + new
        write(old, f'''<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><title>Đã chuyển trang | TORITECH</title>
<link rel="canonical" href="{url}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url={url}">
</head><body><p>Trang đã chuyển tới <a href="{url}">{url}</a>.</p><script>location.replace("{url}"+location.hash)</script></body></html>
''')

    # sitemap / robots / llms.txt
    hidden = {c["page"] for c in CATS.values() if c.get("noindex")}
    urls = [p for p in pages if p != "404.html" and p not in hidden] + [w["href"] for w in PUBLIC]
    # Không ghi <lastmod>: ngày cố định cho mọi trang là tín hiệu sai; Google bỏ qua lastmod không chính xác.
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{SITE_URL}{'' if u == 'index.html' else u}</loc></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", sm)
    write("robots.txt", ROBOTS.format(site=SITE_URL))
    llms = f"""# TORITECH

> {CO["legal_name"]} (MST {CO["tax_id"]}) cung cấp hạ tầng thị giác máy tính (AI Camera Vision & VMS), nền tảng đặt lịch hẹn & điều phối dịch vụ quy mô lớn, và công cụ kết nối AI với phần mềm, dữ liệu (MCP – Model Context Protocol, giao thức kết nối AI với công cụ, dữ liệu và ứng dụng bên ngoài) cho cơ quan quản lý (B2G), doanh nghiệp (B2B) và người dân (B2C) tại Việt Nam.

Liên hệ: hotline/Zalo {CO["hotline"]} · Email: {CO["email_support"]} · Trụ sở: {CO["address"]}
Đầu mối bảo vệ dữ liệu cá nhân: {CO["email_dpo"] or CO["email_support"]} · Báo cáo bảo mật: {CO["email_security"] or CO["email_support"]}

Lưu ý phạm vi: danh mục tích hợp (ngân hàng, ví điện tử, cổng dịch vụ công…) thể hiện khả năng kỹ thuật, không phải danh sách đối tác đã ký kết. Các dự án dưới đây là mô hình trình diễn, dữ liệu mẫu hoặc giả lập.

## Giải pháp
- [AI Camera Vision & VMS]({SITE_URL}ai-vision-vms.html): phân tích video thời gian thực, quản lý tập trung camera/đầu ghi (ONVIF/RTSP), cảnh báo, báo cáo.
- [Nền tảng Đặt lịch & Điều phối]({SITE_URL}dat-lich.html): bộ đếm slot chung chịu tải cao, đa kênh qua ngân hàng/ví điện tử, thông báo, thanh toán, đối soát ký số.
- [Kết nối AI với phần mềm và dữ liệu (MCP)]({SITE_URL}ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html): AI cho dịch vụ công, phần mềm doanh nghiệp và trợ lý AI cho nhân viên. Biện pháp xác thực, phân quyền, nhật ký, phê duyệt và phạm vi xử lý dữ liệu được xác định theo từng triển khai; không đại diện chính sách lưu giữ/huấn luyện của nhà cung cấp AI bên thứ ba.

## Tin cậy & pháp lý
- [Trust Center]({SITE_URL}trust-center.html)
""" + "".join(f"- [{t}]({SITE_URL}{h})\n" for h, t in LEGAL_LINKS) + f"""
## Tài nguyên
- [{trang_mcp.TITLE}]({SITE_URL}{trang_mcp.PATH}): {trang_mcp.DESC}
- [Tài liệu kỹ thuật]({SITE_URL}tai-lieu.html)
- [Hồ sơ năng lực & tiêu chuẩn kỹ thuật]({SITE_URL}ho-so-nang-luc.html)
- [Dự án & mô hình]({SITE_URL}du-an.html)
""" + "".join(f"  - [{w['title']}]({SITE_URL}{w['href']}): {w['desc']}\n" for w in PUBLIC)
    write("llms.txt", llms)
    write(".nojekyll", "")
    print("Built", len(pages), "pages")


if __name__ == "__main__":
    main()
