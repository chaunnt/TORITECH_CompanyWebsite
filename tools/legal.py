# -*- coding: utf-8 -*-
"""Nội dung các trang pháp lý & chính sách. Bản công bố trên website – nên được luật sư rà soát trước khi áp dụng chính thức."""

LAWS = ("Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 (hiệu lực 01/01/2026) và Nghị định số 356/2025/NĐ-CP "
        "quy định chi tiết, thay thế Nghị định 13/2023/NĐ-CP")
LAWS_LINKED = ('<a href="https://vanban.chinhphu.vn/default.aspx?classid=1&amp;docid=214590&amp;pageid=27160&amp;typegroupid=3">Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15</a> (hiệu lực 01/01/2026) và '
               '<a href="https://chinhphu.vn/?classid=1&amp;docid=216387&amp;pageid=27160&amp;typegroupid=4">Nghị định 356/2025/NĐ-CP</a> (hiệu lực 01/01/2026)')


# Trang đã cập nhật riêng: đường dẫn -> (phiên bản, ngày hiệu lực). Trang khác dùng VERSION, EFFECTIVE trong site_config.py.
PHIEN_BAN = {
    "dieu-khoan-su-dung.html": ("1.1", "25/12/2026"),
    "chinh-sach-bao-ve-du-lieu-ca-nhan.html": ("1.1", "27/12/2026"),
    "cam-ket-chat-luong-sla.html": ("1.1", "27/12/2026"),
    "chinh-sach-bao-mat-ai-mcp.html": ("1.2", "27/12/2026"),
    "thoa-thuan-xu-ly-du-lieu-dpa.html": ("1.1", "27/12/2026"),
}
TRANG_MCP = '<a href="toritech-mcp-huong-dan-ket-noi-tro-ly-ai-va-danh-sach-module.html">TORITECH MCP</a>'


def ul(*xs):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"


def tbl(head, rows):
    return ("<table><thead><tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table>")


