# -*- coding: utf-8 -*-
"""Nội dung trang kỹ thuật TORITECH MCP (cài đặt + danh sách module). Dữ liệu module: tools/mcp_modules.json. Gọi từ build.py."""
import os
from html import escape

import lich_bai_mcp

PATH = "toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html"
TITLE = "TORITECH MCP – Hướng dẫn kết nối trợ lý AI và danh sách module"
DESC = "Cách kết nối Claude, Claude Code và ứng dụng AI hỗ trợ MCP với dịch vụ công, kế toán, email, Zalo OA qua TORITECH MCP; danh sách module, quyền và cách bảo vệ dữ liệu."
KEY = "MA_KET_NOI_CUA_BAN"
# Trang MD cho AI agent tự cài MCP (chủ sở hữu yêu cầu 28/12/2026). Nội dung: tools/prompt_ket_noi_mcp_dich_vu_cong.md, build ghi ra gốc site.
PROMPT_PATH = "prompt-ket-noi-mcp-dich-vu-cong.md"
PROMPT_SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prompt_ket_noi_mcp_dich_vu_cong.md")
FORM_PATH = "/public/CredentialVault/loginCredentialVaultViaForm.html"


def prompt_md(site_url):
    """Sinh nội dung trang MD prompt từ mẫu trong tools/ và địa chỉ MCP trong mcp_modules.json."""
    d = lich_bai_mcp.tai()
    url = d["dia_chi_mcp"]
    host = url.split("//")[0] + "//" + url.split("//")[1].split("/")[0]
    return (open(PROMPT_SRC, encoding="utf-8").read()
            .replace("{PROMPT_URL}", site_url + PROMPT_PATH).replace("{MCP_URL}", url)
            .replace("{GUIDE_URL}", site_url + PATH).replace("{CONTACT_URL}", site_url + "lien-he.html?topic=mcp")
            .replace("{FORM_URL}", host + FORM_PATH))


def prompt_cau(site_url):
    return f"Đọc và làm theo hướng dẫn tại {site_url}{PROMPT_PATH} để cài MCP Dịch vụ công của TORITECH."

CSS = """<style>
.mcp-url{display:flex;flex-wrap:wrap;gap:10px;align-items:center;background:#0b1426;color:#e2e8f0;border:1px solid #1e2a44;border-radius:12px;padding:12px 14px;margin:16px 0}
.mcp-url code{flex:1 1 240px;overflow-wrap:anywhere;font-size:1rem;color:#a5f3fc}
.mcp-pre{background:#0b1426;color:#e2e8f0;padding:14px;border-radius:12px;white-space:pre-wrap;overflow-wrap:anywhere;font-size:.86rem;margin:12px 0}
.mcp-step{margin:12px 0 0;padding-left:22px}.mcp-step li{margin:0 0 8px}
.mcp-chat{display:grid;gap:10px;background:#0f1f3d;border:1px solid rgba(255,255,255,.1);border-radius:16px;padding:16px}
.mcp-chat p{margin:0;padding:10px 13px;border-radius:14px;font-size:.95rem;max-width:92%}
.mcp-chat .u{justify-self:end;background:#14b8a6;color:#04201c}.mcp-chat .a{background:#1e2a44;color:#e2e8f0}
.mcp-chat .t{font-size:.84rem;color:#a5f3fc;border:1px solid #2b3a5c}
.mcp-chat small{color:#94a3b8}
.mcp-mod{display:flex;flex-direction:column}.mcp-mod ul{margin:10px 0;padding-left:20px;color:var(--muted);font-size:.94rem}
.mcp-mod .q{font-size:.86rem}.mcp-mod code{font-size:.8rem;overflow-wrap:anywhere;color:#0e5a6f}
.mcp-mod .links{margin-top:auto;padding-top:12px;font-weight:600;font-size:.93rem;display:grid;gap:6px}
.mcp-grp{margin:34px 0 14px}.mcp-jump{display:flex;flex-wrap:wrap;gap:8px}
#cai-dat code,#module .lead code{overflow-wrap:anywhere}
#cai-dat details{scroll-margin-top:84px}#cai-dat details a{font-weight:600}
@media print{#cai-dat details>*{display:block}}
</style>"""

