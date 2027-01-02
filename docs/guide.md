[← Cadenza Drip](../README.md)　/　Hướng dẫn sử dụng

# Cadenza Studio

Mở **Studio** trên thanh điều hướng hoặc chạm chữ **C** trên trình phát. Vuốt ngang hàng dưới hình xem trước để chọn nền. **Cadenza** lấy ánh sáng từ bìa, **Đen** giữ nền tối và **Sương** làm mờ bìa.

## 82 tùy chỉnh

Tám nhóm gồm 29 danh sách lựa chọn, 27 thanh trượt và 26 công tắc của mô-đun.

| Nhóm | Có thể chỉnh |
| --- | --- |
| Bìa và nút phát | Đĩa lộ trái hoặc phải, CD quay hoặc tĩnh, bìa vuông, bìa động nếu có. Đổi kích thước, tốc độ quay, tay thuận, mặt nút, phím tắt, âm lượng, thanh tua, đồng hồ và phổ âm. |
| Chữ và lời bài hát | Ba cỡ tên bài, dòng nghệ sĩ hoặc album, bốn kiểu chữ lời, ẩn điều khiển và hiện bài đang phát trong hàng đợi. |
| Mini và cử chỉ | Bốn cụm nút, dòng phụ, chế độ chỉ hiện tên bài và bo góc kính. |
| Liquid Glass | **Nhẹ**, **Pha lê**, **Kính mờ** hoặc **Tự chỉnh**. Chế độ tự chỉnh mở các tham số quang học và giữ các giá trị riêng khi đổi qua lại giữa các cấu hình. |
| Thanh điều hướng | Đổi ô thứ hai thành Radio, dùng chữ hoặc biểu tượng, chọn dấu mục đang mở, chất liệu, kích thước và phản hồi khi trượt. Bật **Thu gọn khi cuộn** để chỉnh lò xo. |
| Nghe và thư viện | Chọn kệ album, nghệ sĩ hoặc playlist, danh sách bài, lối tắt, thống kê và các khối đề xuất. |
| Màu và cài đặt | Tám màu nhấn, chiều cao dòng, viền, công tắc, thanh trượt và menu nổi. |
| Màn hình khóa | Chọn mặt đĩa, bìa hoặc logo C. Ẩn thông tin bài và các nút riêng trên giao diện khóa của Mochy. Lựa chọn này không thay đổi thông báo hệ thống. |

## Chỉnh ngay khi nghe

1. Chạm biểu tượng hai thanh trượt ở góc trên bên phải để mở **Chỉnh nhanh** với 12 mục.
2. Để sửa bố cục, chạm nút hình đĩa ở hàng dưới và chọn **Sửa** trên thẻ Cadenza trong bộ chọn trình phát của Mochy.
3. Chạm vùng tên bài, bìa, thanh tua, điều khiển hoặc phím tắt để chỉnh riêng. Giữ cụm nút phát rồi kéo lên hoặc xuống để thay đổi tỉ lệ.

Nếu nút hình đĩa đã được gán chức năng khác, vào **Studio → Bìa và nút phát → Phím tắt → Sửa trình phát** để khôi phục.

## Thao tác thường dùng

| Bạn muốn | Mở trong Studio |
| --- | --- |
| Chọn lại đĩa xoay của bản 2.x | **Bìa và nút phát → Kiểu bìa → CD quay** |
| Đưa nút phát sang phải | **Bìa và nút phát → Nút phát → Bên phải** |
| Hiện Radio ở vị trí thứ hai | **Thanh điều hướng → Ô thứ hai → Radio** |
| Thay chữ bằng biểu tượng | **Thanh điều hướng → Nhãn điều hướng → Chỉ biểu tượng** |
| Nghe nhạc mà ít hiệu ứng hơn | **Liquid Glass → Chất kính → Nhẹ** và **Bìa và nút phát → Kiểu bìa → CD tĩnh** |

Kéo thanh mini lên để mở trình phát và vuốt xuống để thu nhỏ. Trong **Mini và cử chỉ**, ba công tắc kéo theo ngón tay, vuốt xuống và tần số quét cao áp dụng cho toàn bộ Mochy.

> Nếu thanh mini đã thu gọn, vuốt xuống thêm một lần có thể dừng phát và xóa hàng đợi tùy cài đặt Mochy.

## Cài đặt và nâng cấp

- **Mochy dùng tiếng Anh** — Mở **Settings → Module Manager → Add modules → Add from a file**. Chọn [gói cài 3.0.0](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-3.0.0-NhatNe.mochyymodule.zip) còn nguyên đuôi `.mochyymodule.zip`.
- **Mochy không nhận tệp** — Tệp `Liquid-Music-main.zip` chứa cả kho mã nguồn. Kiểm tra tên tệp đã tải và đối chiếu [SHA-256](../SHA256SUMS) của gói cài nếu cần.
- **Nâng cấp từ Drip 2.x** — Bản 3.0.0 dùng lại mã `nhatne_cadenza_drip`, các khóa tùy chỉnh cũ và giá trị hợp lệ. Kiểu bìa mặc định mới là **Đĩa lộ bên phải**. Các kiểu cũ nằm ở **Studio → Bìa và nút phát → Kiểu bìa**.
- **Mochy vẫn hiện trình phát cũ** — Tắt PearMochy và Cadenza 1.x, bật Cadenza Drip rồi chọn **Cài đặt → Cadenza Studio → Cadenza**.

## Kiểm thử và giới hạn

Theo [ghi chú phát hành 3.0.0](https://github.com/stress-test/Liquid-Music/blob/c61f269fe0edb9601beef83cb2c90f68d6b90634/README.md), nhóm phát triển đã thực hiện các phép thử sau.

- Đã kiểm tra ZIP bằng mã đọc, giải nén và phân tích giao diện của Mochy 10.6.7 trong môi trường thử Android 15 với Robolectric. Đã thử cài mới và nâng từ 2.0.0, 2.1.2, 2.1.3, giải mã 40 ảnh và biên dịch 5 shader.
- Đã kiểm tra 7.776 tổ hợp hiển thị trình phát, 192 tổ hợp màn hình khóa và 120 cấu hình thanh điều hướng ở cấp mô hình. Thử chữ Việt dài trên thanh mini với cỡ chữ hệ thống từ 85% tới 200%, các hàng nút dọc và ngang, chuyển tab, danh sách rỗng và phép tính đổi hướng giữa chừng.
- Đã dựng thử bằng Skia với bìa có ảnh, thiếu ảnh, đĩa hai bên và nền thay đổi phía sau kính. Khúc xạ phụ thuộc lớp nền Mochy cung cấp. Nền trình phát phủ dần lên kính trong khoảng 18% đầu của quãng kéo. Hiệu ứng bìa và kính đầy đủ cần Android 13 trở lên.
- Các phép thử trên dùng thành phần của ứng dụng và dữ liệu mô phỏng. Chưa kiểm tra trọn quy trình chạm trong ứng dụng trên điện thoại thật hoặc đo khả năng duy trì 120 Hz.

[Báo lỗi kèm thông tin thiết bị](https://github.com/stress-test/Liquid-Music/issues/new?template=bug.yml) · [Xem các phiên bản](../CHANGELOG.md)
