# toolshop-automation--PhamThiThuDiem-MaiNhuY-
## Automation Testing Project

## 1. Phân công công việc

| Thành viên | Công việc |
|---|---|
| Phạm Thị Thu Diễm (`CChicken1`) | Khởi tạo framework pytest-playwright và smoke test; xây dựng BDD, cấu hình CI và bổ sung ảnh CI/Trace Viewer. - Sprint 1, 2b |
| Mai Như Ý (`MaiNhuY_23IT326`) | Bổ sung test API, UI và Network; cấu hình CI chạy BUGGY; viết và kiểm tra test AI cho form Contact ở - Sprint 2a, 3 |

## 2. Hướng dẫn cài đặt và chạy kiểm thử

### 2.1. Cài đặt môi trường

Yêu cầu: Python 3.12, Git và kết nối Internet. Thực hiện tại thư mục gốc của repository bằng PowerShell.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
```

### 2.2. Chạy kiểm thử trên PROD

PROD là môi trường chính thức, dùng để kiểm tra các chức năng hoạt động đúng.

Cấu hình file `.env`:

```env
BASE_URL=https://practicesoftwaretesting.com
API_URL=https://api.practicesoftwaretesting.com
ROUTE_PREFIX=
```

Các lệnh chạy kiểm thử:

```powershell
# Chạy toàn bộ test
pytest -v

# Chạy test UI
pytest tests/ui -v

# Chạy test Network Mocking
pytest tests/ui/test_network.py -v

# Chạy test API
pytest tests/api -v

# Chạy test BDD
pytest tests/bdd -v

# Chạy test AI
pytest tests/buoi4 -v

