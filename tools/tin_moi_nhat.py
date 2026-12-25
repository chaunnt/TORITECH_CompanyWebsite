# -*- coding: utf-8 -*-
"""Mục "Tin tức mới nhất" trên trang chủ – tự cập nhật khi có bài mới.

Nguồn: tools/projects.json (mục works). Bài có trường "date" (YYYY-MM-DD, giờ Việt Nam) được xếp mới nhất trước;
cùng ngày thì bài thêm sau đứng trước. tools/add_work.py tự ghi "date" = ngày thêm bài, nên chỉ cần:
    python3 tools/add_work.py ...   rồi   python3 tools/build.py
là bài mới lên trang chủ. build.py gọi render() trong p_index().

Kiểm tra nhanh danh sách sẽ hiện:  python3 tools/tin_moi_nhat.py
"""
import json
import os
from html import escape

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SO_TIN = 6


def latest(works, public_cats, n=SO_TIN):
    items = [(w.get("date", ""), i, w) for i, w in enumerate(works) if w.get("date") and w.get("cat") in public_cats]
    items.sort(key=lambda x: (x[0], x[1]), reverse=True)
    return [w for _, _, w in items[:n]]


def ngay_vn(iso):
    y, m, d = iso.split("-")
    return f"{d}/{m}/{y}"


def render(works, cats, n=SO_TIN):
    """Trả về khối HTML tĩnh (chữ có sẵn trong HTML, không cần JavaScript)."""
    public = {k for k, c in cats.items() if not c.get("noindex")}
    news = latest(works, public, n)
    if not news:
        return ""
    cards = []
    for w in news:
        c = cats[w["cat"]]
        cards.append(
            f'<article class="card reveal"><span class="eyebrow">{escape(c["name"])} · <time datetime="{w["date"]}">{ngay_vn(w["date"])}</time></span>'
            f'<h3><a href="{w["href"]}">{escape(w["title"])}</a></h3><p>{escape(w.get("meta_desc") or w["desc"])[:220]}</p>'
            f'<a class="more" href="{w["href"]}">Đọc bài →</a></article>')
    return ('<section id="tin-moi-nhat" style="padding-top:0"><div class="wrap"><div class="sec-head reveal"><span class="eyebrow">Tin tức mới nhất</span>'
            '<h2>Bài viết và dự án mới đăng</h2><p class="lead">Danh sách tự cập nhật mỗi khi có bài mới trên website.</p></div>'
            f'<div class="grid g3">{"".join(cards)}</div><p style="margin-top:22px"><a class="btn btn-dark" href="du-an.html">Xem tất cả dự án →</a></p></div></section>')


if __name__ == "__main__":
    d = json.load(open(os.path.join(ROOT, "tools", "projects.json"), encoding="utf-8"))
    for w in latest(d["works"], {"vision", "booking", "mcp"}):
        print(w["date"], w["href"], "-", w["title"])
