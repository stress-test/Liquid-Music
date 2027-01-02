<h1 align="center"><img src="luma/images/bloom.png" width="32" alt="Hoa Luma"> Luma</h1>
<p align="center">
  Liquid Glass cho Mochy Music · NhatNe<br>
  <a href="https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Luma-1.1.0-NhatNe.mochyymodule.zip"><strong>Tải Luma 1.1.0 ↓</strong></a> · 440 KiB · <a href="#cài-đặt">Cài đặt</a> · <a href="docs/assets/luma-swipe.webp">Xem khi vuốt</a> · <a href="docs/cadenza.md">Cadenza Drip</a>
</p>

<p align="center">
  <img src="docs/assets/luma-glass.webp" alt="Trình phát Luma và hai thanh kính trên nền hoàng hôn và phố đêm" width="100%"><br>
  <sub>Bản dựng từ shader Luma với ảnh mẫu. Hai khung bên phải phóng to thanh mini và thanh điều hướng.</sub>
</p>

## Cài đặt

Luma chạy trong [Mochy Music](https://github.com/The-Mochy-Projects/Mochy-Music/releases/latest). Hướng dẫn dùng tên nút của Mochy 10.6.7. Android 13 trở lên hỗ trợ đầy đủ hiệu ứng kính.

**Đã dùng Luma 1.0?** [Tải bản 1.1.0](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Luma-1.1.0-NhatNe.mochyymodule.zip), nhập ZIP trong **Cài đặt → Mô-đun → + Thêm module → Thêm module từ tệp zip** rồi xác nhận cập nhật. Nếu Mochy giữ lựa chọn cũ, chạm **bông hoa → Chỉnh nhanh** và chọn **Kính lỏng** ở cả **Chất kính** và **Nút phát**.

### Cài lần đầu

1. [Tải Luma-1.1.0-NhatNe.mochyymodule.zip](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Luma-1.1.0-NhatNe.mochyymodule.zip) và **giữ nguyên ZIP**.
2. Mở **Cài đặt → Mô-đun** trong Mochy. Nếu đang dùng Cadenza, chạm bánh răng trên trang **Nghe**. Nếu dùng giao diện gốc, vào **Thư viện** và chạm ảnh đại diện góc trên bên phải.
3. Nếu có **Cadenza Drip** hoặc **PearMochy** đang bật, mở **Giao diện**, tắt mô-đun đó rồi trở lại trang quản lý. Bạn có thể giữ cả hai gói trong máy.
4. Cuộn xuống cuối trang, chọn **+ Thêm module → Thêm module từ tệp zip**. Chọn tệp Luma trong **Tải xuống**.
5. Nhấn **Thêm Luma**, rồi gạt **Bật** trên trang Luma. Phát một bài và kéo thanh mini lên. Biểu tượng hoa phía trên bìa mở trang **Giao diện Luma**.

<details>
<summary>Mochy dùng tiếng Anh hoặc vẫn hiện trình phát cũ</summary>

- **Tiếng Anh** — Vào **Settings → Module Manager → + Add modules → Add zip module**, chọn ZIP rồi nhấn **Add Luma → Enable**.
- **Giao diện cũ vẫn hiện** — Mở **Cài đặt → Mô-đun → Giao diện → Luma**. Nếu có nút **Đưa giao diện này lên trên cùng**, hãy chạm nút đó. Sau đó mở **Cài đặt → Giao diện Luma** và chạm **Luma** dưới hình xem trước.
- **Quay lại Cadenza** — Tắt Luma trong **Giao diện** và bật lại Cadenza Drip. Hai mô-đun có mã riêng.

</details>

## Khi vuốt qua thanh điều hướng

Giữ một biểu tượng rồi kéo sang bên. Thấu kính di chuyển theo ngón tay, phóng nhẹ biểu tượng bên dưới và làm cong nền ở mép. Trên trang chỉ có một màu, bạn sẽ thấy rõ viền sáng hơn phần khúc xạ. Thử cuộn qua hàng bìa album để thấy sự khác biệt.

<p align="center">
  <img src="docs/assets/luma-swipe.webp" width="624" alt="Thấu kính dịch chuyển qua năm thẻ khi ảnh nền trượt phía sau"><br>
  <sub>Mô phỏng cử chỉ với shader chuyển sang OpenGL ES. Hình trên máy còn phụ thuộc mức làm mờ của Mochy.</sub>
</p>

## Chỉnh theo ý bạn

Chạm **bông hoa** ở đầu trình phát để mở toàn bộ 80 tùy chọn, hoặc **hai thanh trượt** ở hàng dưới để chỉnh nhanh.

| Bạn muốn | Mở trong Giao diện Luma |
| --- | --- |
| Đổi giữa nền theo màu bìa, nền mờ và nền đen | **Nền trình phát → Luma, Sương hoặc Đêm** |
| Đổi bìa tròn, vuông, bo mềm hoặc động | **Bìa và nút phát → Kiểu bìa** |
| Đổi ảnh đầu trang hoặc ẩn ảnh | **Chỉnh nhanh → Ảnh đầu trang** |
| Chỉnh độ cong, độ mờ và độ sáng viền | **Liquid Glass → Chất kính → Tự chỉnh** |
| Bật lại kính trên nút phát | **Liquid Glass → Kính ở nút bấm**, sau đó **Chỉnh nhanh → Nút phát → Kính lỏng** |
| Giảm hiệu ứng kính | **Liquid Glass → Chất kính → Nhẹ** |
| Đổi nút chỉnh âm thành hẹn giờ ngủ | **Bìa và nút phát → Phím tắt → Hẹn giờ ngủ** |

Chạm **Golden Hour** để tìm nhạc acoustic hoặc **Night Drive** để tìm synthwave. Muốn nghe nhạc dựa trên bài hiện tại, chọn biểu tượng **Radio** ở giữa thanh điều hướng rồi nhấn **Tạo radio từ bài đang phát**.

## Dự án

[Mã nguồn Luma](luma/) · [Đóng gói và kiểm thử](CONTRIBUTING.md) · [Mọi phiên bản](CHANGELOG.md) · [SHA-256](SHA256SUMS) · [Báo lỗi](https://github.com/stress-test/Liquid-Music/issues/new?template=bug.yml)

Luma kế thừa kỹ thuật kính và một số trang thư viện từ Cadenza Drip và Mochy. Phông [Manrope](luma/fonts/OFL.txt) và biểu tượng [Lucide](luma/images/LICENSE.txt) đi kèm giấy phép trong gói cài.