# Xuất báo cáo HTML
pytest -v --html=report.html --self-contained-html
```

### 2.3. Chạy kiểm thử trên BUGGY

BUGGY là môi trường chứa lỗi, dùng để kiểm tra và đối chiếu kết quả với PROD.

Thiết lập biến môi trường trong PowerShell:

```powershell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
$env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX="/#"
```

Chạy kiểm thử và xuất báo cáo:

```powershell
pytest -v --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
```

### 2.4. Quay lại môi trường PROD

Xóa các biến môi trường BUGGY trong PowerShell:

```powershell
Remove-Item Env:BASE_URL, Env:API_URL, Env:ROUTE_PREFIX -ErrorAction SilentlyContinue
```

Sau đó chạy lại:

```powershell
pytest -v
```

## 3. Bảng test case

| ID | Chức năng | Mô tả | Các bước chính | Dữ liệu | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-UI-01 | Tìm kiếm sản phẩm | Tìm sản phẩm bằng từ khóa | Mở trang chủ → nhập từ khóa → tìm kiếm | `pliers` | Hiển thị sản phẩm phù hợp với từ khóa |
| TC-UI-02 | Giỏ hàng | Thêm sản phẩm vào giỏ hàng | Mở Claw Hammer → nhập số lượng → nhấn Add to cart | Claw Hammer | Thêm sản phẩm thành công và cập nhật giỏ hàng |
| TC-UI-03 | Đăng nhập | Kiểm tra đăng nhập với thông tin không hợp lệ | Mở Login → nhập thông tin → nhấn Login | Email không hợp lệ, mật khẩu bất kỳ | Hiển thị thông báo đăng nhập thất bại |
| TC-UI-04 | Liên hệ | Kiểm tra gửi biểu mẫu Contact trống | Mở Contact → nhấn Send khi chưa nhập dữ liệu | Form trống | Hiển thị lỗi các trường bắt buộc |
| TC-UI-05 | Sắp xếp sản phẩm | Kiểm tra sắp xếp giá tăng dần | Mở trang chủ → chọn sắp xếp theo giá | `price,asc` | Giá sản phẩm được sắp xếp tăng dần |
| TC-UI-06 | Lọc sản phẩm | Lọc sản phẩm theo danh mục Hammer | Mở trang chủ → chọn danh mục Hammer | Hammer | Chỉ hiển thị sản phẩm thuộc danh mục đã chọn |
| TC-UI-07 | Chi tiết sản phẩm | Kiểm tra thông tin chi tiết sản phẩm | Mở trang chủ → chọn Claw Hammer | Claw Hammer | Hiển thị đúng tên sản phẩm và giá hợp lệ |
| TC-UI-08 | Đăng nhập | Kiểm tra đăng nhập khi bỏ trống thông tin | Mở Login → nhấn Login khi chưa nhập dữ liệu | Email và mật khẩu trống | Hiển thị lỗi yêu cầu nhập thông tin |
| TC-UI-09 | Tài khoản | Kiểm tra trang tài khoản sau đăng nhập | Tạo tài khoản bằng fixture → mở trang Account | Tài khoản kiểm thử | Hiển thị trang My Account và thông tin người dùng |
| TC-UI-10 | Giỏ hàng | Kiểm tra chức năng tiếp tục mua sắm | Thêm sản phẩm → mở giỏ hàng → chọn Continue Shopping | Claw Hammer | Điều hướng trở lại trang danh sách sản phẩm |
| TC-UI-11 | Tìm kiếm sản phẩm | Kiểm tra tìm kiếm không có kết quả | Mở trang chủ → nhập từ khóa không tồn tại → tìm kiếm | Từ khóa không khớp | Hiển thị trạng thái không tìm thấy sản phẩm |
| TC-UI-12 | Giỏ hàng | Kiểm tra tổng tiền sản phẩm trong giỏ | Mở trang chủ → chọn Claw Hammer → thêm 3 sản phẩm → mở giỏ hàng | Claw Hammer, số lượng 3 | Thành tiền bằng đơn giá nhân số lượng |
| TC-NET-01 | Network Mocking | Kiểm tra giao diện khi không tải được hình ảnh | Chặn request hình ảnh bằng `route.abort()` → mở trang chủ | Request hình ảnh | Danh sách sản phẩm vẫn hiển thị |
| TC-NET-02 | Network Mocking | Kiểm tra giao diện khi API trả danh sách rỗng | Mock API `/products` bằng `route.fulfill()` → mở trang chủ | Danh sách sản phẩm rỗng | Hiển thị trạng thái không có sản phẩm |
| TC-API-01 | Sản phẩm API | Kiểm tra cấu trúc dữ liệu và phân trang | Gửi GET `/products` → kiểm tra response | Không có | HTTP 200, dữ liệu sản phẩm và thông tin phân trang hợp lệ |
| TC-API-02 | Tìm kiếm API | Kiểm tra tìm kiếm sản phẩm theo từ khóa | Gửi GET `/products/search?q=...` → kiểm tra tên sản phẩm | `pliers`, `hammer`, `saw`, `wrench` | HTTP 200 và tên sản phẩm trả về khớp từ khóa |
| TC-API-03 | Bảo mật API | Kiểm tra truy cập tài nguyên được bảo vệ và không tồn tại | Gửi GET `/users/me` không token và GET `/products/does-not-exist` | Không có token; ID không tồn tại | Lần lượt trả về HTTP 401 và HTTP 404 |
| TC-API-04 | Đăng ký API | Kiểm tra validation khi gửi dữ liệu đăng ký trống | Gửi POST `/users/register` với body rỗng | `{}` | HTTP 422 và trả về lỗi validation |
| TC-API-05 | Đăng ký API | Kiểm tra từ chối mật khẩu bị rò rỉ | Gửi yêu cầu đăng ký với mật khẩu không an toàn | Mật khẩu bị rò rỉ | API từ chối đăng ký |
| TC-API-06 | Hồ sơ API | Kiểm tra lấy thông tin người dùng bằng Bearer Token | Gửi GET `/users/me` kèm token hợp lệ | Token hợp lệ | HTTP 200 và thông tin đúng người dùng |
| TC-API-07 | Giỏ hàng API | Kiểm tra thêm sản phẩm vào giỏ hàng | Tạo giỏ → thêm sản phẩm → lấy thông tin giỏ hàng | Sản phẩm, số lượng 2 | API lưu đúng sản phẩm và số lượng |
| TC-BDD-01 | Giỏ hàng BDD | Kiểm tra số lượng và tính tiền trong giỏ hàng | Chọn sản phẩm → thêm vào giỏ → kiểm tra số lượng và tổng tiền | Số lượng 1 và 3 | Thành tiền bằng đơn giá nhân số lượng; tổng giỏ bằng tổng các thành tiền |
| TC-AI-01 | Liên hệ | Kiểm tra gửi Contact khi thiếu Subject | Mở Contact → nhập thông tin cá nhân và Message → bỏ trống Subject → gửi form | Tên, email, Message hợp lệ; Subject trống | Hiển thị chính xác lỗi `Subject is required` |

## 4. Kết quả CI

![CI](https://github.com/CChicken1/toolshop-automation--PhamThiThuDiem-MaiNhuY-/actions/workflows/ci.yml/badge.svg)

### CI Success

![CI Green](docs/screenshots/ci-green.jpg)

### Trace Viewer

Ảnh minh họa quá trình phân tích lỗi kiểm thử bằng Playwright Trace Viewer.

![Trace Viewer](docs/screenshots/trace-viewer.jpg)

## 5. Sử dụng AI - B4.6

AI được sử dụng để tạo bản nháp test pytest-playwright cho yêu cầu: gửi form Contact khi chưa chọn Subject thì phải hiển thị lỗi `Subject is required`.

Test được lưu tại `tests/buoi4/test_b4_ai_contact.py`. Sau khi AI tạo test, nhóm đã kiểm tra locator với `ContactPage`, xác nhận các trường bắt buộc khác được điền để cô lập điều kiện Subject và kiểm tra assertion xác nhận nội dung lỗi.

| Test | Công cụ | AI viết gì | Sai ở đâu / điểm cần kiểm tra | Em sửa thành | Commit |
|---|---|---|---|---|---|
| `test_contact_without_subject_shows_error` | ChatGPT | Sinh test Playwright kiểm tra gửi form Contact khi bỏ trống Subject. | Lần chạy đầu bị ảnh hưởng bởi biến môi trường `ROUTE_PREFIX` còn giá trị `/#` của BUGGY; đây không phải lỗi chức năng được xác nhận trong mã test. | Rà soát locator và dữ liệu đầu vào; giữ assertion `to_have_text("Subject is required")` để kiểm tra chính xác nội dung thông báo. | AI draft: `22f4d33`; Review: `30b8178` |

## 6. Báo cáo lỗi

Xem [docs/BUG_REPORT.md](docs/BUG_REPORT.md) để biết danh sách lỗi được ghi nhận trên BUGGY, các bước tái hiện và bằng chứng kiểm thử.


