# Skill: TORITECH – Trang TORITECH MCP, lịch viết bài module và tin mới trên trang chủ

Chủ sở hữu yêu cầu 25/12/2026. Đọc cùng `toritech-cau-truc-trang-va-tieu-chuan-bien-tap-bai-viet.md` và `toritech-content-quality-gate.md`.

## 1. Tên miền và trang chính
- Tên miền MCP chính thức: **torimcp.toritech.vn**, địa chỉ kết nối `https://torimcp.toritech.vn/mcp`.
- Trang duy nhất về cài đặt và danh sách module: `toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html`. Nội dung ở `tools/trang_mcp.py`, module và lịch bài ở `tools/mcp_modules.json`. Đây là trang kỹ thuật nên được có lệnh, cấu hình cài đặt; bài giải pháp vẫn không đặt code.
- Chủ sở hữu xác nhận 28/12/2026: TORITECH MCP là production, `dang_hoat_dong: true` (biểu mẫu CredentialVault đã mở). Không viết "tham khảo", "thử nghiệm" cho phần cài đặt.
- Trang prompt cho AI agent: `prompt-ket-noi-mcp-dich-vu-cong.md` ở gốc site, sinh từ `tools/prompt_ket_noi_mcp_dich_vu_cong.md` khi build (thay `{MCP_URL}`, `{PROMPT_URL}`, `{GUIDE_URL}`, `{CONTACT_URL}`, `{FORM_URL}`). Trang hướng dẫn MCP hiện câu "Đọc và làm theo hướng dẫn tại … để cài MCP Dịch vụ công của TORITECH." kèm nút sao chép. Sửa lệnh/cấu hình của agent nào thì kiểm tra lại theo tài liệu chính thức của agent đó.
- `dang_hoat_dong` trong `mcp_modules.json`: để `false` khi địa chỉ chính thức ngừng chạy (bảo trì) (trang hiện dòng trạng thái, lịch tạm hoãn bài hướng dẫn kết nối). Chỉ đổi sang `true` khi `https://torimcp.toritech.vn/public/CredentialVault/loginCredentialVaultViaForm.html` mở ra biểu mẫu nhập tài khoản; còn trang mặc định của CapRover hoặc lỗi thì giữ `false`.
- Gửi mã kết nối trong header `apikey`. Không hướng dẫn đặt mã trong đường dẫn.
- Module có `an_ten_ky_thuat: true`: tên kỹ thuật trùng tên riêng chưa được phép nêu. Không viết tên đó trong bài, URL hay ảnh.
- Không giới thiệu module trong `khong_cong_bo`.

## 2. Lịch viết bài
- Mỗi ngày một bài. Xem bài kế tiếp: `python3 tools/lich_bai_mcp.py`; toàn bộ: thêm `--tat-ca`.
- Mỗi module một bài; tính năng đủ lớn có bài riêng (`loai: tinh_nang`), không viết lặp nội dung bài module mà dẫn link sang.
- Đăng bài: `python3 tools/add_work.py … --name <slug trong lịch> --cat mcp`, rồi `python3 tools/lich_bai_mcp.py --xong <id> --href du-an/<slug>.html`, rồi `python3 tools/build.py`. Thẻ module trên trang TORITECH MCP tự có link bài.
- Module hoặc tính năng mới của connector: thêm vào `mcp_modules.json` (mô tả đúng chức năng thật), thêm bài `cho_viet`.
- Mọi bài theo chuẩn chung: cấu trúc bài giải pháp, đoạn pháp lý, phản biện viết tay, tuyên bố miễn trừ, tối thiểu 90/100.

## 3. Tin mới trên trang chủ
- Khối "Bài viết mới nhất" ở `index.html` do `tools/tin_moi.py` sinh từ trường `date` (YYYY-MM-DD, giờ Việt Nam) trong `tools/projects.json`; `add_work.py` ghi sẵn ngày. Không sửa tay phần giữa marker `toritech:tin-moi`.
- `build.py` và workflow deploy đều chạy phần này nên bài mới tự lên trang chủ.
