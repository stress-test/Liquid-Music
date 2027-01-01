# Cadenza cho Mochy

**[Tải Cadenza 1.1.0](https://github.com/stress-test/Liquid-Music/raw/refs/heads/main/Cadenza-1.1.0-NhatNe.mochyymodule.zip)** · Module giao diện · 689 KiB

Cadenza dùng nền lấy màu bìa album và thanh điều khiển kính. Bìa album, tên bài, nghệ sĩ và các nút phát di chuyển từ thanh mini đến màn hình đang phát. Bạn có thể đổi hướng khi vẫn đang kéo lên.

## Cài đặt

1. Tải tệp `Cadenza-1.1.0-NhatNe.mochyymodule.zip` ở trên. Giữ nguyên ZIP.
2. Trong Mochy, mở **Cài đặt → Modules**, chọn thêm từ tệp ZIP rồi chọn tệp vừa tải. Nếu đang dùng Cadenza 1.0, chọn cập nhật khi được hỏi. Hai phiên bản dùng chung mã `nhatne_cadenza`.
3. Bật Cadenza và đưa lên trên các giao diện khác. Nếu đã chọn riêng một kiểu trình phát, hãy chọn lại **Cadenza → Album**.
4. Mở **Cài đặt → Cadenza → Mini Player**. Bật **Open with your finger**, **Swipe down anywhere to close** và **High refresh rate**. Đây là cài đặt chung của Mochy, có thể vẫn giữ nguyên khi bạn đổi giao diện.

## Dùng thử

- Phát một bài. Kéo thanh mini lên chậm, dừng giữa chừng rồi kéo ngược lại. Thả tay để Mochy quyết định mở hay thu theo hướng, quãng đường và vận tốc.
- Khi đang ở màn hình phát, vuốt xuống từ bìa hoặc chạm vào tay nắm phía trên để thu nhỏ. Vuốt xuống khi **đã ở thanh mini** có thể dừng phát và xóa hàng đợi trong Mochy.
- Trong **Cadenza → Liquid Glass**, dùng **Smooth** để cân bằng độ nét và mức tải. **Eco** bỏ tách màu ở mép kính. **Detail** lấy thêm mẫu màu ở viền. **Glass while dragging** điều chỉnh độ uốn và vệt sáng lúc kéo.
- Chọn **Drift** để dùng nền chuyển động chậm. **Album** dùng nền đổi theo bìa mà không chạy đồng hồ hiệu ứng toàn màn hình.

## Phạm vi

Thiết kế theo giao diện tối của Apple Music trên iPhone. Module chỉ chứa giao diện, phông chữ và shader. Âm thanh, nguồn nhạc, cử chỉ và nhịp khung hình do [Mochy Music](https://github.com/The-Mochy-Projects/Mochy-Music) xử lý.

Mục tiêu là Mochy 10.6.7 với Android 13 trở lên. Trên bản này, shader lấy mẫu trực tiếp nội dung dưới thanh mini. Nền album phủ dần lên và che kín lớp kính khi mở khoảng 18%, rồi để lộ kính trở lại khi thu nhỏ. Khi không có lớp nền cho shader, Mochy có thể dùng kính mờ dự phòng. Tần số quét 120 Hz còn tùy màn hình, hệ điều hành và tải GPU.

## Ghi công

Cadenza do NhatNe tùy biến từ Pearmochy của Mochy. Gói có phông Inter cùng giấy phép SIL Open Font License trong `fonts/OFL.txt`. Mã giao diện và shader đọc được trực tiếp khi giải nén bản sao của ZIP.
