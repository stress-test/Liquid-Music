# Cadenza Drip 3.0.0 cho Mochy

**[Cadenza-Drip-3.0.0-NhatNe.mochyymodule.zip](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-3.0.0-NhatNe.mochyymodule.zip)** · 748 KiB · NhatNe

Trình phát mới đặt tên bài lên trên bìa. Đĩa bạc lộ ra từ cạnh vỏ album, nút phát nằm về phía tay thuận. Từ thanh **Nghe · Mới · Studio · Kho · Tìm**, mở **Studio** để đổi nền và chỉnh từng phần. Bạn cũng có thể chạm chữ **C** trên trình phát để tới đây.

## Cài đặt và nâng cấp

1. Tải tệp ZIP ở đầu trang và giữ nguyên đuôi tệp. Không giải nén.
2. Trong [Mochy Music](https://github.com/The-Mochy-Projects/Mochy-Music) 10.6.7, vào **Cài đặt → Mô-đun → Thêm module → Thêm từ tệp**. Giao diện tiếng Anh dùng **Settings → Module Manager → Add modules → Add from a file**.
3. Chọn tệp ZIP rồi bật **Cadenza Drip**. Nếu đang bật PearMochy hoặc Cadenza 1.x, hãy tắt giao diện đó để tránh hai module cùng thay thanh điều hướng.
4. Nếu Mochy vẫn hiện kiểu phát cũ, vào **Cài đặt → Cadenza Studio** và chạm **Cadenza** dưới hình xem trước. Các lựa chọn nền nằm cùng hàng, có thể cuộn ngang.

Drip 3.0.0 dùng lại mã `nhatne_cadenza_drip` để cập nhật bản 2.x. Các tùy chọn cũ giữ nguyên tên khóa và giá trị hợp lệ. Lựa chọn CD tĩnh, CD quay và bìa vuông chuyển vào **Studio → Bìa và nút phát → Kiểu bìa**. Mặc định mới là **Đĩa lộ bên phải**.

## Chỉnh ngay khi nghe

- Chạm biểu tượng hai thanh trượt ở góc trên bên phải để mở **Chỉnh nhanh** với 12 mục.
- Chạm nút hình đĩa ở hàng dưới, chọn **Sửa** trên thẻ Cadenza trong bộ chọn trình phát của Mochy. Chạm một trong năm vùng để sửa tên bài, bìa, thanh tua, điều khiển hoặc phím tắt. Khi đang sửa, giữ cụm nút phát rồi kéo lên hoặc xuống để thay đổi tỉ lệ.
- Nếu đã gán nút hình đĩa sang chức năng khác, vào **Studio → Bìa và nút phát → Phím tắt → Sửa trình phát** để khôi phục.
- Kéo thanh mini lên để mở, vuốt xuống để thu nhỏ. Mục **Mini và cử chỉ** có ba công tắc dùng chung của Mochy cho thao tác kéo theo ngón tay, vuốt xuống và tần số quét cao. Vuốt xuống lần nữa khi thanh mini đã thu gọn có thể dừng phát và xóa hàng đợi tùy cài đặt ứng dụng.

## 82 tùy chỉnh trong Cadenza Studio

Ba kiểu nền gồm **Cadenza** lấy ánh sáng từ bìa, **Đen** và **Sương** làm mờ bìa. Tám nhóm bên dưới có 29 danh sách lựa chọn, 27 thanh trượt và 26 công tắc riêng của module.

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

## Kiểm thử và giới hạn

- Đã kiểm tra ZIP bằng mã đọc, giải nén và phân tích giao diện của Mochy 10.6.7 trong môi trường thử Android 15 với Robolectric. Đã thử cài mới và nâng từ 2.0.0, 2.1.2, 2.1.3, giải mã 40 ảnh và biên dịch 5 shader.
- Đã kiểm tra 7.776 tổ hợp hiển thị trình phát, 192 tổ hợp màn hình khóa và 120 cấu hình thanh điều hướng ở cấp mô hình. Thử chữ Việt dài trên thanh mini với cỡ chữ hệ thống từ 85% tới 200%, các hàng nút dọc và ngang, chuyển tab, danh sách rỗng và phép tính đổi hướng giữa chừng.
- Đã dựng thử bằng Skia với bìa có ảnh, thiếu ảnh, đĩa hai bên và nền thay đổi phía sau kính. Khúc xạ phụ thuộc lớp nền Mochy cung cấp. Nền trình phát phủ dần lên kính trong khoảng 18% đầu của quãng kéo. Hiệu ứng bìa và kính đầy đủ cần Android 13 trở lên.
- Các phép thử trên dùng thành phần của ứng dụng và dữ liệu mô phỏng. Chưa kiểm tra trọn quy trình chạm trong ứng dụng trên điện thoại thật hoặc đo khả năng duy trì 120 Hz.

SHA-256 của ZIP 3.0.0 là `95a117b62ef96cb6fca9ce53e43b24703b79adf80ca9c4a42f2ff0a0c07b63fb`.

## Phiên bản trước

- [Cadenza Drip 2.1.3](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.1.3-NhatNe.mochyymodule.zip)
- [Cadenza Drip 2.1.2](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.1.2-NhatNe.mochyymodule.zip)
- [Cadenza Drip 2.1.1](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.1.1-NhatNe.mochyymodule.zip)
- [Cadenza Drip 2.1.0](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.1.0-NhatNe.mochyymodule.zip)
- [Cadenza Drip 2.0.0](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.0.0-NhatNe.mochyymodule.zip)
- [Cadenza 1.1.0](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-1.1.0-NhatNe.mochyymodule.zip)

<details>
<summary>Nhật ký bản 2.1.x</summary>

### Điểm mới của 2.1.3

- Kính của thanh mini giữ đúng độ cong khi đứng yên. Hiệu ứng uốn bắt đầu khi bạn kéo và đi ngược lại khi bạn đổi hướng. Shader bỏ qua vùng đệm trong suốt trước khi tính khúc xạ.
- Khi xoay ngang, hàng nút chừa thêm chỗ cho thanh điều hướng hệ thống. Bạn có thể chạm chữ C và mở trang nghệ sĩ khi bài hát có liên kết đến nghệ sĩ.
- Chạm chữ **C → Tùy chỉnh Cadenza Drip → Trình phát** rồi bật **Chỉ hiện tên bài ở thanh mini** để tăng cỡ tên bài từ 13 lên 15 sp. Chế độ hai dòng giữ nguyên cỡ chữ.
- Khôi phục ảnh đĩa bạc 1.440 × 1.440 px từ bản 2.1.1 để giữ các vân mảnh. Thư viện báo rõ mục nào đang trống, kể cả nhạc đã tải và nhạc trên máy.

### Điểm mới của 2.1.1

- Vành CD mỏng hơn, để lộ thêm ảnh bìa. Vòng nhựa ở tâm cho một phần màu bìa xuyên qua khi xoay.
- Nút điều khiển và chữ trên thanh mini dễ nhìn hơn khi lướt qua bìa sáng. Vùng chạm chữ C và sóng âm lớn hơn.
- Tắt **Phổ âm thanh** để thay sóng âm bằng nút thông tin. Nút tìm bằng giọng nói dùng hình micrô riêng.
- Khi xoay ngang ở cửa sổ rộng từ 600 dp, Cadenza giữ thanh điều hướng của module và thu gọn chiều cao của thanh.

### Điểm mới của 2.1.2

- Thanh mini cao hơn và dùng cỡ chữ cân lại để giữ tên bài, nghệ sĩ và nút điều khiển rõ ràng hơn khi Android phóng chữ.
- Thêm tuỳ chọn **Chỉ hiện tên bài ở thanh mini** cho máy đang dùng cỡ chữ rất lớn.

</details>

## Ghi công

Thiết kế của NhatNe kế thừa kỹ thuật kính từ Cadenza 1.x và Mochy. Cadenza ban đầu phát triển từ Pearmochy của Mochy. Phông Manrope đi kèm giấy phép SIL Open Font License trong thư mục `fonts`.
