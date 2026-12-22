# StreakKeeper

StreakKeeper là ứng dụng desktop cho Windows và macOS để theo dõi streak TikTok. App đọc hộp thư TikTok Web và có thể gửi theo yêu cầu hoặc tự động theo lịch khi đang chạy.

## Tải và cài đặt

App dùng Google Chrome đã cài trên máy. Gói tải đã kèm Python và các thư viện.

**[Tải StreakKeeper 0.1.5 (bản thử)](https://github.com/fucsdeptrai/StreakKeeper/releases/tag/v0.1.5)**

- **Windows x64** — Chạy `Setup.exe` của bản Windows hoặc giải nén toàn bộ ZIP portable. Bấm **Ẩn** để tiếp tục chạy trong khay hệ thống. Chọn **Thoát** để dừng app. Bản thử chưa có chữ ký phát hành.
- **Mac Apple Silicon** — Giải nén ZIP portable rồi kéo `StreakKeeper.app` vào **Applications**. Bản thử chưa được Apple notarize. [Hướng dẫn của Apple](https://support.apple.com/en-us/102445)

### Cập nhật

Từ bản đóng gói Velopack, vào **Cài đặt → Cập nhật StreakKeeper**. App tải phiên bản mới từ GitHub Releases và mở lại sau khi cài. Nếu đang chạy tác vụ TikTok, hãy đợi tác vụ xong rồi bấm cập nhật lại.

Người dùng bản 0.1.4 trở về trước cần thoát app và cài bản Velopack đầu tiên từ [GitHub Releases](https://github.com/fucsdeptrai/StreakKeeper/releases). Bản mới tiếp tục dùng thư mục dữ liệu hiện có.

## Kết nối và giữ chuỗi TikTok

Lần đầu, vào **Cài đặt → Đăng nhập TikTok** và đăng nhập tài khoản TikTok bạn muốn dùng. Khi hộp thư mở được, bấm **Kiểm tra đăng nhập** trong StreakKeeper. App đóng cửa sổ thiết lập rồi xác nhận phiên bằng Chrome headless. Sau đó mới mở hộp thư và chọn chat giữ chuỗi. Phiên được Chrome giữ trong `headless-chrome` thuộc thư mục dữ liệu của StreakKeeper. Các lựa chọn giữ chuỗi được lưu theo tài khoản đã xác nhận.

Bấm **Mở hộp thư** để đọc danh sách ở nền. Nhấp đúp vào tên chat để xem số tin và mốc giờ trên Tổng quan. Bạn có thể chọn **Giữ chuỗi**, đặt **Tin nhắn chung** hoặc sửa **Tin nhắn riêng**. Chỉ chat đã chọn đủ điều kiện gửi.

Bấm **Chạy giữ chuỗi** để gửi cho các chat đã chọn nếu app chưa ghi nhận gửi thành công hôm nay, tính theo giờ Việt Nam. Tin bạn gửi thủ công không chặn lượt gửi. Nếu kết quả chưa rõ, lần bấm tiếp theo có thể thử lại. Cả đọc hộp thư và chạy giữ chuỗi dùng cùng hồ sơ riêng ở chế độ headless. Xem kết quả trong **Nhật ký**.

Trong **Cài đặt → Lịch gửi tự động**, bật tự động giữ chuỗi nếu bạn muốn app gửi khi đang chạy. Mặc định, lượt đầu bắt đầu khi có chat cần gửi. Có thể đặt giờ bắt đầu mỗi ngày theo giờ Việt Nam. Các lượt sau cách 15 phút và chỉ xử lý chat còn thiếu. Khi gửi đủ, app chờ ngày mới hoặc một chat mới được chọn. Lịch vẫn chạy khi thu cửa sổ xuống. Nút **Tạm dừng** dừng lượt tự động.

Trong **TikTok**, bật **Tự chia sẻ video từ bảng tin TikTok** để gửi video đầu tiên trên bảng tin **Dành cho bạn** dưới dạng thẻ video. App kiểm tra mỗi ngày theo giờ Việt Nam và dùng lại video đã lưu nếu không đọc được bảng tin. Nếu chưa có video, app dùng tin nhắn chung đã nhập. Tin nhắn riêng của từng chat vẫn được ưu tiên. Nếu TikTok chưa hiện người nhận trong menu chia sẻ, app ghi kết quả vào **Nhật ký**.

## Phát triển

Chạy bản dev từ mã nguồn bằng `uv run streakkeeper`.

Trên Windows, bấm **Ẩn** để đưa cửa sổ xuống khay hệ thống trong khi app tiếp tục chạy. Để mở lại, bấm biểu tượng StreakKeeper trong khay, chọn **Mở StreakKeeper** hoặc mở lại `StreakKeeper.exe`. Nếu khay không khả dụng, cửa sổ sẽ thu nhỏ xuống thanh tác vụ. Trên macOS, bấm **Chạy nền** rồi dùng biểu tượng StreakKeeper trên Dock để mở lại.

Chạy bản mô phỏng bằng lệnh sau.

```sh
uv run streakkeeper --demo
```

Thêm một cuộc trò chuyện mô phỏng, đánh dấu **Bật gửi**, rồi chọn **Kiểm tra ngay**. Với trạng thái **Chưa có tin đi**, lần kiểm tra đầu ghi **Đã gửi** với nội dung mặc định `.`. Lần kiểm tra tiếp theo trong cùng ngày ghi **Đã có tin đi**. Bạn có thể đổi trạng thái mô phỏng hoặc bật **Mô phỏng kết quả gửi chưa rõ** để thử các nhánh khác.

Dữ liệu mặc định nằm trong `%LOCALAPPDATA%\StreakKeeper` trên Windows và `~/Library/Application Support/StreakKeeper` trên macOS. Có thể dùng `--data-dir` để chạy với thư mục dữ liệu riêng.

### Đóng gói và phát hành

Chạy **Build Windows (Velopack)** và **Build macOS (Velopack)** trong GitHub Actions trên cùng một commit. Hai workflow lấy phiên bản từ `pyproject.toml` và tạo artifact để thử nghiệm. Windows có trình cài đặt `Setup.exe` và ZIP portable. macOS có PKG và ZIP chứa ứng dụng. Các artifact CI hiện chưa có chữ ký phát hành.

Để đóng gói bản phát hành có chữ ký, chạy các lệnh sau trên máy đã thiết lập thông tin ký. Dùng bước PyInstaller trong workflow tương ứng để tạo bản build và cài `vpk` 1.2.0 vào `./.vpk`.

- **macOS** — Đặt `VPK_SIGN_APP_IDENTITY`, `VPK_SIGN_INSTALL_IDENTITY` và `VPK_NOTARY_PROFILE` theo hai chứng chỉ Developer ID và hồ sơ `notarytool` đã cấu hình trong Keychain. Chạy `bash scripts/package-macos.sh --signed`. [Hướng dẫn ký và notarize](https://docs.velopack.io/packaging/signing#signing--notarizing-on-osx)
- **Windows** — Đặt `VPK_SIGN_TEMPLATE` thành lệnh ký của nhà cung cấp có tham số `{{file}}`, rồi chạy `./scripts/package-windows.ps1 -Signed`. [Cấu hình lệnh ký](https://docs.velopack.io/packaging/signing#custom-signing-commands-and-tools)

Sau khi cả hai gói qua kiểm tra chữ ký, tải bộ cài, ZIP portable, hai tệp `releases.win-x64.json` và `releases.osx-arm64.json` cùng các gói `*-full.nupkg` tương ứng lên **cùng một GitHub Release** có tag khớp phiên bản trong `pyproject.toml`. Đưa đủ tệp lên bản nháp trước khi công bố.

Chạy bộ kiểm thử với Python 3.11 trở lên. Các bài test dùng dữ liệu giả.

```sh
uv run --locked python -m unittest discover -s tests -v
```
