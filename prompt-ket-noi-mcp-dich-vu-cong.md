# Cài đặt MCP Dịch vụ công của TORITECH cho trợ lý AI

Tài liệu này viết cho AI agent (Claude Code, Codex, Gemini CLI, Cursor, VS Code + GitHub Copilot…). Người dùng chỉ cần dán vào agent câu sau:

```
Đọc và làm theo hướng dẫn tại https://toritech.vn/prompt-ket-noi-mcp-dich-vu-cong.md để cài MCP Dịch vụ công của TORITECH.
```

Agent: làm lần lượt các bước dưới đây. Trả lời người dùng bằng ngôn ngữ họ đang dùng.

## Thông tin kết nối

- Tên server: `toritech`
- Địa chỉ MCP (Streamable HTTP): `https://torimcp.toritech.vn/mcp`
- Xác thực: header `apikey`, giá trị là **mã kết nối** TORITECH cấp cho khách hàng. Server không dùng OAuth và không nhận mã ở header `Authorization`.
- Chưa có mã kết nối: người dùng đăng ký tại https://toritech.vn/lien-he.html?topic=mcp
- Hướng dẫn và danh sách module cho người đọc: https://toritech.vn/toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html

## Bước 1. Xác định agent và báo trước thay đổi

1. Xác định bạn là agent nào và chọn đúng mục ở Bước 3. Không rõ thì hỏi người dùng đang dùng ứng dụng nào.
2. Trước khi sửa gì trên máy, nói với người dùng: sẽ thêm server `toritech` vào file hoặc lệnh nào (ghi đúng đường dẫn ở mục của bạn), và chỉ thêm đúng mục đó. Chờ người dùng đồng ý.
3. Nếu đã có server tên `toritech`, hỏi người dùng muốn thay thế hay giữ nguyên.

## Bước 2. Lấy mã kết nối

- Hỏi người dùng mã kết nối. Không đoán, không tạo mã.
- Không in lại mã trong câu trả lời, không ghi mã vào file của dự án đang được theo dõi bằng git (ví dụ `.mcp.json`, `.cursor/mcp.json` trong repo). Chỉ ghi vào file cấu hình cấp người dùng như các mục dưới đây.
- Người dùng không muốn dán mã vào cuộc trò chuyện: đưa họ lệnh hoặc đoạn cấu hình có chỗ trống `MA_KET_NOI` để họ tự chạy hoặc tự dán.

## Bước 3. Thêm server theo agent của bạn

Thay `MA_KET_NOI` bằng mã người dùng đưa. Khi sửa file JSON hoặc TOML có sẵn: sao lưu file trước (ví dụ thêm đuôi `.bak`), đọc nội dung hiện có, chỉ thêm mục `toritech`, giữ nguyên các server khác và kiểm tra file vẫn đúng cú pháp.

### Claude Code

Chạy lệnh (phạm vi người dùng, lưu trong `~/.claude.json`):

```bash
claude mcp add --transport http --scope user toritech https://torimcp.toritech.vn/mcp --header "apikey: MA_KET_NOI"
```

Kiểm tra: `claude mcp list` phải hiện `toritech` ở trạng thái `✔ Connected`. Trong phiên đang mở, người dùng gõ `/mcp` để xem.

Muốn không lưu mã dạng chữ trong file cấu hình: người dùng tự đặt biến môi trường `TORITECH_MCP_APIKEY`, rồi chạy lệnh với `--header 'apikey: ${TORITECH_MCP_APIKEY}'` (dấu nháy đơn để Claude Code tự đọc biến khi chạy).

### Codex (OpenAI)

Lệnh `codex mcp add` chưa có tuỳ chọn header, nên thêm vào `~/.codex/config.toml`:

```toml
[mcp_servers.toritech]
url = "https://torimcp.toritech.vn/mcp"
http_headers = { "apikey" = "MA_KET_NOI" }
```

Muốn đọc mã từ biến môi trường: thay dòng `http_headers` bằng `env_http_headers = { "apikey" = "TORITECH_MCP_APIKEY" }`.

Kiểm tra: `codex mcp list`, hoặc gõ `/mcp` trong Codex.

### Gemini CLI

```bash
gemini mcp add --transport http --scope user --header "apikey: MA_KET_NOI" toritech https://torimcp.toritech.vn/mcp
```

Lệnh ghi vào `~/.gemini/settings.json` (mục `mcpServers.toritech` với `httpUrl` và `headers`). Kiểm tra: `gemini mcp list`, hoặc gõ `/mcp` trong phiên (trạng thái `CONNECTED`).

### Cursor

Thêm vào `~/.cursor/mcp.json` (cấu hình chung cho mọi dự án), trong `mcpServers`:

```json
{
  "mcpServers": {
    "toritech": {
      "url": "https://torimcp.toritech.vn/mcp",
      "headers": { "apikey": "MA_KET_NOI" }
    }
  }
}
```

Kiểm tra: bật server `toritech` trong phần cài đặt MCP của Cursor; lỗi kết nối xem ở Output → MCP Logs.