def pages(CO):
    contact = f'hotline/Zalo <a href="tel:{CO["hotline_tel"]}">{CO["hotline"]}</a>' + (f', email <a href="mailto:{CO["email_dpo"]}">{CO["email_dpo"]}</a>' if CO["email_dpo"] else "") + ' hoặc <a href="lien-he.html?topic=dulieu">trang liên hệ</a>'
    name = CO["legal_name"]
    out = []

    # 1. Terms of service
    out.append(("dieu-khoan-su-dung.html", "Điều khoản sử dụng",
                "Điều khoản sử dụng website và dịch vụ phần mềm, API, MCP của TORITECH.",
                "Quy định quyền và nghĩa vụ khi truy cập website và sử dụng phần mềm, API, MCP Server do TORITECH cung cấp.", [
        ("Phạm vi áp dụng", f"<p>Điều khoản này áp dụng giữa {name} (“TORITECH”) và tổ chức, cá nhân truy cập website hoặc sử dụng dịch vụ (“Khách hàng”). Việc sử dụng dịch vụ đồng nghĩa với việc đồng ý với Điều khoản này và các chính sách được dẫn chiếu.</p>"),
        ("Dịch vụ", ul("AI Camera Vision &amp; VMS: phân tích video, quản lý camera và đầu ghi tập trung.", "Nền tảng đặt lịch hẹn &amp; điều phối dịch vụ, thông báo, thanh toán, đối soát.", "MCP Server &amp; AI Agent: kết nối mô hình AI với dịch vụ công và hệ thống của Khách hàng.") + "<p>Phạm vi, cấu hình và mức dịch vụ cụ thể được xác định trong hợp đồng, đơn đặt hàng hoặc gói dịch vụ đã đăng ký.</p>"),
        ("Tài khoản, API key và bảo mật", ul("Khách hàng chịu trách nhiệm bảo mật tài khoản, API key, token do TORITECH cấp và mọi hoạt động phát sinh từ đó.", "Phải thông báo ngay cho TORITECH khi nghi ngờ bị lộ để thu hồi key.", "Không chia sẻ, bán lại hoặc cho bên thứ ba sử dụng key khi chưa có chấp thuận bằng văn bản.")),
        ("Sử dụng được phép", ul("Không dùng dịch vụ để truy cập trái phép hệ thống, dữ liệu của người khác hoặc vượt quá quyền được cấp trên cổng dịch vụ công.", "Không dùng dịch vụ để giám sát, theo dõi cá nhân trái pháp luật.", "Không can thiệp, dò quét, tấn công hoặc làm quá tải hạ tầng.", "Khách hàng chịu trách nhiệm về tính hợp pháp của dữ liệu mình đưa vào hệ thống và về việc có căn cứ xử lý dữ liệu cá nhân.")),
        ("Điều khoản riêng cho TORITECH MCP", f"<p>Áp dụng khi Khách hàng kết nối trợ lý AI với {TRANG_MCP} (torimcp.toritech.vn).</p>" + ul(
            "Mã kết nối (apikey) cấp riêng cho từng Khách hàng. Khách hàng không đăng công khai, không dùng chung với bên ngoài đơn vị và báo ngay khi nghi bị lộ để thu hồi.",
            "Khách hàng chỉ liên kết tài khoản của mình hoặc tài khoản được chủ sở hữu uỷ quyền hợp lệ, và tự nhập thông tin đăng nhập trên biểu mẫu của TORITECH.",
            "Khi đồng ý trên biểu mẫu, Khách hàng uỷ quyền cho hệ thống dùng tài khoản đó để thực hiện yêu cầu của mình. Khách hàng có thể rút lại bằng cách xoá tài khoản đã liên kết hoặc gửi yêu cầu cho TORITECH.",
            "Khách hàng kiểm tra nội dung trước khi xác nhận thao tác gửi, tạo, sửa, xoá hoặc phát sinh chi phí, và chịu trách nhiệm về thao tác đã xác nhận.",
            "Khách hàng tuân thủ điều khoản của hệ thống được kết nối và của nhà cung cấp trợ lý AI. Tên, nhãn hiệu của các hệ thống thuộc chủ sở hữu tương ứng.",
            "Kết quả phụ thuộc hệ thống nguồn và có thể chậm, gián đoạn hoặc thay đổi. Khách hàng đối chiếu với hệ thống nguồn trước khi kê khai, thanh toán hoặc ra quyết định.",
            "Module, giới hạn sử dụng và phí áp dụng theo thông tin TORITECH xác nhận khi cấp mã kết nối.")),
        ("Sở hữu trí tuệ", "<p>Phần mềm, mã nguồn, mô hình, giao diện, tài liệu và thương hiệu TORITECH thuộc quyền sở hữu của TORITECH hoặc bên cấp phép. Khách hàng được cấp quyền sử dụng không độc quyền, không chuyển nhượng trong thời hạn dịch vụ. Dữ liệu của Khách hàng thuộc về Khách hàng.</p>"),
        ("Giới hạn trách nhiệm", "<p>TORITECH nỗ lực duy trì dịch vụ theo Cam kết chất lượng dịch vụ (SLA). Trong phạm vi pháp luật cho phép, TORITECH không chịu trách nhiệm đối với thiệt hại gián tiếp, mất lợi nhuận, hoặc thiệt hại phát sinh từ dữ liệu của cơ quan, hệ thống bên thứ ba (bao gồm cổng dịch vụ công) không chính xác hay gián đoạn. Tổng trách nhiệm bồi thường không vượt quá phí dịch vụ Khách hàng đã thanh toán trong 12 tháng gần nhất, trừ khi hợp đồng quy định khác.</p>"),
        ("Tạm ngừng và chấm dứt", ul("TORITECH có thể tạm ngừng dịch vụ khi Khách hàng vi phạm nghiêm trọng Điều khoản, có dấu hiệu lộ key, hoặc theo yêu cầu của cơ quan có thẩm quyền.", "Khi chấm dứt, dữ liệu được trả lại hoặc xoá theo Thỏa thuận xử lý dữ liệu (DPA).")),
        ("Luật áp dụng và giải quyết tranh chấp", "<p>Điều khoản được điều chỉnh bởi pháp luật Việt Nam. Tranh chấp được ưu tiên giải quyết bằng thương lượng; nếu không thành, được đưa ra Toà án nhân dân có thẩm quyền tại Thành phố Hồ Chí Minh hoặc trọng tài theo thỏa thuận trong hợp đồng.</p>"),
        ("Liên hệ", f"<p>{name} – MST {CO['tax_id']} – {CO['address']}. Liên hệ: {contact}.</p>"),
    ]))

    # 2. Personal data & biometric policy
    out.append(("chinh-sach-bao-ve-du-lieu-ca-nhan.html", "Chính sách bảo vệ dữ liệu cá nhân",
                "Chính sách bảo vệ dữ liệu cá nhân của TORITECH: mục đích xử lý, thời hạn lưu, chia sẻ, quyền của chủ thể dữ liệu và cách gửi yêu cầu. Dữ liệu hình ảnh/sinh trắc học chỉ thuộc phạm vi khi dịch vụ thực tế có xử lý.",
                f"Chính sách này áp dụng cho dữ liệu cá nhân TORITECH thu thập trực tiếp hoặc xử lý theo chỉ dẫn của khách hàng qua website, nền tảng đặt lịch, AI Camera &amp; VMS và MCP. Dữ liệu hình ảnh/sinh trắc học chỉ được xử lý khi tính năng cụ thể được triển khai và có căn cứ pháp lý phù hợp. Căn cứ {LAWS_LINKED}.", [
        ("Vai trò của TORITECH", "<p>TORITECH là <b>bên kiểm soát dữ liệu</b> đối với dữ liệu thu thập trực tiếp qua website và tài khoản khách hàng; là <b>bên xử lý dữ liệu</b> khi vận hành VMS, SaaS đặt lịch hoặc MCP thay cho khách hàng (cơ quan, doanh nghiệp). Trong trường hợp sau, khách hàng là bên kiểm soát và chịu trách nhiệm về căn cứ xử lý; TORITECH xử lý theo chỉ dẫn và Thỏa thuận xử lý dữ liệu (DPA).</p>"),
        ("Loại dữ liệu và mục đích", tbl(["Nguồn", "Dữ liệu", "Mục đích"], [
            ["Form liên hệ website", "Họ tên, đơn vị, số điện thoại, email, nội dung", "Liên hệ tư vấn, gửi báo giá"],
            ["Nền tảng đặt lịch", "Số điện thoại, họ tên, biển số xe, mã đặt lịch; CCCD khi thủ tục yêu cầu", "Giữ chỗ, xác nhận, nhắc lịch, check-in, đối soát"],
            ["AI Camera &amp; VMS", "Hình ảnh, video phương tiện, biển số; hình ảnh khuôn mặt nếu xuất hiện trong khung hình. Dữ liệu sinh trắc học chỉ phát sinh khi tính năng trích xuất/đối sánh đặc trưng nhận dạng được triển khai", "Giám sát an ninh, vận hành, phát hiện sự kiện theo yêu cầu và căn cứ xử lý của bên kiểm soát"],
            ["MCP / AI Agent", "Dữ liệu truy xuất từ hệ thống khách hàng hoặc cổng dịch vụ công trong phạm vi quyền được cấp; nhật ký lệnh", "Thực hiện tác vụ người dùng yêu cầu, kiểm toán"],
        ]) + "<p>Dữ liệu khuôn mặt, sinh trắc học chỉ được xử lý khi bên kiểm soát có căn cứ pháp lý và đã thông báo/thu thập sự đồng ý theo quy định đối với dữ liệu cá nhân nhạy cảm.</p>"),
        ("Dữ liệu khi dùng TORITECH MCP", f"<p>Áp dụng khi tính năng {TRANG_MCP} được triển khai và khách hàng được cấp quyền trong phạm vi dịch vụ đã thỏa thuận.</p>" + ul(
            "<b>Dữ liệu xử lý:</b> thông tin đăng nhập do người dùng tự nhập, thời điểm đồng ý uỷ quyền, phiên đăng nhập, nội dung yêu cầu và dữ liệu hệ thống nguồn trả về.",
            "<b>Mục đích:</b> đăng nhập hệ thống nguồn và thực hiện yêu cầu của người dùng. TORITECH không dùng dữ liệu trong các thành phần MCP do mình kiểm soát cho quảng cáo hoặc huấn luyện mô hình AI của TORITECH; việc nhà cung cấp AI bên thứ ba xử lý dữ liệu để suy luận được điều chỉnh bởi điều khoản và cấu hình của họ.",
            "<b>Bên nhận:</b> hệ thống nguồn mà người dùng kết nối và nhà cung cấp trợ lý AI do người dùng chọn. Nhà cung cấp AI có thể xử lý dữ liệu ngoài Việt Nam theo điều khoản của họ; người dùng cân nhắc trước khi yêu cầu dữ liệu nhạy cảm.",
            "<b>Rút lại sự đồng ý:</b> xoá tài khoản đã liên kết qua trợ lý AI hoặc gửi yêu cầu theo mục “Quy trình tiếp nhận yêu cầu xoá dữ liệu”. Việc rút lại không ảnh hưởng thao tác đã thực hiện trước đó.")),
        ("Thời hạn lưu trữ (Data Retention)", tbl(["Dữ liệu", "Nguyên tắc xác định thời hạn"], [
            ["Video giám sát thô", "Theo cấu hình đã được bên kiểm soát phê duyệt và quy định áp dụng cho từng hệ thống"],
            ["Ảnh/clip sự kiện đã trích", "Đến khi hồ sơ nghiệp vụ liên quan được xử lý xong, tối đa theo yêu cầu bên kiểm soát"],
            ["Dữ liệu đặt lịch", "Trong thời gian cung cấp dịch vụ và thời hạn lưu chứng từ kế toán theo luật"],
            ["Yêu cầu liên hệ", "Theo mục đích xử lý, nghĩa vụ lưu trữ và thời hạn được công bố tại từng biểu mẫu/dịch vụ"],
            ["Thông tin đăng nhập, phiên đã liên kết qua TORITECH MCP", "Theo cấu hình lưu giữ và quy trình thu hồi/xoá được xác định trong hồ sơ kỹ thuật của từng triển khai MCP"],
            ["Liên kết biểu mẫu nhập tài khoản", "Theo thời hạn hiệu lực được cấu hình và thông báo tại biểu mẫu của từng dịch vụ"],
            ["Nhật ký MCP", "Phạm vi sự kiện, thời hạn lưu và quyền truy xuất được xác định theo cấu hình triển khai và hợp đồng"],
        ])),
        ("Ẩn danh hoá và làm mờ", ul("Trước khi chia sẻ ảnh/clip ra ngoài phạm vi nghiệp vụ hoặc dùng để trình diễn, đào tạo hay công bố, dữ liệu nhận dạng như khuôn mặt và biển số phải được làm mờ hoặc phải có căn cứ pháp lý/phê duyệt phù hợp. Cách thực hiện phụ thuộc tính năng và cấu hình của từng hệ thống.", "Báo cáo thống kê công bố rộng rãi cần dùng dữ liệu tổng hợp hoặc đã khử nhận dạng phù hợp; mức độ khử nhận dạng phải được đánh giá theo ngữ cảnh.", "Tài liệu, ảnh chụp màn hình công bố trên website dùng dữ liệu giả lập.")),
        ("Chia sẻ dữ liệu", ul("Không bán dữ liệu cá nhân.", "Chia sẻ cho bên kiểm soát dữ liệu (khách hàng), nhà cung cấp hạ tầng/thông báo/thanh toán khi có sử dụng trong dịch vụ theo hợp đồng và thỏa thuận xử lý dữ liệu tương ứng, hoặc cơ quan nhà nước có thẩm quyền theo yêu cầu hợp pháp.", "Chuyển dữ liệu ra nước ngoài chỉ khi đáp ứng điều kiện và hồ sơ đánh giá tác động theo quy định; thông tin về bên nhận và phạm vi chuyển được xác định theo từng dịch vụ.")),
        ("Biện pháp bảo vệ", "<p>Biện pháp kỹ thuật và tổ chức được xác định theo từng dịch vụ, loại dữ liệu, hệ thống tham gia và vai trò của TORITECH. Với thành phần MCP/API/connector do TORITECH trực tiếp kiểm soát, các biện pháp áp dụng, vị trí xử lý, lưu giữ và nhật ký phải được mô tả trong hồ sơ kỹ thuật hoặc phụ lục hợp đồng tương ứng; không mặc nhiên áp dụng cùng một kiến trúc cho VMS, đặt lịch và MCP.</p>"),
        ("Quyền của chủ thể dữ liệu", "<p>Chủ thể dữ liệu có quyền được biết, đồng ý, rút lại sự đồng ý, truy cập, chỉnh sửa, xoá, hạn chế xử lý, phản đối xử lý, yêu cầu cung cấp dữ liệu, khiếu nại, tố cáo và yêu cầu bồi thường theo quy định.</p>"),
        ("Quy trình tiếp nhận yêu cầu xoá dữ liệu", "<ol><li>Gửi yêu cầu qua " + contact + ", nêu rõ dữ liệu và lý do.</li><li>TORITECH xác minh danh tính người yêu cầu.</li><li>Nếu TORITECH là bên kiểm soát: xử lý và phản hồi trong thời hạn luật định. Nếu là bên xử lý: chuyển yêu cầu tới bên kiểm soát (cơ quan/doanh nghiệp liên quan) và hỗ trợ thực hiện.</li><li>Thông báo kết quả; trường hợp không thể xoá (nghĩa vụ lưu trữ theo luật, hồ sơ xử phạt đang giải quyết…) sẽ nêu rõ căn cứ.</li></ol>"),
        ("Đầu mối bảo vệ dữ liệu cá nhân", f"<p>Bộ phận/nhân sự bảo vệ dữ liệu cá nhân của {name}. Liên hệ: {contact}.</p>"),
    ]))

    # 3. AI & MCP security policy
    out.append(("chinh-sach-bao-mat-ai-mcp.html", "Chính sách bảo mật & quản trị AI / MCP",
                "Phạm vi bảo mật của MCP/API/connector do TORITECH trực tiếp thiết kế, phát triển hoặc vận hành; phân quyền, luồng dữ liệu và phê duyệt theo từng triển khai.",
                "Chính sách mô tả các biện pháp thuộc phạm vi TORITECH trực tiếp kiểm soát trong dịch vụ MCP/API/connector; không thay thế chính sách xử lý dữ liệu của nhà cung cấp mô hình AI bên thứ ba.", [
        ("Nguyên tắc", ul("AI Agent chỉ được phép thực hiện tác vụ trong phạm vi quyền và cấu hình đã được khách hàng phê duyệt.", "Khuyến nghị bắt đầu với quyền đọc; quyền ghi chỉ bật khi đã thống nhất phạm vi và bước phê duyệt.", "Phạm vi truy vết phụ thuộc cấu hình nhật ký của từng triển khai.")),
        ("Phạm vi sử dụng dữ liệu", "<p>TORITECH không sử dụng dữ liệu khách hàng mà mình tiếp nhận hoặc xử lý trong các thành phần MCP/API/connector do TORITECH trực tiếp kiểm soát để huấn luyện, tinh chỉnh hoặc đánh giá mô hình AI của TORITECH. Khi dữ liệu được chuyển tới Claude, ChatGPT, Gemini, Copilot hoặc nhà cung cấp AI khác để suy luận, việc lưu giữ, sử dụng để huấn luyện và xử lý nội bộ của nhà cung cấp đó tuân theo điều khoản, sản phẩm và cấu hình tài khoản tương ứng. TORITECH không tuyên bố kiểm soát các hoạt động nội bộ này.</p>"),
        ("Xác thực và phân quyền", ul("Phương thức xác thực, cấp và thu hồi thông tin truy cập được xác định theo từng triển khai.", "Phân quyền công cụ (tool) và phạm vi dữ liệu theo cấu hình, vai trò và thỏa thuận với khách hàng.", "Không gửi mật khẩu hoặc mã xác minh trong cuộc trò chuyện AI; cơ chế phiên/uỷ quyền phải được mô tả trong hồ sơ kỹ thuật.", "Có thể áp dụng giới hạn tần suất gọi theo cấu hình để giảm nguy cơ lạm dụng.")),
        ("Bảo vệ tài khoản liên kết qua TORITECH MCP", "<p>Chỉ áp dụng khi tính năng liên kết tài khoản được triển khai và xác nhận trong hồ sơ kỹ thuật/hợp đồng của khách hàng. Biểu mẫu, cách tiếp nhận thông tin xác thực, phương thức bảo vệ, thời hạn lưu giữ, thu hồi và xoá phải được mô tả theo đúng triển khai thực tế. Không gửi mật khẩu hoặc mã xác minh trong cuộc trò chuyện AI. Khách hàng chỉ cấp quyền tối thiểu cần thiết.</p>"),
        ("Human-in-the-loop", "<p>Các lệnh có tác động – ghi, sửa, xoá dữ liệu ERP/kế toán, gửi văn bản ra ngoài, thanh toán, nộp hồ sơ – phải được người có thẩm quyền xác nhận trước khi thực thi. Khách hàng cấu hình danh mục lệnh cần duyệt và người duyệt.</p>"),
        ("Nhật ký và truy vết", "<p>Phạm vi sự kiện được ghi nhận, dữ liệu được che/ẩn, thời hạn lưu, quyền truy cập và khả năng xuất báo cáo phụ thuộc cấu hình từng triển khai; các nội dung này phải được xác nhận trong hồ sơ kỹ thuật hoặc hợp đồng. Không mặc nhiên cam kết nhật ký bất biến hoặc ghi nhận mọi sự kiện.</p>"),
        ("Phòng chống rủi ro đặc thù AI", ul("Connector cần coi nội dung lấy từ nguồn ngoài là dữ liệu, không phải mệnh lệnh; biện pháp giảm rủi ro prompt injection phải được kiểm tra theo từng connector.", "Thiết kế phản hồi cần tránh đưa key, token, mật khẩu hoặc thông tin xác thực vào kết quả trả cho AI client.", "Phân tách dữ liệu giữa các khách hàng cần được xác định và kiểm thử theo kiến trúc triển khai.")),
        ("Sự cố", "<p>Quy trình ứng phó sự cố, đầu mối tiếp nhận, khả năng thu hồi thông tin truy cập, khoanh vùng, thông báo và phối hợp xử lý được xác định trong hồ sơ vận hành/hợp đồng của từng dịch vụ. Khi có dữ liệu cá nhân bị ảnh hưởng, các bên thực hiện nghĩa vụ thông báo theo quy định áp dụng.</p>"),
    ]))

    # 4. Government data disclaimer
    out.append(("mien-tru-trach-nhiem-dich-vu-cong.html", "Tuyên bố miễn trừ trách nhiệm dữ liệu dịch vụ công",
                "Phân định vai trò trung gian công nghệ của TORITECH khi cung cấp MCP tra cứu dịch vụ công.",
                "TORITECH cung cấp công cụ hỗ trợ kết nối và tổng hợp thông tin từ cổng dịch vụ công để tối ưu trải nghiệm người dùng.", [
        ("Vai trò trung gian công nghệ", "<p>TORITECH <b>không phải là cơ quan nhà nước</b>, không đại diện và không phát ngôn thay cho BHXH Việt Nam, cơ quan thuế, Cục Cảnh sát giao thông, Cục Đăng kiểm hay bất kỳ cơ quan nào. Các connector chỉ thao tác trên tài khoản mà chính người dùng được cấp hợp pháp.</p>"),
        ("Nguồn dữ liệu", "<p>Dữ liệu gốc thuộc về và phụ thuộc vào cổng thông tin chính thức của cơ quan nhà nước <b>tại thời điểm truy vấn</b>. Kết quả do AI tổng hợp chỉ mang tính hỗ trợ; khi có khác biệt, thông tin trên cổng chính thức và văn bản của cơ quan có thẩm quyền là căn cứ.</p>"),
        ("Gián đoạn và thay đổi", "<p>Cổng dịch vụ công có thể bảo trì, thay đổi giao diện hoặc giới hạn truy cập. TORITECH không chịu trách nhiệm về gián đoạn hay sai lệch phát sinh từ phía cổng, nhưng sẽ cập nhật connector trong thời gian hợp lý.</p>"),
        ("Trách nhiệm của người dùng", ul("Chỉ sử dụng tài khoản, mã đơn vị mình được quyền truy cập.", "Kiểm tra lại thông tin trước khi dùng cho kê khai, nộp tiền, quyết định pháp lý.", "TORITECH không yêu cầu chuyển tiền vào tài khoản cá nhân dưới danh nghĩa cơ quan nhà nước.")),
    ]))

    # 5. DPA
    out.append(("thoa-thuan-xu-ly-du-lieu-dpa.html", "Thỏa thuận xử lý dữ liệu (DPA)",
                "Mẫu Thỏa thuận xử lý dữ liệu giữa khách hàng (bên kiểm soát) và TORITECH (bên xử lý) cho VMS, SaaS đặt lịch và MCP.",
                f"Mẫu điều khoản áp dụng khi TORITECH xử lý dữ liệu cá nhân thay cho khách hàng, căn cứ {LAWS}; tham chiếu GDPR với khách hàng có yếu tố quốc tế.", [
        ("Các bên và phạm vi", "<p><b>Bên kiểm soát:</b> khách hàng (cơ quan, doanh nghiệp) quyết định mục đích và phương tiện xử lý. <b>Bên xử lý:</b> " + name + ". Phạm vi: dữ liệu khách hàng đưa lên VMS, nền tảng đặt lịch, hoặc kết nối qua MCP trong thời hạn hợp đồng.</p>"),
        ("Nghĩa vụ của bên xử lý", ul("Chỉ xử lý theo chỉ dẫn bằng văn bản của bên kiểm soát.", "Bảo đảm nhân sự tiếp cận dữ liệu có cam kết bảo mật.", "Áp dụng biện pháp kỹ thuật và tổ chức phù hợp với loại dịch vụ, phạm vi dữ liệu và kiến trúc đã thỏa thuận; các biện pháp cụ thể được ghi tại phụ lục kỹ thuật của từng dịch vụ. Không mặc nhiên hiểu một biện pháp của MCP là áp dụng cho VMS hoặc nền tảng đặt lịch.", "Hỗ trợ bên kiểm soát thực hiện quyền của chủ thể dữ liệu và đánh giá tác động.", "Thông báo cho bên kiểm soát khi phát hiện vi phạm dữ liệu, không chậm trễ quá thời hạn luật định.", "Không dùng dữ liệu cho mục đích riêng, kể cả huấn luyện AI.")),
        ("Bên xử lý phụ", "<p>Danh sách bên xử lý phụ, vai trò, hệ thống và dịch vụ tham gia xử lý được thông báo và ghi nhận tại phụ lục của từng dịch vụ. Việc sử dụng bên xử lý phụ tuân theo hợp đồng và quy định áp dụng; không mặc định một nhà cung cấp hoặc vị trí hạ tầng cho mọi dịch vụ.</p>"),
        ("Vị trí dữ liệu và chuyển ra nước ngoài", "<p>Vị trí lưu trữ, hệ thống tham gia xử lý và việc chuyển dữ liệu qua biên giới phải được xác định trong phụ lục của từng dịch vụ. Đối với MCP, cần phân biệt dữ liệu được xử lý trong thành phần do TORITECH kiểm soát với dữ liệu được chuyển tới nhà cung cấp AI bên thứ ba để suy luận. Không mặc nhiên cam kết mọi dữ liệu của mọi dịch vụ đều được lưu trữ tại Việt Nam.</p>"),
        ("Kiểm tra, đánh giá", "<p>Bên kiểm soát được yêu cầu báo cáo, bằng chứng tuân thủ và kiểm tra định kỳ với thông báo trước hợp lý.</p>"),
        ("Kết thúc xử lý", "<p>Khi hợp đồng chấm dứt, TORITECH trả lại dữ liệu theo định dạng thông dụng và/hoặc xoá toàn bộ bản sao trong thời hạn thỏa thuận, trừ dữ liệu phải lưu theo luật; có biên bản xác nhận.</p>"),
        ("Phụ lục", tbl(["Phụ lục", "Nội dung"], [["A", "Mô tả hoạt động xử lý: loại dữ liệu, chủ thể, mục đích, thời hạn"], ["B", "Biện pháp kỹ thuật và tổ chức"], ["C", "Danh sách bên xử lý phụ"]]) + '<p>Bản DPA để ký được cung cấp theo yêu cầu: <a href="lien-he.html?topic=hoso">liên hệ</a>.</p>'),
    ]))

    # 6. SLA
    out.append(("cam-ket-chat-luong-sla.html", "Mức dịch vụ và hỗ trợ kỹ thuật theo hợp đồng",
                "Khung xác định mức sẵn sàng, thời gian phản hồi, sao lưu và khôi phục cho từng dịch vụ TORITECH; chỉ tiêu cụ thể được xác nhận trong hợp đồng/phụ lục SLA.",
                "Trang này giải thích cách xác định mức dịch vụ, hỗ trợ sự cố, sao lưu và khôi phục. TORITECH không áp dụng mặc định một tỷ lệ uptime, thời gian phản hồi, RPO hoặc RTO chung cho mọi sản phẩm; chỉ tiêu có hiệu lực khi được ghi rõ trong phụ lục SLA đã ký.", [
        ("Mức sẵn sàng (Uptime)", "<p>Thời gian sẵn sàng, phạm vi đo, lịch bảo trì, ngoại lệ và cách tính bồi hoàn được xác định riêng trong phụ lục SLA đã ký cho từng dịch vụ. Không áp dụng mặc định một tỷ lệ uptime chung cho mọi sản phẩm hoặc mô hình triển khai.</p>"),
        ("Phân loại và thời gian phản hồi sự cố", "<p>Mức độ sự cố, đầu mối tiếp nhận, thời gian phản hồi, thời gian khắc phục hoặc giải pháp tạm được thỏa thuận theo từng dịch vụ trong phụ lục SLA. Các mốc thời gian chỉ có hiệu lực khi được ghi rõ trong hợp đồng đã ký.</p>"),
        ("Sao lưu và khôi phục", "<p>Phạm vi sao lưu, chu kỳ, vị trí bản sao, thời gian lưu, RPO và RTO được xác định theo kiến trúc và phụ lục SLA của từng dịch vụ. Không mặc nhiên cam kết cùng một vị trí lưu trữ, chu kỳ sao lưu hoặc chỉ số khôi phục cho mọi khách hàng.</p>"),
        ("Báo cáo và bồi hoàn", "<p>Tần suất báo cáo, dữ liệu đo, điều kiện xác định vi phạm và cơ chế bồi hoàn (nếu có) được quy định trong phụ lục SLA đã ký của từng dịch vụ. Không mặc định mọi gói dịch vụ đều có cùng chế độ báo cáo hoặc tín dụng bồi hoàn.</p>"),
        ("Tiêu chuẩn & quy chuẩn kỹ thuật áp dụng", ul("QCVN 103:2024/BGTVT – yêu cầu hình ảnh giám sát tại cơ sở đăng kiểm (đối với giải pháp camera đăng kiểm).", "ONVIF Profile S/T, RTSP – kết nối camera, đầu ghi.", "Model Context Protocol (MCP), OAuth 2.0, TLS.", f"{LAWS}.", "Luật Dữ liệu số 60/2024/QH15; Luật Giao dịch điện tử số 20/2023/QH15.")),
    ]))

    # 7. Payment & refund
    out.append(("chinh-sach-thanh-toan-hoan-huy.html", "Chính sách thanh toán, hoàn huỷ & gia hạn",
                "Phương thức thanh toán, hoá đơn điện tử, điều kiện hoàn tiền, gia hạn và xử lý quá hạn cho dịch vụ TORITECH.",
                "Áp dụng cho gói dịch vụ đăng ký trực tuyến và hợp đồng dịch vụ của TORITECH.", [
        ("Phương thức thanh toán", ul(f"Chuyển khoản vào tài khoản doanh nghiệp đứng tên {name}.", "Cổng thanh toán, ví điện tử được tích hợp tại thời điểm đăng ký (nếu có).", "TORITECH không yêu cầu chuyển tiền vào tài khoản cá nhân.")),
        ("Hoá đơn điện tử", "<p>TORITECH xuất hoá đơn điện tử theo quy định về hoá đơn, chứng từ sau khi nhận thanh toán; thông tin xuất hoá đơn do khách hàng cung cấp.</p>"),
        ("Gia hạn", ul("Gói theo tháng/năm được thông báo gia hạn trước ngày hết hạn.", "Tự động gia hạn chỉ áp dụng khi khách hàng đã bật tuỳ chọn này.", "Quá hạn thanh toán: dịch vụ có thể bị giới hạn sau thời gian ân hạn đã thông báo; dữ liệu được giữ theo DPA.")),
        ("Huỷ gói và hoàn tiền", ul("Khách hàng có thể huỷ trước kỳ gia hạn tiếp theo.", "Hoàn tiền toàn bộ nếu TORITECH không kích hoạt được dịch vụ trong 03 ngày làm việc kể từ khi nhận thanh toán.", "Hoàn tiền theo tỷ lệ thời gian chưa sử dụng nếu TORITECH ngừng cung cấp dịch vụ hoặc dịch vụ gián đoạn kéo dài vượt mức SLA.", "Thời gian hoàn tiền: tối đa 15 ngày làm việc qua phương thức thanh toán ban đầu.")),
        ("Bảo vệ người tiêu dùng", "<p>Chính sách được áp dụng phù hợp Luật Bảo vệ quyền lợi người tiêu dùng số 19/2023/QH15 và Luật Thương mại điện tử số 122/2025/QH15. Khiếu nại gửi qua " + contact + ".</p>"),
    ]))

    # 8. Cookie
    out.append(("chinh-sach-cookie.html", "Chính sách Cookie",
                "Website TORITECH chỉ dùng cookie/bộ nhớ trình duyệt thiết yếu và không cài mã theo dõi quảng cáo.",
                "Giải thích loại cookie, bộ nhớ trình duyệt website sử dụng và cách bạn kiểm soát.", [
        ("Cookie website đang dùng", tbl(["Loại", "Mục đích", "Trạng thái"], [["Thiết yếu", "Ghi nhớ lựa chọn cookie (localStorage: tori-cookie-v1)", "Luôn bật"], ["Phân tích (Analytics)", "Đo lượt truy cập", "Không sử dụng"], ["Tiếp thị (Marketing)", "Quảng cáo, theo dõi chéo trang", "Không sử dụng"]]) + "<p>Font chữ được tải từ Google Fonts; nhà cung cấp có thể ghi nhận địa chỉ IP kỹ thuật khi tải font. Các nút chia sẻ chỉ mở trang của mạng xã hội khi bạn bấm.</p>"),
        ("Kiểm soát", '<p>Bạn có thể thay đổi lựa chọn bất kỳ lúc nào bằng nút <button type="button" class="tool" data-cookie-reset>Tuỳ chọn cookie</button> hoặc xoá dữ liệu trang trong cài đặt trình duyệt.</p>'),
        ("Cập nhật", "<p>Nếu website bổ sung công cụ phân tích hoặc tiếp thị, banner đồng ý sẽ yêu cầu bạn chọn trước khi kích hoạt, và chính sách này được cập nhật.</p>"),
    ]))
    return out
