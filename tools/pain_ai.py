# -*- coding: utf-8 -*-
"""Pain library for the TORITECH Company website."""
from html import escape

GROUPS = [
    ("Kế toán và tài chính doanh nghiệp", [
        ("Muốn biết doanh thu mà không phải nhờ kế toán xuất báo cáo", "ChatGPT có thể lấy doanh thu tháng này từ MISA không?", "view", "du-an/dvc-misaketoan.html"),
        ("Không nắm được số dư tiền mặt và tiền gửi hiện tại", "Làm sao hỏi AI số dư quỹ và tiền gửi ngân hàng trên MISA?", "view", "du-an/dvc-misaketoan.html"),
        ("Mất thời gian tổng hợp chi phí theo kỳ", "Có thể dùng AI tổng hợp chi phí tháng này từ phần mềm kế toán không?", "view", "du-an/dvc-misaketoan.html"),
        ("Khó theo dõi khách hàng còn nợ tiền", "AI có thể liệt kê công nợ phải thu và khách hàng đang nợ không?", "view", "du-an/dvc-misaketoan.html"),
        ("Không biết phải trả nhà cung cấp bao nhiêu", "Làm sao hỏi AI tổng công nợ phải trả trên MISA?", "view", "du-an/dvc-misaketoan.html"),
        ("Khó nhận diện khoản nợ đã quá hạn", "AI có thể tìm các khoản công nợ quá hạn và sắp đến hạn không?", "consult", None),
        ("Muốn biết khách hàng đóng góp doanh thu lớn nhất", "Hãy xếp hạng top khách hàng theo doanh thu trên MISA.", "consult", None),
        ("Muốn so sánh doanh thu giữa các tháng hoặc chi nhánh", "So sánh doanh thu tháng này với tháng trước theo từng chi nhánh.", "consult", None),
        ("Có nhiều sổ kế toán, dễ chọn nhầm database", "AI có thể giúp xác định đúng sổ MISA đang hoạt động không?", "consult", None),
        ("Soát sổ nhiều năm mất nhiều thời gian", "Có thể dùng AI rà soát số dư và tìm điểm bất thường qua nhiều năm không?", "consult", None),
        ("Không biết hóa đơn đầu vào đã được ghi nhận vào sổ mua hàng chưa", "Dùng AI đối chiếu hóa đơn điện tử đầu vào với sổ mua hàng thế nào?", "consult", None),
        ("Khó phát hiện hóa đơn trùng, bị thay thế hoặc nhà cung cấp có cảnh báo", "AI có thể kiểm tra hóa đơn trùng, hóa đơn thay thế và trạng thái người bán không?", "consult", None),
        ("Thiếu chứng từ hoặc khoản chi chưa đủ hồ sơ", "AI có thể tìm các khoản chi thiếu chứng từ trong dữ liệu kế toán không?", "request", None),
        ("Phải tổng hợp số liệu từ nhiều công ty hoặc nhiều phần mềm", "Có thể hợp nhất báo cáo tài chính từ nhiều database và công ty không?", "request", None),
    ]),
    ("Bảo hiểm xã hội và nhân sự", [
        ("Kế toán phải đăng nhập cổng BHXH để tìm thông báo C12", "Có thể nhờ AI tra cứu thông báo C12 BHXH theo năm không?", "view", "du-an/dvc-dvcbaohiemxahoi.html"),
        ("Phải tìm và tải thủ công từng file C12 theo kỳ", "AI có thể tải file PDF C12 của từng tháng không?", "view", "du-an/dvc-dvcbaohiemxahoi.html"),
        ("Phải lặp lại thao tác tra cứu C12 cho nhiều đơn vị", "Có thể tra cứu C12 định kỳ cho nhiều mã đơn vị bằng AI không?", "consult", None),
        ("Khó đối chiếu thông báo C12 với bảng lương và danh sách lao động", "AI có thể đối chiếu C12 BHXH với bảng lương và dữ liệu nhân sự không?", "request", None),
        ("Không phát hiện kịp thời biến động tham gia BHXH", "Có thể tự động cảnh báo lao động tăng giảm hoặc biến động đóng BHXH không?", "request", None),
        ("Mất thời gian tổng hợp bảng lương từ nhiều nguồn", "AI có thể tổng hợp bảng lương từ file chấm công và dữ liệu nhân sự không?", "request", None),
        ("Phải đọc và phân loại nhiều hồ sơ ứng viên", "Có thể dùng AI đọc CV và lập bảng so sánh ứng viên không?", "request", None),
    ]),
    ("Thuế và thông tin doanh nghiệp", [
        ("Cần kiểm tra thông tin pháp lý cơ bản của đối tác", "Tra cứu thông tin công ty theo mã số thuế bằng AI được không?", "consult", None),
        ("Không biết nhà cung cấp có nằm trong danh sách cảnh báo thuế công khai", "AI có thể kiểm tra cảnh báo thuế của nhà cung cấp theo mã số thuế không?", "consult", None),
        ("Muốn rà soát các nhóm cảnh báo thuế công khai của doanh nghiệp", "Có thể tra cứu các trạng thái cảnh báo thuế công khai bằng trợ lý AI không?", "consult", None),
        ("Không biết khi nào phải kê khai và nộp thuế", "Có AI nào nhắc hạn kê khai, nộp thuế cho doanh nghiệp không?", "consult", None),
        ("Hộ kinh doanh mất thời gian tổng hợp doanh thu để chuẩn bị kê khai", "AI có thể tổng hợp doanh thu và chuẩn bị tờ khai thuế nháp cho hộ kinh doanh không?", "consult", None),
        ("Nhận thông báo thuế nhưng khó hiểu nội dung và việc cần làm", "Có thể nhờ AI giải thích thông báo thuế và lập danh sách việc cần xử lý không?", "request", None),
        ("Muốn chuyển thông báo thuế đến kênh số người nộp thuế đang dùng", "Có thể nhận thông báo thuế qua ứng dụng ngân hàng hoặc ví điện tử không?", "consult", None),
    ]),
    ("Thủ tục hành chính cho người dân và doanh nghiệp", [
        ("Không biết mình cần thực hiện thủ tục hành chính nào", "Tôi muốn mở hộ kinh doanh thì cần làm những thủ tục gì?", "consult", None),
        ("Không biết cần chuẩn bị những giấy tờ nào", "Hồ sơ xin cấp phép này cần những giấy tờ gì?", "consult", None),
        ("Khó hiểu hướng dẫn thủ tục dài và nhiều thuật ngữ", "Giải thích thủ tục này bằng ngôn ngữ dễ hiểu và chỉ rõ từng bước giúp tôi.", "consult", None),
        ("Không biết cơ quan nào có thẩm quyền tiếp nhận", "Thủ tục này nộp ở cơ quan nào và theo địa chỉ nào?", "request", None),
        ("Phải tải, điền, in, ký và scan nhiều biểu mẫu", "AI có thể điền trước biểu mẫu hành chính từ thông tin tôi cung cấp không?", "consult", None),
        ("Không biết hồ sơ đã đủ thành phần trước khi nộp chưa", "Kiểm tra giúp tôi hồ sơ này còn thiếu giấy tờ nào trước khi nộp.", "consult", None),
        ("Hồ sơ bị yêu cầu bổ sung nhưng không hiểu lý do", "Giải thích thông báo yêu cầu bổ sung hồ sơ và hướng dẫn tôi cần sửa gì.", "request", None),
        ("Phải đi lại để bổ sung giấy tờ dù đã nộp trực tuyến", "AI có thể chuẩn bị checklist hồ sơ bổ sung để tôi nộp lại online không?", "request", None),
        ("Không biết hồ sơ đang được xử lý đến bước nào", "Tra cứu tình trạng hồ sơ và giải thích bước xử lý hiện tại giúp tôi.", "request", None),
        ("Không biết liên hệ ai khi hồ sơ bị chậm", "Tìm đầu mối liên hệ của cơ quan đang xử lý hồ sơ này giúp tôi.", "request", None),
        ("Không rõ phí và lệ phí phải nộp", "Thủ tục này có những khoản phí và lệ phí nào?", "request", None),
        ("Không biết kết quả đã được cấp hay chưa", "Kiểm tra giúp tôi kết quả giải quyết hồ sơ đã có chưa.", "request", None),
    ]),
    ("Cán bộ và đơn vị tiếp nhận hồ sơ", [
        ("Cán bộ phải hướng dẫn lặp lại cùng một thủ tục cho nhiều người", "Có thể triển khai trợ lý AI hướng dẫn người dân theo từng thủ tục không?", "request", None),
        ("Phải kiểm tra thủ công thành phần của nhiều bộ hồ sơ", "AI có thể kiểm tra tính đầy đủ của hồ sơ trước khi cán bộ thụ lý không?", "request", None),
        ("Phải nhập lại dữ liệu từ giấy tờ và biểu mẫu", "Có thể dùng OCR và AI trích xuất dữ liệu hồ sơ để giảm nhập liệu không?", "request", None),
        ("Phải trả lời nhiều câu hỏi giống nhau qua điện thoại và quầy", "Có thể dùng chatbot AI trả lời câu hỏi thủ tục theo nguồn chính thức không?", "request", None),
        ("Mất thời gian tổng hợp báo cáo hồ sơ theo ngày và tháng", "AI có thể tổng hợp số lượng hồ sơ tiếp nhận, đang xử lý và đã trả kết quả không?", "request", None),
        ("Khó phát hiện hồ sơ sắp quá hạn giải quyết", "Có thể cảnh báo hồ sơ sắp quá hạn SLA cho cán bộ phụ trách không?", "request", None),
        ("Phản ánh, kiến nghị của người dân nằm rải rác nhiều kênh", "AI có thể phân loại và tổng hợp phản ánh, kiến nghị theo chủ đề không?", "request", None),
    ]),
    ("Email, văn phòng và quản trị công việc", [
        ("Mỗi ngày nhận quá nhiều email công việc", "Có thể nhờ AI tìm và lọc email Outlook theo người gửi, chủ đề và ngày không?", "view", "du-an/dvc-office365email.html"),
        ("Mất thời gian đọc email dài và nhiều trao đổi", "Tóm tắt email này và nêu các việc tôi cần thực hiện.", "view", "du-an/dvc-office365email.html"),
        ("Khó tìm lại email cũ theo ngữ cảnh", "Tìm toàn bộ email trao đổi với khách hàng về hợp đồng này giúp tôi.", "view", "du-an/dvc-office365email.html"),
        ("Mất thời gian soạn thư phản hồi", "Soạn giúp tôi email trả lời khách hàng dựa trên nội dung trao đổi trước đó.", "view", "du-an/dvc-office365email.html"),
        ("Muốn gửi email qua AI nhưng vẫn cần kiểm soát", "Soạn email và cho tôi duyệt trước khi gửi đi.", "consult", None),
        ("Công việc và cam kết nằm rải rác trong email", "Đọc email tuần này và lập danh sách công việc, người phụ trách, hạn xử lý.", "consult", None),
        ("Hồ sơ văn bản doanh nghiệp lưu trữ thiếu thống nhất", "AI có thể sắp xếp và chuẩn hóa hồ sơ văn bản theo loại và thời gian không?", "consult", None),
        ("Hợp đồng sắp hết hạn nhưng không được nhắc kịp thời", "Tìm hợp đồng sắp hết hạn và lập lịch nhắc trước cho tôi.", "request", None),
    ]),
    ("Tin nhắn, Zalo và chăm sóc khách hàng", [
        ("Không biết tài khoản SMS còn bao nhiêu tiền", "Hỏi AI số dư tài khoản SMS thương hiệu VMG hiện tại.", "view", "du-an/dvc-portalvmg.html"),
        ("Khó tra cứu lịch sử tin nhắn đã gửi", "Lọc lịch sử SMS đã gửi theo ngày và số điện thoại giúp tôi.", "view", "du-an/dvc-portalvmg.html"),
        ("Cần kiểm tra nhà mạng của số điện thoại", "Tra cứu nhà mạng của danh sách số điện thoại này.", "view", "du-an/dvc-portalvmg.html"),
        ("Nhân viên phải đọc nhiều hội thoại Zalo OA", "Tóm tắt các hội thoại Zalo OA mới và phân loại nhu cầu khách hàng.", "consult", None),
        ("Mất thời gian soạn câu trả lời cho khách hàng", "Soạn bản nháp trả lời khách trên Zalo để nhân viên duyệt.", "consult", None),
        ("Khó quản lý mẫu tin, hạn mức và chất lượng gửi Zalo", "Kiểm tra mẫu tin Zalo OA và hạn mức gửi còn lại giúp tôi.", "consult", None),
        ("Không biết khách hàng nào cần được chăm sóc trước", "Phân loại khách hàng theo nhãn và mức độ cần chăm sóc.", "consult", None),
        ("Không biết nhóm khách hàng đang phàn nàn vấn đề gì", "Tổng hợp các chủ đề khiếu nại phổ biến từ hội thoại khách hàng.", "request", None),
    ]),
    ("Giao thông và giấy tờ phương tiện", [
        ("Chủ xe khó tìm lại giấy đăng ký xe và giấy phép lái xe", "Tra cứu giấy tờ xe và giấy phép lái xe trên tài khoản của tôi.", "view", "du-an/tra-cuu-giay-to-xe-va-giay-phep-lai-xe-bang-tro-ly-ai.html"),
        ("Phải mở từng giấy tờ để đọc thông tin đăng kiểm và phù hiệu", "Đọc thông tin giấy chứng nhận đăng kiểm và phù hiệu xe từ mã QR giúp tôi.", "view", "du-an/doc-giay-chung-nhan-dang-kiem-phu-hieu-xe-tu-ma-qr-bang-tro-ly-ai.html"),
        ("Quên hạn đăng kiểm hoặc bảo hiểm phương tiện", "Theo dõi hạn đăng kiểm và bảo hiểm của các xe trong tài khoản giúp tôi.", "consult", None),
        ("Khó tra cứu lịch sử vi phạm giao thông của xe", "Tra cứu lịch sử vi phạm và biên bản trên tài khoản giao thông của tôi.", "view", "du-an/tra-cuu-giay-to-xe-va-giay-phep-lai-xe-bang-tro-ly-ai.html"),
        ("Đội xe doanh nghiệp phải kiểm tra giấy tờ từng phương tiện", "Tổng hợp tình trạng giấy tờ, đăng kiểm và bảo hiểm của toàn bộ đội xe.", "consult", None),
    ]),
    ("Kinh doanh, bảo hiểm và vận hành", [
        ("Cộng tác viên khó theo dõi đơn hàng và thu nhập bảo hiểm", "AI có thể tổng hợp đơn hàng, sản phẩm và thu nhập cộng tác viên bảo hiểm không?", "consult", None),
        ("Khách hàng không biết quy trình và giấy tờ bồi thường bảo hiểm", "Hướng dẫn tôi các bước và hồ sơ cần có để yêu cầu bồi thường bảo hiểm.", "consult", None),
        ("Chủ nhà phải cập nhật giá phòng Airbnb thủ công từng ngày", "Cập nhật giá phòng Airbnb theo ngày bằng trợ lý AI được không?", "consult", None),
        ("DevOps phải đăng nhập nhiều bảng điều khiển để kiểm tra ứng dụng", "Liệt kê ứng dụng đang chạy trên CapRover và trạng thái triển khai.", "consult", None),
        ("Khó kiểm tra môi trường và container đang chạy", "Kiểm tra danh sách container và môi trường trên Portainer giúp tôi.", "consult", None),
        ("Nhân viên marketing mất thời gian viết nội dung theo từng ngành", "Soạn bài đăng về đăng kiểm, bảo dưỡng xe hoặc bảo hiểm theo ngành.", "view", "du-an/dvc-gptcontentwriter-soan-bai-dang-theo-nganh-bang-tro-ly-ai.html"),
        ("Mất thời gian soạn phương án kỹ thuật và thuyết minh dự án", "Dùng AI soạn phương án kỹ thuật dự án CNTT theo quy chuẩn được không?", "view", "du-an/dvc-contentgenerator-phuong-an-ky-thuat.html"),
        ("Phải đăng nội dung thủ công lên nhiều kênh", "AI có thể tự xuất bản và lên lịch nội dung trên các kênh không?", "request", None),
        ("Khó tổng hợp KPI và báo cáo từ nhiều phòng ban", "Tổng hợp báo cáo tuần của các phòng ban thành một báo cáo điều hành.", "request", None),
        ("Mất thời gian trích xuất thông tin từ hợp đồng PDF", "Đọc hợp đồng PDF và lập bảng các điều khoản, giá trị, thời hạn và nghĩa vụ.", "request", None),
    ]),
]

