# -*- coding: utf-8 -*-
"""Lịch viết bài TORITECH MCP (dữ liệu: tools/mcp_modules.json).

python3 tools/lich_bai_mcp.py                       # bài kế tiếp + tiến độ
python3 tools/lich_bai_mcp.py --tat-ca              # toàn bộ bài còn chờ theo thứ tự
python3 tools/lich_bai_mcp.py --xong <id> --href du-an/<ten>.html   # đánh dấu đã đăng, sau đó chạy build.py
"""
import argparse
import datetime
import json
import os

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mcp_modules.json")
VN = datetime.timezone(datetime.timedelta(hours=7))


def tai():
    with open(DATA, encoding="utf-8") as f:
        return json.load(f)


def tat_ca_bai(d):
    """[(bài, module hoặc None)] theo thứ tự ưu tiên; cùng mức thì theo thứ tự trong file."""
    rows = [(b, None) for b in d["huong_dan"]] + [(b, m) for m in d["modules"] for b in m["bai"]]
    return sorted(rows, key=lambda r: r[0]["uu_tien"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tat-ca", action="store_true")
    ap.add_argument("--xong")
    ap.add_argument("--href")
    a = ap.parse_args()
    d = tai()
    rows = tat_ca_bai(d)
    if a.xong:
        b = next((b for b, _ in rows if b["id"] == a.xong), None)
        if not b:
            raise SystemExit(f"Không có bài id {a.xong}")
        root = os.path.dirname(os.path.dirname(DATA))
        if not a.href or not os.path.exists(os.path.join(root, a.href)):
            raise SystemExit("Cần --href trỏ tới trang đã có trong repo")
        b.update(trang_thai="da_dang", href=a.href, ngay=datetime.datetime.now(VN).strftime("%Y-%m-%d"))
        with open(DATA, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
        print("Đã ghi:", b["tieu_de"])
    # Bài hướng dẫn kết nối chỉ viết khi địa chỉ MCP chính thức đã chạy ("dang_hoat_dong": true).
    cho = [(b, m) for b, m in rows if b["trang_thai"] == "cho_viet" and (d["dang_hoat_dong"] or b["loai"] != "huong_dan")]
    hoan = [b for b, _ in rows if b["trang_thai"] == "cho_viet" and b["loai"] == "huong_dan"] if not d["dang_hoat_dong"] else []
    print(f"Đã đăng {sum(b['trang_thai'] == 'da_dang' for b, _ in rows)}/{len(rows)} bài, còn chờ {len(cho)}"
          + (f", tạm hoãn {len(hoan)} bài hướng dẫn tới khi {d['dia_chi_mcp']} hoạt động" if hoan else ""))
    for b, m in (cho if a.tat_ca else cho[:1]):
        print(f"- {b['id']} | {b['loai']} | {b['tieu_de']} | du-an/{b['slug']}.html | module: {m['module'] if m else '-'}"
              + (f" | lưu ý: {b['ghi_chu']}" if b.get("ghi_chu") else ""))


if __name__ == "__main__":
    main()