JS = """<script>(function(){
function mo(){var e=location.hash&&document.getElementById(location.hash.slice(1));if(e&&e.tagName==='DETAILS'){e.open=true;e.scrollIntoView()}}
addEventListener('hashchange',mo);mo();
document.querySelectorAll('a[href^="#cai-dat-"]').forEach(function(a){a.addEventListener('click',function(){var e=document.getElementById(a.getAttribute('href').slice(1));if(e)e.open=true})});
document.querySelectorAll('[data-mcp-copy]').forEach(function(b){b.addEventListener('click',function(){var t=b.getAttribute('data-mcp-copy');
var ok=function(){window.toriToast&&toriToast(b.getAttribute('data-mcp-msg')||'Đã sao chép')},loi=function(){window.toriToast&&toriToast('Chưa sao chép được, hãy chọn và chép tay')};
navigator.clipboard?navigator.clipboard.writeText(t).then(ok,loi):loi()})})})();</script>"""


def faq(d):
    return [
        ("TORITECH MCP là gì?", "Là máy chủ MCP của TORITECH tại địa chỉ " + d["dia_chi_mcp"] + ". Trợ lý AI kết nối một lần rồi dùng được các module dịch vụ công, kế toán, email, Zalo OA, đăng kiểm… theo quyền được cấp."),
        ("Tôi có cần biết lập trình không?", "Không. Với Claude Code, Codex, Gemini CLI, Cursor hay VS Code + GitHub Copilot, bạn chỉ dán một câu lệnh vào trợ lý; trợ lý tự cài và hỏi mã kết nối. Với Claude trên web hoặc ứng dụng, bạn tự thêm connector theo bốn bước trên trang này."),
        ("Trợ lý AI có thấy mật khẩu của tôi không?", "Không. Khi cần đăng nhập, trợ lý gửi liên kết biểu mẫu để bạn tự nhập. Máy chủ mã hoá thông tin và chỉ trả cho trợ lý một mã định danh. Không gửi mật khẩu hoặc mã xác minh trong cuộc trò chuyện."),
        ("Trợ lý AI có tự gửi hoặc xoá dữ liệu không?", "Máy chủ yêu cầu trợ lý hỏi bạn trước khi tạo, sửa, xoá, gửi hoặc phát sinh chi phí. Hãy giữ bật bước xác nhận công cụ trong ứng dụng AI bạn dùng."),
        ("Chi phí thế nào?", "10.000₫ / tháng / tác vụ, đã gồm VAT. Một tác vụ là một module dịch vụ cho một tài khoản; mỗi tài khoản tính riêng."),
        ("Ngừng dùng thì dữ liệu được xử lý ra sao?", "Thông tin đăng nhập và phiên làm việc được lưu có mã hoá trong thời gian xử lý công việc. Khi ngừng dùng, dữ liệu này được xoá sau 30 ngày."),
        ("Đây có phải kênh chính thức của cơ quan nhà nước không?", "Không. TORITECH cung cấp kết nối kỹ thuật, không đại diện cơ quan nhà nước hay chủ sở hữu các nền tảng được kết nối. Kết quả chính thức xem trên hệ thống nguồn."),
    ]


def _mod(m, d, active=False):
    bai = "".join(f'<a href="{b["href"]}">{escape(b["tieu_de"])} →</a>' for b in m["bai"] if b["trang_thai"] == "da_dang")
    li = "".join(f"<li>{escape(t)}</li>" for t in m["tinh_nang"])
    return (f'<article class="card mcp-mod" id="module-{m["bai"][0]["id"]}"><h4>{escape(m["ten"])}</h4><p>{escape(m["mo_ta"])}</p><ul>{li}</ul>'
            f'<p class="q"><b>Quyền:</b> {escape(m["quyen"])}.</p>'
            # an_ten_ky_thuat: tên module trùng tên riêng chưa được phép nêu trên website -> không hiện đường dẫn
            # dia_chi_rieng: module có địa chỉ MCP riêng (đăng nhập OAuth), không nằm dưới /mcp/<module>
            + (f'<p class="q"><b>Địa chỉ riêng:</b> <code>{escape(m["dia_chi_rieng"])}</code></p>' if active and m.get("dia_chi_rieng")
               else f'<p class="q"><code>/mcp/{m["module"]}</code></p>' if active and not m.get("an_ten_ky_thuat") else "")
            + (f'<div class="links">{bai}</div>' if bai else "") + "</article>")


