[← Liquid Music](README.md)　/　Phát triển

# Làm việc với mã nguồn

Có hai mô-đun độc lập. [Luma](luma/) dùng mã `nhatne_luma`. [Cadenza Drip](module/) giữ mã `nhatne_cadenza_drip` tương thích với các bản 2.x. Bạn cần Python 3.10 trở lên để chạy công cụ đóng gói. Công cụ chỉ dùng thư viện chuẩn. Chạy các lệnh từ thư mục gốc của repo. Trên Windows, có thể thay `python3` bằng `py -3`.

## Luma

```sh
python3 tools/module.py check --module luma
python3 tools/module.py build --module luma
python3 tools/module.py verify --module luma
python3 -m unittest discover -s tools -v
```

Sửa [bố cục và tùy chọn](luma/manifest.json) hoặc [shader](luma/shaders/), rồi cài tệp trong `dist/` để thử. Mỗi gói mang theo tài nguyên riêng và có thể hoạt động độc lập. Giữ cả giấy phép [Manrope](luma/fonts/OFL.txt) và [Lucide](luma/images/LICENSE.txt) khi đóng gói.

Các bài kiểm thử kiểm tra giới hạn lồng khối của Mochy, điều kiện hiển thị, thứ tự nút phát và bề rộng hàng nút theo kích thước thiết kế. Sau khi đóng gói, có thể cài thêm `skia-python==138.0` trong môi trường Python 3.12 và chạy `python tools/check_luma_art.py` để kiểm tra ảnh và biên dịch shader. Vẫn cần thử thao tác chạm và hiệu năng trên Android.

## Cadenza Drip

```sh
python3 tools/module.py check
python3 -m unittest discover -s tools -v
python3 tools/module.py build
```

- `check` kiểm tra mã mô-đun, phiên bản, trang, lựa chọn, điều kiện hiển thị và đường dẫn tài nguyên.
- `build` kiểm tra nguồn, tạo tệp `.mochyymodule.zip` trong `dist/`, rồi mở lại để so khớp từng tệp. Mở ZIP sẽ thấy ngay `manifest.json` ở cấp gốc.
- `python3 tools/module.py verify` kiểm tra [SHA256SUMS](SHA256SUMS) cho toàn bộ gói ở thư mục gốc và so sánh nội dung gói cùng phiên bản với `module/`. Lệnh này sẽ báo lệch nếu bạn đang sửa nguồn của phiên bản đã phát hành.

Tệp `manifest.json` được trình bày nhiều dòng để dễ sửa. Công cụ đóng gói thu gọn JSON về UTF-8 trước khi so sánh và ghi ZIP. Thứ tự tệp, quyền tệp và thời gian trong ZIP được cố định. Phiên bản zlib khác nhau có thể tạo ra chuỗi byte nén khác nhau. Vì vậy, `verify` so sánh từng tệp sau giải nén với mã nguồn và kiểm tra riêng SHA-256 của ZIP đã phát hành.

## Cấu trúc Cadenza Drip

| Tệp | Nội dung |
| --- | --- |
| [manifest.json](module/manifest.json) | Mục `pages` định nghĩa các trang. `player`, `mini` và `bar` điều khiển bố cục. `settings` khai báo tùy chọn. |
| [liquid_glass.agsl](module/shaders/liquid_glass.agsl) | Khúc xạ, phản sáng và độ uốn theo cử chỉ. |
| [jacket.agsl](module/shaders/jacket.agsl) | Vỏ album, vân đĩa và ánh bạc ở cạnh trái hoặc phải. |
| [obsidian.agsl](module/shaders/obsidian.agsl) | Ánh sáng nền lấy màu từ bìa. |
| [ink.agsl](module/shaders/ink.agsl) và [platinum.agsl](module/shaders/platinum.agsl) | Làm dịu mép vùng lời và tạo ánh bạc cho dòng hiện tại. |
| [images](module/images/) và [fonts](module/fonts/) | Ảnh, biểu tượng, khung đĩa, Manrope và giấy phép phông chữ. |
| [docs/assets](docs/assets/) | Hình minh họa riêng cho trang GitHub. Các tệp này nằm ngoài gói cài. |

## Trước khi gửi thay đổi

Giữ nguyên mã của mô-đun đang sửa để người dùng có thể nâng cấp tại chỗ. Nếu sửa giao diện, hãy ghi lại phiên bản Mochy, thiết bị và những trường hợp đã thử. Có thể dùng các bước sau để kiểm tra trên Android.

- Cài từ tệp trong `dist/`, bật mô-đun và mở một bản nhạc.
- Kéo thanh mini lên rồi đổi hướng giữa chừng. Giữ rồi kéo thấu kính qua hàng thẻ. Thử cả trên bìa sáng và bìa tối. Kiểm tra tên bài, tên nghệ sĩ và vùng chạm khi tăng cỡ chữ.
- Xoay ngang, mở hàng đợi, xem lời, chuyển bài và kiểm tra khoảng cách với thanh điều hướng hệ thống.
- Thử các kiểu bìa, nút phát và năm cấu hình **Kính lỏng**, **Nhẹ**, **Pha lê**, **Kính mờ**, **Tự chỉnh**. Ghi rõ nếu thiết bị dùng kính mờ dự phòng.

Khi phát hành, tăng `version`, đóng gói lại rồi chép **gói mới** từ `dist/` ra thư mục gốc. Thêm dòng SHA-256 của gói mới vào `SHA256SUMS` với tên tệp không có tiền tố `dist/`. Cập nhật liên kết trong README, hướng dẫn tương ứng và [lịch sử phát hành](CHANGELOG.md), sau đó chạy `verify`.

Nếu gặp lỗi khi sử dụng, [gửi thông tin tại đây](https://github.com/stress-test/Liquid-Music/issues/new?template=bug.yml).