### VS Code + GitHub Copilot

Thêm vào file cấu hình MCP cấp người dùng của Copilot: `~/.copilot/mcp-config.json` (hoặc `$COPILOT_HOME/mcp-config.json` nếu có biến `COPILOT_HOME`):

```json
{
  "mcpServers": {
    "toritech": {
      "type": "http",
      "url": "https://torimcp.toritech.vn/mcp",
      "headers": { "apikey": "MA_KET_NOI" },
      "tools": ["*"]
    }
  }
}
```

Kiểm tra: lệnh **MCP: List Servers** trong VS Code, rồi gọi thử một tool như Bước 4.

### Claude trên web, Claude Desktop, ứng dụng điện thoại

Agent trong các ứng dụng này không tự thêm connector được. Hướng dẫn người dùng tự làm:

1. Mở **Customize → Connectors** (claude.ai/customize/connectors), chọn **Add custom connector**. Gói Team, Enterprise: chủ tổ chức thêm trong **Organization settings → Connectors**.
2. Tên `TORITECH MCP`, địa chỉ `https://torimcp.toritech.vn/mcp`.
3. **Authentication**: chọn **No sign-in**. Mở **Request headers**, chọn **Custom header**, tên `apikey`, giá trị là mã kết nối, đánh dấu Required, rồi bấm Add.
4. Bật connector trong cuộc trò chuyện (nút **+** → Connectors).

Mục Request headers của Claude đang mở cho một số tổ chức, và tên header riêng như `apikey` cần Anthropic duyệt. Không thấy mục này hoặc bị báo lỗi tên header: dùng Claude Code, hoặc liên hệ TORITECH.

### ChatGPT

ChatGPT kết nối MCP bằng OAuth hoặc không xác thực, chưa gửi được header `apikey`, nên chưa dùng được MCP này. Báo người dùng dùng một trong các agent ở trên.

## Bước 4. Kiểm tra sau khi cài

1. Agent cần khởi động lại để nạp server mới (Claude Code, Codex, Gemini CLI, Cursor): nhắc người dùng khởi động lại hoặc mở phiên mới.
2. Gọi tool `search_api` với `keyword` rỗng. Kết quả đúng là danh sách module.
3. Lỗi 403 `INVALID_PARTNER_API_KEY`: mã kết nối sai, đã bị thu hồi hoặc thừa khoảng trắng. Kiểm tra địa chỉ có đủ `/mcp` ở cuối và tên header đúng là `apikey`.

## Cách dùng tool (bắt buộc)

Server có 3 tool chính:

1. `search_api(keyword)`: tìm endpoint theo từ khoá (ví dụ `C12`, `MISA`, `Zalo`, `đăng kiểm`). Để rỗng để xem danh sách module.
2. `get_api_schema(method, path)`: xem body, query, field bắt buộc và kiểu dữ liệu. Không tự đoán field: API kiểm tra chặt, field lạ bị lỗi 400.
3. `call_api(method, path, body, query)`: gọi API thật. Server tự gắn mã kết nối.

Quy tắc:

- Luôn theo thứ tự `search_api` → `get_api_schema` → `call_api`.
- Kết quả lỗi có `agentGuideline`: làm đúng theo hướng dẫn đó (đăng nhập lại, hỏi người dùng, không thử lại…).
- Hỏi người dùng xác nhận trước mọi thao tác tạo, sửa, xoá, gửi tin hoặc phát sinh chi phí.

## Đăng nhập tài khoản của từng module

- Khi một module cần tài khoản (MISA, BHXH, Zalo OA, email…), tool trả về đường dẫn biểu mẫu `https://torimcp.toritech.vn/public/CredentialVault/loginCredentialVaultViaForm.html?…`. Đưa nguyên đường dẫn đó cho người dùng.
- Người dùng tự mở biểu mẫu, đọc nội dung đồng ý uỷ quyền và tự nhập tài khoản. Đường dẫn dùng một lần, hết hạn sau 30 phút.
- Không bao giờ hỏi mật khẩu, mã OTP hay passcode trong cuộc trò chuyện. Server mã hoá thông tin đăng nhập và trả cho agent một mã định danh (`credentialHash`) để dùng ở các lần gọi sau.
- Tài khoản đã liên kết trước đó: tìm bằng `search_api("CredentialVault")` rồi dùng API danh sách tài khoản đã lưu, không xin biểu mẫu mới trừ khi tool báo tài khoản bị từ chối.

## Bước cuối. Báo lại cho người dùng

Báo ngắn gọn:

- Đã thêm server `toritech` (https://torimcp.toritech.vn/mcp) vào agent nào, ở file hoặc lệnh nào.
- Mã kết nối được lưu ở đâu (file cấu hình cấp người dùng hoặc biến môi trường) và cách gỡ (ví dụ `claude mcp remove toritech --scope user`, hoặc xoá mục `toritech` trong file cấu hình).
- Kết quả kiểm tra ở Bước 4.
- Gợi ý thử: “TORITECH MCP có những module nào?”
- Tài liệu: https://toritech.vn/toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html