def noi_dung(B):
    d = lich_bai_mcp.tai()
    configured_url = d["dia_chi_mcp"]
    host = configured_url.split("//")[1].split("/")[0]
    active = bool(d["dang_hoat_dong"])
    # dang_hoat_dong=false (bảo trì): không hiện địa chỉ và câu lệnh cài đặt.
    url = configured_url
    prompt_url = B.SITE_URL + PROMPT_PATH
    cau = prompt_cau(B.SITE_URL)
    copy = (f'<div class="mcp-url"><code>{url}</code><button class="btn btn-primary btn-sm" type="button" data-mcp-copy="{url}" data-mcp-msg="Đã sao chép địa chỉ">Sao chép</button></div>' if active else "")
    trang_thai = "" if active else '<p class="note" style="color:#713f12"><b>Tạm dừng kết nối:</b> TORITECH MCP đang bảo trì, chưa nhận kết nối mới. Liên hệ TORITECH để biết thời gian mở lại.</p>'
    module_endpoint_note = f'Kết nối địa chỉ chung để dùng mọi module được cấp. Muốn giới hạn trong một module, dùng <code>https://{host}</code> kèm đường dẫn ghi trên thẻ.'
    hd = {b["id"]: b for b in d["huong_dan"] if b["trang_thai"] == "da_dang"}

    def chi_tiet(i):
        return f'<p><a href="{hd[i]["href"]}">{escape(hd[i]["tieu_de"])} →</a></p>' if i in hd else ""

    nhom = "".join(
        f'<h3 class="mcp-grp" id="nhom-{k}">{escape(t)}</h3><div class="grid g3">' + "".join(_mod(m, d, active) for m in d["modules"] if m["nhom"] == k) + "</div>"
        for k, t in d["nhom"].items())
    jump = "".join(f'<a class="tool" href="#nhom-{k}">{escape(t)}</a>' for k, t in d["nhom"].items())
    hoi = "".join(f'<article class="card"><h3>{a}</h3><p>{b}</p></article>' for a, b in [
        ("“Tải thông báo C12 tháng trước cho công ty.”", "Trợ lý tìm kỳ cần lấy, tạo liên kết tải tệp PDF để bạn lưu và đối chiếu."),
        ("“Mã số thuế này có nằm trong cảnh báo nào không?”", "Trợ lý tra danh sách cảnh báo đã công khai trước khi bạn ký với nhà cung cấp mới."),
        ("“Tháng này thu chi thế nào?”", "Trợ lý đọc số liệu tổng quan trong MISA Kế toán và tóm tắt bằng lời."),
        ("“Khách nào nhắn Zalo OA mà chưa được trả lời?”", "Trợ lý xem hội thoại gần đây và soạn bản nháp để bạn duyệt."),
        ("“Tìm email của khách về hợp đồng tuần trước.”", "Trợ lý lọc hộp thư theo người gửi, tiêu đề, ngày rồi tóm tắt."),
        ("“Tài khoản SMS còn bao nhiêu tiền?”", "Trợ lý đọc số dư và báo cáo tin đã gửi trên nền tảng SMS."),
    ])
    hero = f'''<div class="actions" style="margin:18px 0 6px"><a class="btn btn-primary" href="#cai-dat">Xem cách cài đặt</a><a class="btn btn-ghost" href="lien-he.html?topic=mcp">Nhận mã kết nối</a><a class="btn btn-ghost" href="#module">Danh sách module</a></div>
<p class="meta-line" style="color:#cbd5e1">Dùng được với Claude Code, Codex, Gemini CLI, Cursor, VS Code + GitHub Copilot và Claude trên web, máy tính.</p>{copy}{trang_thai}'''
    cai_dat = (f'''<section id="cai-dat" style="padding-top:0"><div class="wrap" style="max-width:900px"><div class="sec-head" style="margin-bottom:18px"><span class="eyebrow">Hướng dẫn cài đặt</span><h2>Cài bằng một câu lệnh cho trợ lý AI</h2>
<p class="lead">Với trợ lý AI chạy trên máy tính hoặc trong trình soạn code (Claude Code, Codex, Gemini CLI, Cursor, VS Code + GitHub Copilot), bạn không cần tự sửa cấu hình. Chép câu dưới đây và dán vào trợ lý.</p></div>
<div class="mcp-url"><code id="mcp-prompt">{cau}</code><button class="btn btn-primary btn-sm" type="button" data-mcp-copy="{escape(cau)}" data-mcp-msg="Đã sao chép câu lệnh">Sao chép câu lệnh</button></div>
<ol class="mcp-step"><li>Có sẵn mã kết nối do TORITECH cấp. Chưa có: <a href="lien-he.html?topic=mcp">đăng ký nhận mã</a>.</li>
<li>Mở trợ lý AI, dán câu lệnh trên và gửi.</li>
<li>Trợ lý đọc <a href="{PROMPT_PATH}">trang hướng dẫn cài đặt</a>, cho bạn biết sẽ thêm cấu hình vào file nào, rồi hỏi mã kết nối. Bạn đồng ý thì trợ lý mới sửa.</li>
<li>Trợ lý kiểm tra kết nối và báo lại đã cài gì, lưu mã ở đâu, cách gỡ. Một số ứng dụng cần khởi động lại để nạp kết nối mới.</li></ol>
<p>Trợ lý chỉ thêm một mục tên <code>toritech</code> vào cấu hình MCP cấp người dùng, sao lưu file trước khi sửa và giữ nguyên các kết nối khác. Mã kết nối không được ghi vào file của dự án. Muốn tự cài bằng tay, mở <a href="{PROMPT_PATH}">{PROMPT_PATH}</a>: mỗi ứng dụng có lệnh hoặc đoạn cấu hình riêng.</p>
<details id="cai-dat-claude"><summary>Claude trên web, máy tính và điện thoại</summary>
<p>Ứng dụng Claude không cho trợ lý tự thêm kết nối, nên bạn thêm theo bốn bước:</p>
<ol class="mcp-step"><li>Mở <a href="https://claude.ai/customize/connectors" rel="noopener">Customize → Connectors</a>, chọn <b>Add custom connector</b>. Gói Team, Enterprise: chủ tổ chức thêm trong Organization settings → Connectors.</li>
<li>Đặt tên <b>TORITECH MCP</b>, dán địa chỉ <code>{url}</code>.</li>
<li>Mục <b>Authentication</b> chọn <b>No sign-in</b>. Mở <b>Request headers</b>, chọn Custom header, tên <code>apikey</code>, giá trị là mã kết nối, rồi bấm Add.</li>
<li>Mở cuộc trò chuyện mới, bật kết nối ở nút <b>+</b> → Connectors và hỏi: “TORITECH MCP có những module nào?”</li></ol>
<p>Mục Request headers đang được Claude mở cho một số tổ chức, và tên header riêng như <code>apikey</code> cần Anthropic duyệt. Nếu chưa thấy mục này hoặc bị báo lỗi tên header, hãy dùng Claude Code. Xem <a href="https://claude.com/docs/connectors/custom/add-unlisted" rel="noopener">tài liệu của Claude</a>.</p>{chi_tiet("hd-claude")}</details>
<details id="cai-dat-chatgpt"><summary>ChatGPT</summary>
<p>ChatGPT kết nối máy chủ MCP bằng OAuth hoặc không xác thực, theo <a href="https://developers.openai.com/api/docs/guides/developer-mode" rel="noopener">tài liệu của OpenAI</a>. TORITECH MCP xác thực bằng mã kết nối gửi trong header, nên chưa kết nối trực tiếp được từ ChatGPT. Hãy dùng một trong các trợ lý ở trên.</p></details>
<details id="cai-dat-tai-khoan"><summary>Liên kết tài khoản của bạn với một module</summary>
<ol class="mcp-step"><li>Giao việc cho trợ lý, ví dụ: “Kết nối tài khoản MISA của tôi”.</li><li>Trợ lý gửi một liên kết biểu mẫu. Liên kết dùng một lần và hết hạn sau 30 phút.</li><li>Kiểm tra địa chỉ trang, đọc nội dung đồng ý uỷ quyền rồi tự nhập tài khoản.</li><li>Quay lại cuộc trò chuyện và báo đã nhập xong. Trợ lý nhận mã định danh, không nhận mật khẩu.</li></ol>
<p>Một số module có cách kết nối riêng, ví dụ mã xác nhận gửi qua email. Trợ lý sẽ hướng dẫn khi đến bước đó.</p></details>
<details id="cai-dat-loi"><summary>Kết nối chưa được? Kiểm tra bốn điểm</summary>
<ol class="mcp-step"><li>Địa chỉ có đủ phần <code>/mcp</code> ở cuối.</li><li>Tên header là <code>apikey</code>, mã không thừa khoảng trắng. Báo lỗi 403 nghĩa là mã sai hoặc đã bị thu hồi.</li><li>Kết nối đã được bật và ứng dụng đã khởi động lại sau khi cài.</li><li>Tài khoản của hệ thống nguồn vẫn đăng nhập được bình thường.</li></ol>
<p>Vẫn lỗi, hãy gửi tên ứng dụng, thời điểm và thông báo lỗi cho TORITECH. Không gửi mật khẩu hay mã kết nối.</p>{chi_tiet("hd-loi")}</details>
</div></section>
''' if active else "")
    body = CSS + B.page_hero("Hướng dẫn kỹ thuật / TORITECH MCP", "TORITECH MCP · Cài đặt và module",
        'Giao việc cho trợ lý AI trên <span class="hl">phần mềm bạn đang dùng</span>',
        "Thêm TORITECH MCP vào trợ lý AI để tra cứu và xử lý dữ liệu nghiệp vụ theo quyền được cấp: dịch vụ công, kế toán, email, Zalo OA, đăng kiểm.",
        extra=hero, title=TITLE) + f'''
<section id="minh-hoa" style="padding-bottom:0"><div class="wrap grid g2" style="align-items:center">
<div><span class="eyebrow">Ví dụ</span><h2>Bạn giao việc bằng lời, trợ lý chọn đúng module</h2>
<p>Kế toán không phải mở cổng dịch vụ công, tìm đúng kỳ rồi tải từng tệp. Trợ lý làm các bước tra cứu; bạn kiểm tra kết quả và quyết định việc tiếp theo.</p></div>
<div class="mcp-chat" role="group" aria-label="Hội thoại minh hoạ, dữ liệu giả lập">
<p class="u">Lấy giúp chị thông báo C12 tháng 11 của công ty.</p>
<p class="t">Tra cứu danh sách C12 → tạo liên kết tải</p>
<p class="a">Đã có thông báo C12 kỳ 11/2026. Chị bấm liên kết để tải tệp PDF. Chị có muốn em soạn email gửi giám đốc không?</p>
<p class="u">Soạn đi, cho chị xem trước nhé.</p>
<small>Hội thoại minh hoạ, dữ liệu giả lập.</small></div></div></section>

<section id="cach-hoat-dong"><div class="wrap"><div class="sec-head"><span class="eyebrow">Quy trình</span><h2>Ba bước để kết nối</h2></div><div class="grid g3">
<article class="card"><div class="num">1</div><h3>Nhận mã kết nối</h3><p>Gửi yêu cầu cho TORITECH, nêu module muốn dùng. Mỗi khách hàng có mã riêng và có thể thu hồi.</p><p style="margin-top:12px"><a class="btn btn-dark btn-sm" href="lien-he.html?topic=mcp">Đăng ký nhận mã</a></p></article>
<article class="card"><div class="num">2</div><h3>Dán câu lệnh vào trợ lý AI</h3><p>Trợ lý tự thêm TORITECH MCP vào cấu hình và hỏi mã kết nối. Với ứng dụng Claude, bạn tự thêm connector theo bốn bước.</p><p style="margin-top:12px"><a class="btn btn-dark btn-sm" href="#cai-dat">Lấy câu lệnh</a></p></article>
<article class="card"><div class="num">3</div><h3>Liên kết tài khoản và giao việc</h3><p>Khi cần đăng nhập, trợ lý gửi biểu mẫu để bạn tự nhập. Sau đó bạn giao việc bằng lời.</p><p style="margin-top:12px"><a class="btn btn-dark btn-sm" href="#cai-dat-tai-khoan">Cách liên kết</a></p></article>
</div></div></section>

{cai_dat}
'''
    body += f'''<section id="vi-du" style="background:#eef3fa"><div class="wrap"><div class="sec-head"><span class="eyebrow">Thử hỏi</span><h2>Những việc có thể giao ngay sau khi kết nối</h2></div><div class="grid g3">{hoi}</div></div></section>

<section id="module"><div class="wrap"><div class="sec-head" style="margin-bottom:16px"><span class="eyebrow">Module</span><h2>Danh sách module và tính năng</h2>
<p class="lead">{module_endpoint_note}</p></div>
<div class="mcp-jump">{jump}</div>{nhom}
<p class="meta-line" style="margin-top:20px">Tên và nhãn hiệu thuộc chủ sở hữu tương ứng, được nêu để mô tả khả năng kết nối, không thể hiện quan hệ đối tác hay xác nhận của chủ sở hữu. Module hoạt động phụ thuộc hệ thống nguồn và tài khoản hợp lệ của người dùng.</p></div></section>

<section id="bao-mat" style="padding-top:0"><div class="wrap"><div class="sec-head"><span class="eyebrow">Bảo mật dữ liệu</span><h2>Bạn cấp quyền đến đâu, trợ lý làm đến đó</h2></div><div class="grid g2">
<article class="card"><h3>Mật khẩu không đi qua cuộc trò chuyện</h3><p>Bạn nhập trên biểu mẫu riêng. Máy chủ mã hoá thông tin bằng AES-256-GCM và trả cho trợ lý một mã định danh.</p></article>
<article class="card"><h3>Mỗi khách hàng một kho riêng</h3><p>Tài khoản đã liên kết gắn với mã kết nối của bạn. Mã của khách hàng khác không đọc được.</p></article>
<article class="card"><h3>Hỏi trước khi thay đổi</h3><p>Trợ lý được yêu cầu hỏi bạn trước khi gửi, tạo, sửa, xoá hoặc phát sinh chi phí. Hãy giữ bật bước xác nhận trong ứng dụng AI.</p></article>
<article class="card"><h3>Ngắt kết nối khi không cần</h3><p>Báo TORITECH để thu hồi mã kết nối và gỡ tài khoản đã liên kết. Khi ngừng dùng, thông tin đăng nhập và phiên làm việc được xoá sau 30 ngày.</p></article></div>
<p style="margin-top:22px">Nội dung module trả về được chuyển tới ứng dụng AI bạn chọn và được xử lý theo điều khoản của nhà cung cấp đó. Chỉ yêu cầu dữ liệu cần cho công việc. Chi tiết tại <a href="chinh-sach-bao-mat-ai-mcp.html">Chính sách bảo mật AI &amp; MCP</a>, <a href="chinh-sach-bao-ve-du-lieu-ca-nhan.html">Chính sách bảo vệ dữ liệu cá nhân</a> và <a href="dieu-khoan-su-dung.html">Điều khoản sử dụng</a>.</p>
<h3 id="can-cu-phap-ly" style="margin-top:26px">Tuân thủ pháp luật và bảo vệ dữ liệu</h3>
<p>Khi dùng TORITECH MCP với dữ liệu cá nhân, đơn vị cần rà soát <a href="https://vanban.chinhphu.vn/?docid=214590&amp;pageid=27160" rel="noopener">Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15</a> và Nghị định 356/2025/NĐ-CP, cùng hiệu lực từ 01/01/2026, và <a href="https://vanban.chinhphu.vn/?classid=1&amp;docid=216499&amp;pageid=27160" rel="noopener">Luật An ninh mạng số 116/2025/QH15</a>, hiệu lực từ 01/07/2026. Phần này nêu căn cứ để rà soát, không phải chứng nhận tuân thủ.</p></div></section>

<section id="nen-dung" style="padding-top:0"><div class="wrap"><div class="grid g2">
<article class="card"><h3>Khi nào nên dùng?</h3><p>Khi nhân viên lặp lại cùng một việc tra cứu trên nhiều hệ thống mỗi tuần. Một địa chỉ kết nối chung giúp bắt đầu với một module, kiểm tra kết quả, rồi mới mở thêm.</p></article>
<article class="card"><h3>Khi nào chưa cần?</h3><p>Khi việc chỉ phát sinh vài lần một năm, hoặc hệ thống nguồn đã có báo cáo tự gửi. Nếu tiếp tục làm tay với khối lượng lớn, rủi ro nằm ở kỳ bị bỏ sót và số liệu chép nhầm.</p></article></div></div></section>

<section style="padding-top:0"><div class="wrap" style="max-width:880px"><div class="sec-head"><span class="eyebrow">Câu hỏi thường gặp</span><h2>Hỏi đáp về TORITECH MCP</h2></div>{B.faq_html(faq(d))}
<p style="margin-top:18px">Tìm hiểu thêm: <a href="ket-noi-ai-voi-phan-mem-va-du-lieu-mcp.html">giải pháp kết nối AI với phần mềm</a>, <a href="du-an/dvc-connector-ai.html">tra cứu C12 BHXH bằng trợ lý AI</a>, <a href="dat-lich.html">nền tảng đặt lịch</a>.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="band"><div><h2>{'Sẵn sàng kết nối trợ lý AI?' if active else 'Quan tâm tới tích hợp MCP?'}</h2><p>{'Cho TORITECH biết bạn dùng ứng dụng AI nào và cần module nào.' if active else 'Liên hệ để trao đổi nhu cầu, phạm vi tích hợp và trạng thái kích hoạt dịch vụ.'}</p></div>
<div class="actions"><a class="btn btn-dark" href="lien-he.html?topic=mcp">Liên hệ trao đổi</a><a class="btn btn-ghost" style="color:#fff;border-color:rgba(255,255,255,.5)" href="#module">Xem danh mục module</a></div></div></div></section>{JS}'''
    return body, faq(d)