STATUS = {
    "view": ("Xem", "Đã có bài viết / mô tả năng lực", "view"),
    "consult": ("Tư vấn chi tiết", "Đã có module hoặc mô hình liên quan; cần xác nhận phạm vi", "consult"),
    "request": ("Yêu cầu", "Chưa xác nhận có năng lực sẵn có", "request"),
}


def body_html():
    total = sum(len(rows) for _, rows in GROUPS)
    rows_view = sum(1 for _, rows in GROUPS for _, _, s, _ in rows if s == "view")
    rows_consult = sum(1 for _, rows in GROUPS for _, _, s, _ in rows if s == "consult")
    rows_request = total - rows_view - rows_consult
    parts = [f"""
<section class="dark page-hero"><div class="wrap">
<div class="crumbs"><a href="./">Trang chủ</a> / Nỗi đau và liều thuốc AI</div>
<span class="eyebrow">Pain points → AI solutions</span>
<h1>Nỗi đau và liều thuốc AI</h1>
<p class="lead">Những công việc đang làm người dân và doanh nghiệp mất thời gian, dễ sai sót hoặc khó kiểm soát — cùng cách trợ lý AI và hệ thống kết nối của TORITECH có thể hỗ trợ.</p>
<div class="toolbar"><span class="tag d">{total} tình huống thực tế</span><span class="tag d">{len(GROUPS)} cụm pain</span></div>
</div></section>
<section><div class="wrap">
<div class="prose" style="max-width:900px"><p>Chọn một câu hỏi gần với vấn đề bạn đang gặp. Nếu đã có trang mô tả năng lực, mở bài viết để xem phạm vi. Nếu có module hoặc mô hình liên quan nhưng chưa có bài riêng, hãy yêu cầu TORITECH tư vấn. Những nhu cầu chưa có năng lực được xác nhận có thể gửi yêu cầu để chúng tôi đánh giá khả năng triển khai.</p></div>
<div class="grid g3" style="margin:22px 0">
<div class="card"><b>Đã có bài viết</b><h3>{rows_view}</h3><p class="meta-line">Có trang mô tả năng lực hoặc demo liên quan.</p></div>
<div class="card"><b>Cần tư vấn chi tiết</b><h3>{rows_consult}</h3><p class="meta-line">Có module, dữ liệu hoặc mô hình liên quan; cần xác nhận phạm vi.</p></div>
<div class="card"><b>Gửi yêu cầu</b><h3>{rows_request}</h3><p class="meta-line">Chưa xác nhận có sẵn; TORITECH sẽ đánh giá bài toán.</p></div>
</div>
<div class="table-wrap"><table class="pain-table"><thead><tr><th>Nỗi đau / Ví dụ truy vấn tự nhiên</th><th>Đã có năng lực</th></tr></thead><tbody>"""]
    for idx, (group, items) in enumerate(GROUPS, 1):
        parts.append(f'<tr class="pain-group"><th colspan="2" id="pain-{idx}">{idx}. {escape(group)} <span class="meta-line">({len(items)} tình huống)</span></th></tr>')
        for pain, query, state, href in items:
            label, title, _ = STATUS[state]
            if state == "view":
                action = f'<a class="btn btn-dark btn-sm" href="{escape(href, quote=True)}" aria-label="Xem bài viết liên quan: {escape(pain, quote=True)}">Xem →</a>'
            elif state == "consult":
                subject = "Tư vấn chi tiết: " + pain
                action = f'<a class="btn btn-ghost btn-sm" href="lien-he.html?topic=mcp&amp;subject={escape(subject, quote=True)}" title="{escape(title, quote=True)}">Tư vấn chi tiết</a>'
            else:
                subject = "Yêu cầu đánh giá: " + pain
                action = f'<a class="btn btn-ghost btn-sm" href="lien-he.html?topic=yeucau&amp;subject={escape(subject, quote=True)}" title="{escape(title, quote=True)}">Yêu cầu</a>'
            parts.append(f'<tr><td><b>{escape(pain)}</b><p class="pain-query">“{escape(query)}”</p></td><td class="pain-action">{action}</td></tr>')
    parts.append("""</tbody></table></div>
<p class="meta-line" style="margin-top:14px">Trạng thái phản ánh nội dung và module đã được công bố trong danh mục TORITECH tại thời điểm cập nhật. “Tư vấn chi tiết” không đồng nghĩa mọi biến thể nghiệp vụ đã sẵn sàng; phạm vi tích hợp, quyền truy cập, dữ liệu và kiểm thử cần được xác nhận. “Yêu cầu” là nhu cầu chưa có năng lực được xác nhận, không phải cam kết sẽ triển khai.</p>
</div></section>
<section><div class="wrap"><div class="band"><div><h2>Chưa thấy đúng vấn đề của bạn?</h2><p>Mô tả công việc đang mất thời gian, phần mềm đang sử dụng và kết quả mong muốn. TORITECH sẽ cùng bạn đánh giá khả năng kết nối AI.</p></div><div class="actions"><a class="btn btn-dark" href="lien-he.html?topic=demo">Trao đổi với TORITECH</a></div></div></div></section>
<style>
.table-wrap{overflow-x:auto;border:1px solid var(--line,#dbe3ed);border-radius:14px;background:var(--surface,#fff)}
.pain-table{width:100%;border-collapse:collapse;min-width:640px;margin:0}
.pain-table th,.pain-table td{padding:14px 16px;border-bottom:1px solid var(--line,#e2e8f0);text-align:left;vertical-align:middle}
.pain-table thead th{background:#f1f5f9;color:#0f172a;font-weight:700}
.pain-table .pain-group th{background:#eaf5f7;color:#0f3b48;font-size:1rem;padding:13px 16px}
.pain-table .pain-group .meta-line{display:inline;margin-left:8px;font-size:.78rem;font-weight:500}
.pain-table td:first-child{width:78%}
.pain-query{margin:6px 0 0;color:var(--muted,#64748b);font-size:.92rem}
.pain-action{width:1%;white-space:nowrap;text-align:center!important}
.pain-action .btn{min-width:132px;justify-content:center}
@media(max-width:680px){.pain-table{min-width:570px}.pain-table th,.pain-table td{padding:11px 12px}}
</style>""")
    return "".join(parts)
