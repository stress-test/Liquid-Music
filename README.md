# Cadenza Drip 2.1.3 cho Mochy

**[Tải Cadenza-Drip-2.1.3-NhatNe.mochyymodule.zip](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.1.3-NhatNe.mochyymodule.zip)** · 894 KiB · NhatNe

Trang chủ đặt ảnh tuyển tập và các bài vừa nghe lên trước. Trên màn hình phát, chữ C mạ chrome nằm phía trên đĩa bạc. Ảnh bìa của bài đang phát xoay ở giữa đĩa. Các nút phát, tạm dừng và chuyển bài dùng ánh bạc nhẹ. Thanh tua nằm dưới hàng nút để khi kéo lên, nút phát không đi ngang qua sóng âm.

## Điểm mới của 2.1.3

- Kính của thanh mini giữ đúng độ cong khi đứng yên. Hiệu ứng uốn bắt đầu khi bạn kéo và đi ngược lại khi bạn đổi hướng. Shader bỏ qua vùng đệm trong suốt trước khi tính khúc xạ.
- Khi xoay ngang, hàng nút chừa thêm chỗ cho thanh điều hướng hệ thống. Bạn có thể chạm chữ C và mở trang nghệ sĩ khi bài hát có liên kết đến nghệ sĩ.
- Chạm chữ **C → Tùy chỉnh Cadenza Drip → Trình phát** rồi bật **Chỉ hiện tên bài ở thanh mini** để tăng cỡ tên bài từ 13 lên 15 sp. Chế độ hai dòng giữ nguyên cỡ chữ.
- Khôi phục ảnh đĩa bạc 1.440 × 1.440 px từ bản 2.1.1 để giữ các vân mảnh. Thư viện báo rõ mục nào đang trống, kể cả nhạc đã tải và nhạc trên máy.

<details>
<summary>Thay đổi ở 2.1.1 và 2.1.2</summary>

## Điểm mới của 2.1.1

- Vành CD mỏng hơn, để lộ thêm ảnh bìa. Vòng nhựa ở tâm cho một phần màu bìa xuyên qua khi xoay.
- Nút điều khiển và chữ trên thanh mini dễ nhìn hơn khi lướt qua bìa sáng. Vùng chạm chữ C và sóng âm lớn hơn.
- Tắt **Phổ âm thanh** để thay sóng âm bằng nút thông tin. Nút tìm bằng giọng nói dùng hình micrô riêng.
- Khi xoay ngang ở cửa sổ rộng từ 600 dp, Cadenza giữ thanh điều hướng của module và thu gọn chiều cao của thanh.

## Điểm mới của 2.1.2

- Thanh mini cao hơn và dùng cỡ chữ cân lại để giữ tên bài, nghệ sĩ và nút điều khiển rõ ràng hơn khi Android phóng chữ.
- Thêm tuỳ chọn **Chỉ hiện tên bài ở thanh mini** cho máy đang dùng cỡ chữ rất lớn.

</details>

## Cài đặt và nâng cấp

1. Tải tệp ZIP ở đầu trang và giữ nguyên tệp, không giải nén.
2. Trong Mochy, vào **Cài đặt → Mô-đun → Thêm module → Thêm từ tệp** và chọn tệp ZIP. Nếu dùng tiếng Anh, vào **Settings → Module Manager → Add modules → Add from a file**.
3. Tắt PearMochy và Cadenza 1.x nếu đang bật. Chọn **Cadenza Drip → Bật**. Nếu Mochy vẫn hiện trình phát cũ, vào **Cài đặt → Cadenza Drip** rồi chọn dùng trình phát này.
4. Trong mục **Kéo trình phát**, bật **Mở theo ngón tay bạn**, **Vuốt xuống ở bất kỳ đâu để đóng** và **Tần số quét cao**. Các tùy chọn này áp dụng cho cả ứng dụng.

