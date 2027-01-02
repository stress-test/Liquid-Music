[← Liquid Music](README.md)　/　Lịch sử phát hành

# Các phiên bản

## Luma

[**Tải Luma 1.1.0**](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Luma-1.1.0-NhatNe.mochyymodule.zip) · [Xem khi vuốt](docs/assets/luma-swipe.webp) · [Cách cài](README.md#cài-đặt)

- Thêm kiểu **Kính lỏng** cho nút phát, nút yêu thích, nút thu nhỏ, menu và dải phím tắt. Nền trình phát có dải sáng theo màu bìa album.
- Thanh điều hướng và thanh mini lấy màu từ nội dung phía sau. Ánh phản chiếu thay đổi theo độ kéo. Trên ảnh sáng, vùng đặt chữ được giảm sáng riêng.
- Thêm **Chất kính** và **Nút phát** cạnh nhau trong **Chỉnh nhanh**. Khi nâng cấp từ 1.0.0, chọn **Kính lỏng** cho cả hai nếu Mochy vẫn giữ thiết lập cũ.
- Android 13 trở lên hỗ trợ đầy đủ. Các phiên bản cũ dùng hiệu ứng dự phòng tùy bề mặt.

### Luma 1.0.0

[**Tải Luma 1.0.0**](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Luma-1.0.0-NhatNe.mochyymodule.zip) · [Xem bản cũ](docs/assets/luma.webp)

- Trình phát đặt bìa nhạc phía trên, nút phát ở giữa. Bố cục ngang chia bìa và điều khiển thành hai cột.
- Trang chủ và Radio có hai ảnh tuyển tập mở tìm kiếm theo chủ đề. Có thể đổi hoặc ẩn ảnh ở trang chủ.
- Ba nền trình phát, bốn kiểu bìa, sáu màu nhấn, lời bài hát chuyển màu và thanh kính thu gọn.
- Mã riêng `nhatne_luma` giữ các tùy chỉnh của Cadenza tách biệt.

## Cadenza Drip

Chọn số phiên bản để tải trực tiếp gói cài cho Mochy. Các bản **Drip 2.x và 3.0.0** thay thế nhau khi cài. **Cadenza 1.1.0** dùng mã mô-đun riêng.

| Tải ZIP | Thay đổi chính |
| --- | --- |
| [**3.0.0**](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-3.0.0-NhatNe.mochyymodule.zip) | Cadenza Studio với 82 tùy chỉnh, vỏ album hé đĩa bạc và nút phát đổi bên. |
| [2.1.3](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.1.3-NhatNe.mochyymodule.zip) | Sửa kính khi kéo, bố cục ngang và cỡ chữ ở thanh mini. |
| [2.1.2](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.1.2-NhatNe.mochyymodule.zip) | Tăng chiều cao thanh mini, cân lại cỡ chữ khi Android phóng to và thêm tùy chọn chỉ hiện tên bài. |
| [2.1.1](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.1.1-NhatNe.mochyymodule.zip) | Làm mỏng vành CD, mở rộng vùng chạm và khôi phục thanh điều hướng ở cửa sổ ngang rộng từ 600 dp. |
| [2.1.0](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.1.0-NhatNe.mochyymodule.zip) | Đơn giản hóa bố cục, đưa đĩa bạc và bộ nút điều khiển mới vào trình phát. |
| [2.0.0](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.0.0-NhatNe.mochyymodule.zip) | Ra mắt Cadenza Drip với trình phát CD mạ chrome, các trang mới và kính phản hồi theo thao tác kéo. |
| [1.1.0](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-1.1.0-NhatNe.mochyymodule.zip) | Cadenza với chuyển cảnh hai chiều, kính lấy mẫu nền và tùy chỉnh cử chỉ của Mochy. |

## Chi tiết bản 3.0.0

- **Trình phát** đặt tên bài trên bìa. Mặc định, đĩa bạc hé ra bên phải. Bạn có thể đổi phía đĩa hoặc nút phát độc lập.
- **Cadenza Studio** có ba nền, sáu kiểu bìa và tám nhóm thiết lập. Chọn **Studio** giữa thanh điều hướng để bắt đầu.
- **Chỉnh nhanh** mở 12 thiết lập khi đang nghe. Chế độ **Sửa** cho phép chỉnh riêng năm vùng trên trình phát.

[Xem cách chuyển từ Drip 2.x](docs/guide.md#cài-đặt-và-nâng-cấp)

<details>
<summary>Phạm vi kiểm thử bản 3.0.0</summary>

Theo [ghi chú phát hành 3.0.0](https://github.com/stress-test/Liquid-Music/blob/c61f269fe0edb9601beef83cb2c90f68d6b90634/README.md), nhóm phát triển đã thực hiện các phép thử sau.

- Đã kiểm tra ZIP bằng mã đọc, giải nén và phân tích giao diện của Mochy 10.6.7 trong môi trường thử Android 15 với Robolectric. Đã thử cài mới và nâng từ 2.0.0, 2.1.2, 2.1.3, giải mã 40 ảnh và biên dịch 5 shader.
- Đã kiểm tra 7.776 tổ hợp hiển thị trình phát, 192 tổ hợp màn hình khóa và 120 cấu hình thanh điều hướng ở cấp mô hình. Thử chữ Việt dài trên thanh mini với cỡ chữ hệ thống từ 85% tới 200%, các hàng nút dọc và ngang, chuyển tab, danh sách rỗng và phép tính đổi hướng giữa chừng.
- Đã dựng thử bằng Skia với bìa có ảnh, thiếu ảnh, đĩa hai bên và nền thay đổi phía sau kính. Khúc xạ phụ thuộc lớp nền Mochy cung cấp. Nền trình phát phủ dần lên kính trong khoảng 18% đầu của quãng kéo. Hiệu ứng bìa và kính đầy đủ cần Android 13 trở lên.
- Các phép thử trên dùng thành phần của ứng dụng và dữ liệu mô phỏng. Chưa kiểm tra trọn quy trình chạm trong ứng dụng trên điện thoại thật hoặc đo khả năng duy trì 120 Hz.

</details>

## Chi tiết bản 2.1.3

- **Thanh mini** giữ độ cong khi đứng yên. Kính uốn theo hướng ngón tay khi kéo. Shader bỏ qua vùng đệm trong suốt trước khi tính khúc xạ.
- **Màn hình ngang** chừa khoảng trống cho thanh điều hướng hệ thống. Chữ C mở Góc của bạn. Tên nghệ sĩ mở trang tương ứng nếu bài có liên kết.
- **Chế độ chỉ hiện tên bài** tăng cỡ chữ từ 13 lên 15 sp. Chế độ hai dòng giữ nguyên cỡ chữ.
- **Đĩa bạc** dùng lại ảnh 1.440 × 1.440 px từ bản 2.1.1 để giữ vân mảnh.
- **Thư viện** thông báo riêng cho từng mục trống, kể cả nhạc đã tải và nhạc trên máy.

## Chi tiết bản 2.1.1

Vòng nhựa ở tâm CD cho một phần màu bìa xuyên qua. Chữ và nút trên thanh mini dễ nhìn hơn khi lướt qua bìa sáng. Vùng chạm chữ C và sóng âm lớn hơn. Khi tắt **Phổ âm thanh**, nút thông tin thay cho sóng âm. Nút tìm bằng giọng nói dùng biểu tượng micrô riêng.

[Mã SHA-256 của các gói cài](SHA256SUMS) · [Cài đặt và nâng cấp](docs/guide.md#cài-đặt-và-nâng-cấp)
