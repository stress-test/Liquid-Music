# Cadenza Drip 2.1.1 cho Mochy

**[Tải Cadenza-Drip-2.1.1-NhatNe.mochyymodule.zip](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.1.1-NhatNe.mochyymodule.zip)** · 983 KiB · NhatNe

Trang chủ đặt ảnh tuyển tập và các bài vừa nghe lên trước. Trên màn hình phát, chữ C mạ chrome nằm phía trên đĩa bạc. Ảnh bìa của bài đang phát xoay ở giữa đĩa. Các nút phát, tạm dừng và chuyển bài dùng ánh bạc nhẹ. Thanh tua nằm dưới hàng nút để khi kéo lên, nút phát không đi ngang qua sóng âm.

## Điểm mới của 2.1.1

- Vành CD mỏng hơn, để lộ thêm ảnh bìa. Vòng nhựa ở tâm cho một phần màu bìa xuyên qua khi xoay.
- Nút điều khiển và chữ trên thanh mini dễ nhìn hơn khi lướt qua bìa sáng. Vùng chạm chữ C và sóng âm lớn hơn.
- Tắt **Phổ âm thanh** để thay sóng âm bằng nút thông tin. Nút tìm bằng giọng nói dùng hình micrô riêng.
- Khi xoay ngang ở cửa sổ rộng từ 600 dp, Cadenza giữ thanh điều hướng của module và thu gọn chiều cao của thanh.

## Điểm mới của 2.1.2

- Thanh mini cao hơn và dùng cỡ chữ cân lại để giữ tên bài, nghệ sĩ và nút điều khiển rõ ràng hơn khi Android phóng chữ.
- Thêm tuỳ chọn **Chỉ hiện tên bài ở thanh mini** cho máy đang dùng cỡ chữ rất lớn.

## Cài đặt và nâng cấp

1. Tải tệp ZIP ở đầu trang và giữ nguyên tệp, không giải nén.
2. Trong Mochy, vào **Settings → Module Manager → Add modules → Add from a file** và chọn tệp ZIP.
3. Tắt PearMochy và Cadenza 1.x nếu đang bật. Chọn **Cadenza Drip → Enable**. Nếu Mochy vẫn hiện trình phát cũ, vào **Cài đặt → Cadenza Drip** rồi chọn dùng trình phát này.
4. Trong mục **Kéo trình phát**, bật **Open with your finger**, **Swipe down anywhere to close** và **High refresh rate**. Các tùy chọn này áp dụng cho cả ứng dụng.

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
- Đã kiểm tra cài mới và nâng cấp bằng mã giải nén cùng bộ đọc cấu hình của Mochy trong môi trường thử nghiệm. Cả bốn shader đã biên dịch trên giả lập Android 15. Hiệu ứng khúc xạ đã được thử với nội dung nền thay đổi. Chưa đo được tốc độ khung hình trên điện thoại thực. Khả năng đạt 120 Hz phụ thuộc thiết bị và cài đặt hệ thống.

## Phiên bản trước

- [Cadenza Drip 2.1.0](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.1.0-NhatNe.mochyymodule.zip)
- [Cadenza Drip 2.0.0](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-Drip-2.0.0-NhatNe.mochyymodule.zip)
- [Cadenza 1.1.0](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-1.1.0-NhatNe.mochyymodule.zip)

## Ghi công

Thiết kế của NhatNe kế thừa kỹ thuật kính từ Cadenza 1.x và Mochy. Cadenza ban đầu phát triển từ Pearmochy của Mochy. Phông Manrope đi kèm giấy phép SIL Open Font License trong thư mục `fonts`.