Các bản Drip 2.x dùng cùng mã `nhatne_cadenza_drip`. Nếu Mochy giữ lại lựa chọn trước đây, bạn có thể vào **Cài đặt → Cadenza Drip → Danh sách trang chủ** và chọn **Nghe gần đây**. Mỗi lần cập nhật sẽ thay thế phiên bản Drip hiện có.

## Dùng thử

- Chạm **After Hours** để tìm nhạc R&B. Mở **Radio** để chọn thể loại hoặc tạo đài từ bài đang phát.
- Kéo thanh mini lên để mở trình phát. Bạn có thể đổi hướng khi đang kéo và vuốt xuống để thu nhỏ. Vuốt xuống thêm khi thanh mini đã thu gọn có thể dừng nhạc và xóa hàng đợi theo cài đặt Mochy.
- Chạm chữ **C** để vào **Góc của bạn**, trái tim để lưu bài, tên nghệ sĩ để mở trang nghệ sĩ và sóng âm giữa hai mốc thời gian để xem thông tin bản phát.
- Chọn **CD tĩnh** nếu muốn bìa đứng yên hoặc **Ảnh bìa** nếu muốn bìa vuông. Trong mục **Liquid Glass**, chọn **Nhẹ**, **Mượt** hoặc **Nét** tùy thiết bị.

## Chất liệu và hiệu năng

Module dành cho [Mochy Music](https://github.com/The-Mochy-Projects/Mochy-Music) 10.6.7 trên Android 13 trở lên. Mochy quản lý phát nhạc, thao tác kéo và nhịp khung hình.

- Vân bạc, vùng phản sáng và vòng nhựa ở tâm CD được dựng sẵn để giảm tải mỗi khung hình. Khi phát nhạc, Mochy xoay lớp ảnh bìa bên dưới. Vùng nhựa bán trong suốt đổi màu theo bìa mà không cần thêm một lượt vẽ hiệu ứng toàn màn hình.
- Lớp kính lấy mẫu trực tiếp từ nội dung phía dưới. Khi mở trình phát, nền theo màu album che dần lớp kính trong khoảng 18% đầu quãng kéo. Khi thu nhỏ, lớp kính hiện lại. Mochy có thể chuyển sang kính mờ trên thiết bị thiếu hỗ trợ.
- Với bản 2.1.3, bộ thử nghiệm Android 15 dùng mã đọc và giải nén ZIP của Mochy 10.6.7 để kiểm tra cài mới và nâng cấp từ 2.0.0 và 2.1.2. Đã thử bốn shader, chữ Việt đến 200%, các hàng nút khi xoay ngang và phép tính kéo đổi hướng. Khúc xạ được kiểm tra bằng Skia với nền thay đổi.
- Các phép thử thành phần chưa xác nhận toàn bộ quy trình trong ứng dụng Mochy. Chưa đo tốc độ khung hình trên điện thoại thật. Khả năng đạt 120 Hz phụ thuộc thiết bị và cài đặt hệ thống.

SHA-256 của ZIP 2.1.3 là `54b491d6ae2906d9b138ae7ddb2865bb7d11f9f7ab78fa2c1eb331018111ae0b`.

## Phiên bản trước

- [Cadenza Drip 2.1.2](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.1.2-NhatNe.mochyymodule.zip)
- [Cadenza Drip 2.1.1](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.1.1-NhatNe.mochyymodule.zip)
- [Cadenza Drip 2.1.0](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.1.0-NhatNe.mochyymodule.zip)
- [Cadenza Drip 2.0.0](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.0.0-NhatNe.mochyymodule.zip)
- [Cadenza 1.1.0](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-1.1.0-NhatNe.mochyymodule.zip)

## Ghi công

Thiết kế của NhatNe kế thừa kỹ thuật kính từ Cadenza 1.x và Mochy. Cadenza ban đầu phát triển từ Pearmochy của Mochy. Phông Manrope đi kèm giấy phép SIL Open Font License trong thư mục `fonts`.
