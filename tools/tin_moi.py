# -*- coding: utf-8 -*-
"""Khối "Bài viết mới nhất" trên trang chủ, lấy từ tools/projects.json (trường "date").

python3 tools/tin_moi.py     # chỉ cập nhật khối tin trong index.html, không build lại site

build.py gọi khoi_tin() khi sinh trang chủ; workflow deploy chạy lại script này trước khi đăng,
nên bài mới có trong projects.json luôn lên trang chủ. Chỉ dùng thư viện chuẩn của Python.
"""
import os
import re
import sys
from html import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import du_an  # noqa: E402

MO, DONG = "<!-- toritech:tin-moi -->", "<!-- /toritech:tin-moi -->"
SO_BAI = 6


def bai_moi(works, n=SO_BAI):
    co_ngay = [(w["date"], i, w) for i, w in enumerate(works) if w.get("date")]
    return [w for _, _, w in sorted(co_ngay, key=lambda x: x[:2], reverse=True)[:n]]


def _the(w, cats):
    y, m, d = w["date"].split("-")
    c = cats[w["cat"]]
    anh = du_an.thumb_rel(w)
    img = (f'<img src="{anh}" alt="Ảnh trang {escape(w["title"])}" loading="lazy" decoding="async" width="640" height="336">'
           if os.path.exists(os.path.join(du_an.ROOT, anh)) else "")
    return (f'<article class="work" data-cat="{w["cat"]}"><a class="thumb" href="{w["href"]}"><span class="tag {c["cls"]}">{escape(c["name"])}</span>{img}</a>'
            f'<div class="body"><time class="meta-line" datetime="{w["date"]}">{d}/{m}/{y}</time><h3><a href="{w["href"]}">{escape(w["title"])}</a></h3>'
            f'<p>{escape(du_an.meta_desc(w.get("meta_desc") or w["desc"]))}</p></div></article>')


def khoi_tin(works, cats):
    the = "".join(_the(w, cats) for w in bai_moi(works))
    return (f'{MO}<section id="tin-moi"><div class="wrap"><div class="sec-head"><span class="eyebrow">Tin mới</span>'
            f'<h2>Bài viết mới nhất</h2><p class="lead">Hướng dẫn, giải pháp và mô hình TORITECH vừa đăng.</p></div>'
            f'<div class="grid g3">{the}</div><p style="margin-top:22px"><a class="btn btn-dark" href="du-an.html">Xem tất cả bài viết và dự án →</a></p></div></section>{DONG}')


def main():
    import build
    fp = os.path.join(du_an.ROOT, "index.html")
    with open(fp, encoding="utf-8") as f:
        html = f.read()
    moi, n = re.subn(re.escape(MO) + r".*?" + re.escape(DONG), lambda _: khoi_tin(build.PUBLIC, build.CATS), html, flags=re.S)
    if n != 1:
        raise SystemExit("index.html thiếu khối toritech:tin-moi, hãy chạy tools/build.py")
    if moi != html:
        with open(fp, "w", encoding="utf-8") as f:
            f.write(moi)
    print("Tin mới:", ", ".join(w["href"] for w in bai_moi(build.PUBLIC)))


if __name__ == "__main__":
    main()
