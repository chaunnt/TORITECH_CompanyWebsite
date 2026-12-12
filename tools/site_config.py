# -*- coding: utf-8 -*-
"""Thông tin cấu hình dùng chung cho toàn site. Sửa ở đây rồi chạy: python3 tools/build.py"""

SITE_URL = "https://toritech.vn/"  # tên miền production (bản GitHub Pages: https://chaunnt.github.io/TORITECH_CompanyWebsite/)

COMPANY = {
    "legal_name": "CÔNG TY TNHH TORITECH",
    "short": "TORITECH",
    "tax_id": "0317545179",
    "tax_date": "31/10/2022",
    "rep": "Nguyễn Ngọc Thạch Châu",
    "address": "139/21/2A Thạnh Lộc 27, Khu phố 3C, Phường An Phú Đông, Thành phố Hồ Chí Minh, Việt Nam",
    "hotline": "0343 902 960",
    "hotline_tel": "+84343902960",
    "zalo": "0343902960",
    # Một đầu mối email chính thức dùng thống nhất (HTML, JSON-LD, llms.txt). Khi có hộp thư riêng (vd. dpo@, security@) thì thay ở đây.
    "email_support": "chau.nguyen@toritech.vn",
    "email_security": "chau.nguyen@toritech.vn",
    "email_dpo": "chau.nguyen@toritech.vn",
    "industries": "Lập trình máy vi tính (6201), Tư vấn máy vi tính và quản trị hệ thống (6202), Hoạt động dịch vụ công nghệ thông tin khác (6209), Bán buôn máy vi tính và phần mềm (4651), Thiết kế chuyên dụng (7410)",
}

EFFECTIVE = "16/11/2026"
VERSION = "1.0"
