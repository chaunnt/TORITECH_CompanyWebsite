# -*- coding: utf-8 -*-
"""Nội dung trang kỹ thuật TORITECH MCP (cài đặt + danh sách module). Dữ liệu module: tools/mcp_modules.json. Gọi từ build.py."""
from html import escape

import lich_bai_mcp

PATH = "toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html"
TITLE = "TORITECH MCP – Hướng dẫn kết nối trợ lý AI và danh sách module"
DESC = "Cách kết nối Claude, Claude Code và ứng dụng AI hỗ trợ MCP với dịch vụ công, kế toán, email, Zalo OA qua TORITECH MCP; danh sách module, quyền và cách bảo vệ dữ liệu."
KEY = "MA_KET_NOI_CUA_BAN"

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
var ok=function(){window.toriToast&&toriToast('Đã sao chép địa chỉ')},loi=function(){window.toriToast&&toriToast('Chưa sao chép được, hãy chọn và chép tay')};
navigator.clipboard?navigator.clipboard.writeText(t).then(ok,loi):loi()})})})();</script>"""


def faq(d):
    return [
        ("TORITECH MCP là gì?", "Trang này mô tả danh mục module TORITECH MCP; danh mục hiện chưa mở kết nối công khai và chưa cấp mã mới. Đây là trạng thái riêng, không đồng nghĩa NOVARIACE MCP đã ngừng hoạt động: Founder xác nhận endpoint https://novariace.toritech.vn/MCP đang hoạt động và hỗ trợ OAuth. Hai dịch vụ có endpoint, phạm vi module và quy trình cấp quyền riêng; không dùng hướng dẫn hoặc thông tin xác thực của dịch vụ này cho dịch vụ kia."),
        ("Tôi có cần biết lập trình không?", "Với danh mục TORITECH MCP trên trang này, hiện chưa có endpoint hoặc mã kết nối công khai để người dùng tự cấu hình. NOVARIACE MCP là endpoint riêng, đang hoạt động với OAuth; việc tiếp cận và cấp quyền cần theo hướng dẫn chính thức của NOVARIACE."),
        ("Trợ lý AI có thấy mật khẩu của tôi không?", "Điều này phụ thuộc cơ chế liên kết tài khoản được phê duyệt cho từng connector. Không gửi mật khẩu hoặc mã xác minh trong cuộc trò chuyện AI; phương thức tiếp nhận, bảo vệ và thu hồi thông tin xác thực phải được xác nhận trước khi triển khai."),
        ("Trợ lý AI có tự gửi hoặc xoá dữ liệu không?", "Quyền đọc, tạo, sửa, xoá và gửi ra ngoài được phân định theo từng connector và hợp đồng. Các thao tác có tác động cần được giới hạn hoặc yêu cầu người có thẩm quyền xác nhận theo cấu hình triển khai; không mặc định mọi connector đều có cùng cơ chế."),
        ("Chi phí thế nào?", "Điều kiện thương mại được xác định theo phạm vi module, hệ thống nguồn, số lượng tài khoản và thỏa thuận triển khai. TORITECH MCP hiện chưa mở kết nối công khai nên chưa công bố mức phí áp dụng chung."),
        ("Ngừng dùng thì dữ liệu được xử lý ra sao?", "Quy trình thu hồi kết nối, trả lại hoặc xoá dữ liệu và thời hạn lưu giữ được xác định theo loại dữ liệu, hệ thống tham gia và phụ lục của từng triển khai. Khách hàng cần được cung cấp quy trình cụ thể trước khi kích hoạt."),
        ("Đây có phải kênh chính thức của cơ quan nhà nước không?", "Không. TORITECH cung cấp kết nối kỹ thuật, không đại diện cơ quan nhà nước hay chủ sở hữu các nền tảng được kết nối. Kết quả chính thức xem trên hệ thống nguồn."),
    ]


def _mod(m, d, active=False):
    bai = "".join(f'<a href="{b["href"]}">{escape(b["tieu_de"])} →</a>' for b in m["bai"] if b["trang_thai"] == "da_dang")
    li = "".join(f"<li>{escape(t)}</li>" for t in m["tinh_nang"])
    return (f'<article class="card mcp-mod" id="module-{m["bai"][0]["id"]}"><h4>{escape(m["ten"])}</h4><p>{escape(m["mo_ta"])}</p><ul>{li}</ul>'
            f'<p class="q"><b>Quyền:</b> {escape(m["quyen"])}.</p>'
            # an_ten_ky_thuat: tên module trùng tên riêng chưa được phép nêu trên website -> không hiện đường dẫn
            + (f'<p class="q"><code>/mcp/{m["module"]}</code></p>' if active and not m.get("an_ten_ky_thuat") else "")
            + (f'<div class="links">{bai}</div>' if bai else "") + "</article>")


def noi_dung(B):
    d = lich_bai_mcp.tai()
    configured_url = d["dia_chi_mcp"]
    host = configured_url.split("//")[1].split("/")[0]
    active = bool(d["dang_hoat_dong"])
    # Never expose a copyable endpoint or actionable setup string while the service is inactive.
    url = configured_url if active else "ENDPOINT_SE_DUOC_CUNG_CAP_KHI_DICH_VU_KICH_HOAT"
    copy = (f'<div class="mcp-url"><code>{url}</code><button class="btn btn-primary btn-sm" type="button" data-mcp-copy="{url}">Sao chép</button></div>' if active else "")
    trang_thai = "" if active else (
        '<p class="note" style="color:#713f12"><b>Trạng thái danh mục:</b> Danh mục module TORITECH MCP trên trang này chưa mở kết nối công khai và chưa cấp mã kết nối mới. Đây không phải trạng thái của NOVARIACE MCP: endpoint riêng https://novariace.toritech.vn/MCP đang hoạt động và hỗ trợ OAuth theo xác nhận của Founder ngày 27/12/2026. Không sử dụng hướng dẫn hoặc thông tin xác thực của hai dịch vụ thay thế cho nhau.</p>')
    module_endpoint_note = (f'Kết nối địa chỉ chung để dùng mọi module được cấp. Muốn giới hạn trong một module, dùng <code>https://{host}</code> kèm đường dẫn ghi trên thẻ.' if active else 'Địa chỉ kết nối và đường dẫn từng module sẽ được cung cấp sau khi dịch vụ được kích hoạt và phạm vi quyền được xác nhận.')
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
    hero = f'''<div class="actions" style="margin:18px 0 6px">{('<a class="btn btn-primary" href="#cai-dat">Xem cách cài đặt</a><a class="btn btn-ghost" href="lien-he.html?topic=mcp">Nhận mã kết nối</a>' if active else '<a class="btn btn-primary" href="#module">Xem danh mục module</a><a class="btn btn-ghost" href="lien-he.html?topic=mcp">Trao đổi nhu cầu tích hợp</a>')}<a class="btn btn-ghost" href="#module">Danh sách module</a></div>
<p class="meta-line" style="color:#cbd5e1">Có tài liệu tham khảo cho Claude, Claude Code và ứng dụng AI hỗ trợ MCP qua HTTP. Trạng thái kết nối được thông báo riêng.</p>{copy}{trang_thai}'''
    body = CSS + B.page_hero('<a href="tai-lieu.html">Tài liệu kỹ thuật</a> / TORITECH MCP', "TORITECH MCP · Cài đặt và module",
        'Giao việc cho trợ lý AI trên <span class="hl">phần mềm bạn đang dùng</span>',
        ("Thêm địa chỉ MCP vào trợ lý AI để tra cứu dữ liệu nghiệp vụ theo quyền được cấp. TORITECH MCP kết nối trợ lý với các hệ thống được tích hợp." if active else "Danh mục module TORITECH MCP và hướng dẫn kỹ thuật tham khảo. Danh mục này chưa mở kết nối công khai; NOVARIACE MCP là dịch vụ riêng, có endpoint OAuth đang hoạt động."),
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

<section id="cach-hoat-dong"><div class="wrap"><div class="sec-head"><span class="eyebrow">Quy trình triển khai</span><h2>{'Ba bước để kết nối' if active else 'Quy trình dự kiến khi dịch vụ được kích hoạt'}</h2></div><div class="grid g3">
<article class="card"><div class="num">1</div><h3>{'Nhận mã kết nối' if active else 'Xác nhận phạm vi tích hợp'}</h3><p>{'Gửi yêu cầu cho TORITECH, nêu module muốn dùng. Mỗi khách hàng có mã riêng và có thể thu hồi.' if active else 'Khi dịch vụ được kích hoạt, TORITECH và khách hàng sẽ xác nhận module, hệ thống nguồn và quyền truy cập trước khi cấp thông tin kết nối.'}</p><p style="margin-top:12px"><a class="btn btn-dark btn-sm" href="lien-he.html?topic=mcp">Trao đổi nhu cầu</a></p></article>
<article class="card"><div class="num">2</div><h3>{'Thêm địa chỉ vào trợ lý AI' if active else 'Cấu hình khi dịch vụ được kích hoạt'}</h3><p>{'Dán địa chỉ TORITECH MCP và mã kết nối vào ứng dụng AI theo hướng dẫn bên dưới.' if active else 'Chỉ cấu hình endpoint và mã kết nối sau khi TORITECH xác nhận dịch vụ đã mở và cung cấp thông tin truy cập.'}</p><p style="margin-top:12px"><a class="btn btn-dark btn-sm" href="#cai-dat">Chọn ứng dụng</a></p></article>
<article class="card"><div class="num">3</div><h3>{'Liên kết tài khoản và giao việc' if active else 'Cấp quyền tài khoản theo hướng dẫn triển khai'}</h3><p>{'Khi cần đăng nhập, trợ lý gửi biểu mẫu để bạn tự nhập. Sau đó bạn giao việc bằng lời.' if active else 'Quy trình liên kết tài khoản và cấp quyền sẽ được hướng dẫn sau khi xác nhận triển khai.'}</p><p style="margin-top:12px"><a class="btn btn-dark btn-sm" href="#cai-dat-tai-khoan">Cách liên kết</a></p></article>
</div></div></section>

<section id="cai-dat" style="padding-top:0"><div class="wrap" style="max-width:900px"><div class="sec-head" style="margin-bottom:18px"><span class="eyebrow">Hướng dẫn cài đặt</span><h2>{'Bạn dùng ứng dụng nào?' if active else 'Tài liệu cấu hình tham khảo — chưa áp dụng để kết nối'}</h2>
<p class="lead">{'Bấm vào ứng dụng để mở các bước. Thay <b>' + KEY + '</b> bằng mã TORITECH cấp.' if active else 'Các đoạn cấu hình là ví dụ tham khảo có placeholder, không phải thông tin kết nối sử dụng được. Chỉ thay endpoint và mã sau khi TORITECH xác nhận dịch vụ đã kích hoạt.'}</p></div>
<div class="actions" style="margin-bottom:18px"><a class="btn btn-dark btn-sm" href="#cai-dat-claude">Claude</a><a class="btn btn-dark btn-sm" href="#cai-dat-claude-code">Claude Code</a><a class="btn btn-dark btn-sm" href="#cai-dat-ung-dung-khac">Cursor và ứng dụng khác</a><a class="btn btn-dark btn-sm" href="#cai-dat-chatgpt">ChatGPT</a></div>
<details id="cai-dat-claude"><summary>Claude trên web và máy tính</summary>
<ol class="mcp-step"><li>Mở <a href="https://claude.ai/customize/connectors" rel="noopener">phần Connectors của Claude</a>, chọn thêm kết nối tuỳ chỉnh (Add custom connector).</li>
<li>Đặt tên <b>TORITECH MCP</b> và dán địa chỉ <code>{url}</code>.</li>
<li>Trong mục <b>Request headers</b>, thêm tên <code>apikey</code>, giá trị là mã kết nối của bạn, rồi bấm Add.</li>
<li>Mở cuộc trò chuyện mới và hỏi: “TORITECH MCP có những module nào?”</li></ol>
<p>Mục Request headers đang được Claude mở dần cho từng tài khoản. Nếu chưa thấy mục này, hãy dùng Claude Code hoặc liên hệ TORITECH. Với gói Team, Enterprise, chủ tổ chức cần thêm kết nối trước. Xem <a href="https://claude.com/docs/connectors/custom/add-unlisted" rel="noopener">tài liệu của Claude</a>.</p>{chi_tiet("hd-claude")}</details>
<details id="cai-dat-claude-code"><summary>Claude Code</summary>
<ol class="mcp-step"><li>Mở cửa sổ dòng lệnh và chạy lệnh sau:</li></ol>
<pre class="mcp-pre">claude mcp add --transport http toritech {url} --header "apikey: {KEY}"</pre>
<ol class="mcp-step" start="2"><li>Kiểm tra kết nối bằng lệnh <code>claude mcp list</code>.</li><li>Mở Claude Code và hỏi: “Liệt kê các module của TORITECH MCP”.</li></ol>
<p>Lệnh có chứa mã kết nối, vì vậy không chụp màn hình hay dán vào nơi công khai.</p>{chi_tiet("hd-claude-code")}</details>
<details id="cai-dat-ung-dung-khac"><summary>Cursor và ứng dụng cấu hình bằng tệp</summary>
<ol class="mcp-step"><li>Mở tệp cấu hình MCP của ứng dụng. Với Cursor là <code>~/.cursor/mcp.json</code>.</li><li>Thêm đoạn sau rồi khởi động lại ứng dụng:</li></ol>
<pre class="mcp-pre">{{
  "mcpServers": {{
    "toritech": {{
      "url": "{url}",
      "headers": {{ "apikey": "{KEY}" }}
    }}
  }}
}}</pre>
<p>Tên trường có thể khác ở từng ứng dụng. Điều kiện cần là ứng dụng hỗ trợ MCP qua HTTP và cho phép gửi header riêng.</p>{chi_tiet("hd-ung-dung-khac")}</details>
<details id="cai-dat-chatgpt"><summary>ChatGPT</summary>
<p>Chế độ nhà phát triển của ChatGPT kết nối máy chủ MCP bằng OAuth hoặc không xác thực, theo <a href="https://developers.openai.com/api/docs/guides/developer-mode" rel="noopener">tài liệu của OpenAI</a>. TORITECH MCP hiện xác thực bằng mã kết nối gửi trong header, nên chưa kết nối trực tiếp theo cách này.</p>
<p>Nếu đơn vị bạn dùng ChatGPT, hãy <a href="lien-he.html?topic=mcp">báo cho TORITECH</a> để được tư vấn phương án phù hợp.</p></details>
<details id="cai-dat-tai-khoan"><summary>Liên kết tài khoản của bạn với một module</summary>
<ol class="mcp-step"><li>Giao việc cho trợ lý, ví dụ: “Kết nối tài khoản MISA của tôi”.</li><li>Trợ lý gửi một liên kết biểu mẫu. Liên kết dùng một lần và hết hạn sau 30 phút.</li><li>Kiểm tra địa chỉ trang, đọc nội dung đồng ý uỷ quyền rồi tự nhập tài khoản.</li><li>Quay lại cuộc trò chuyện và báo đã nhập xong. Trợ lý nhận mã định danh, không nhận mật khẩu.</li></ol>
<p>Một số module có cách kết nối riêng, ví dụ mã xác nhận gửi qua email. Trợ lý sẽ hướng dẫn khi đến bước đó.</p></details>
<details id="cai-dat-loi"><summary>Kết nối chưa được? Kiểm tra bốn điểm</summary>
<ol class="mcp-step"><li>Địa chỉ có đủ phần <code>/mcp</code> ở cuối.</li><li>Tên header là <code>apikey</code>, mã không thừa khoảng trắng.</li><li>Kết nối đã được bật trong cuộc trò chuyện hiện tại.</li><li>Tài khoản của hệ thống nguồn vẫn đăng nhập được bình thường.</li></ol>
<p>Vẫn lỗi, hãy gửi tên ứng dụng, thời điểm và thông báo lỗi cho TORITECH. Không gửi mật khẩu hay mã kết nối.</p>{chi_tiet("hd-loi")}</details>
</div></section>

<section id="vi-du" style="background:#eef3fa"><div class="wrap"><div class="sec-head"><span class="eyebrow">Thử hỏi</span><h2>Những việc có thể giao ngay sau khi kết nối</h2></div><div class="grid g3">{hoi}</div></div></section>

<section id="module"><div class="wrap"><div class="sec-head" style="margin-bottom:16px"><span class="eyebrow">Module</span><h2>Danh sách module và tính năng</h2>
<p class="lead">{module_endpoint_note}</p></div>
<div class="mcp-jump">{jump}</div>{nhom}
<p class="meta-line" style="margin-top:20px">Tên và nhãn hiệu thuộc chủ sở hữu tương ứng, được nêu để mô tả khả năng kết nối, không thể hiện quan hệ đối tác hay xác nhận của chủ sở hữu. Module hoạt động phụ thuộc hệ thống nguồn và tài khoản hợp lệ của người dùng.</p></div></section>

<section id="bao-mat" style="padding-top:0"><div class="wrap"><div class="sec-head"><span class="eyebrow">Bảo mật dữ liệu</span><h2>Bạn cấp quyền đến đâu, trợ lý làm đến đó</h2></div><div class="grid g2">
<article class="card"><h3>Mật khẩu không đi qua cuộc trò chuyện</h3><p>Bạn nhập trên biểu mẫu riêng. Máy chủ mã hoá thông tin bằng AES-256-GCM và trả cho trợ lý một mã định danh.</p></article>
<article class="card"><h3>Mỗi khách hàng một kho riêng</h3><p>Tài khoản đã liên kết gắn với mã kết nối của bạn. Mã của khách hàng khác không đọc được.</p></article>
<article class="card"><h3>Hỏi trước khi thay đổi</h3><p>Trợ lý được yêu cầu hỏi bạn trước khi gửi, tạo, sửa, xoá hoặc phát sinh chi phí. Hãy giữ bật bước xác nhận trong ứng dụng AI.</p></article>
<article class="card"><h3>Ngắt kết nối khi không cần</h3><p>Thu hồi kết nối, trả lại hoặc xoá dữ liệu theo quy trình và thời hạn được ghi trong hồ sơ kỹ thuật/phụ lục của từng triển khai. Không áp dụng một thời hạn lưu mặc định cho mọi connector.</p></article></div>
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
