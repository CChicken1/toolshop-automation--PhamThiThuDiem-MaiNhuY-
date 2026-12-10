# BUG_REPORT - Toolshop BUGGY

## 1. Thông tin lần kiểm thử

A defect counts when: green on PROD, red on BUGGY, evidence attached (trace or screenshot), and the behavior violates the expected functionality.
Several red tests caused by one defect count as one bug.

- **Run:** [GitHub Actions - BUGGY Run](https://github.com/CChicken1/toolshop-automation--PhamThiThuDiem-MaiNhuY-/actions/runs/48534550043)
- **Date:** 10/12/2026
- **Commit:** `e3e3857`
- **Artifact:** `report-buggy`

## 2. Danh sách lỗi thật

| Code | Feature | Title | Severity | Detected by |
|---|---|---|---|---|
| BUG-001 | Product Search / API | API tìm kiếm trả về sản phẩm không khớp từ khóa | Major | `test_search_api_returns_only_matching_names[wrench]` |
| BUG-002 | User Registration / Data Security | API đăng ký để lộ trường mật khẩu trong response | Major | `test_register_response_does_not_expose_password` |
| BUG-003 | Shopping Cart | Tổng tiền từng sản phẩm trong giỏ hàng hiển thị sai | Major | `test_cart_line_price_equals_unit_price_times_quantity` |
| BUG-004 | Product Filter | Bộ lọc giá 20 vẫn hiển thị sản phẩm giá 48,41 | Major | `test_price_slider_max_20_shows_only_products_up_to_20` |
| BUG-005 | User Login | Không hiển thị validation phù hợp khi bỏ trống form đăng nhập | Medium | `test_login_empty_form_shows_required_errors` |
| BUG-006 | Navigation | Menu hiển thị sai chính tả "Contakt" | Minor | `test_header_labels_are_spelled_correctly` |
| BUG-007 | Product Search | Không hiển thị thông báo khi không tìm thấy sản phẩm | Medium | `test_search_unknown_keyword_shows_no_results_message`; `test_home_with_empty_product_list_shows_no_results` |
---

## BUG-001 - API tìm kiếm trả về sản phẩm không khớp từ khóa

- **Feature:** Product Search / API.
- **Environment:** BUGGY - `https://with-bugs.practicesoftwaretesting.com`.
- **Steps to reproduce:**
  1. Gửi request GET `/products/search?q=wrench`.
  2. Nhận danh sách sản phẩm từ API.
  3. Kiểm tra tên của tất cả sản phẩm trong response.

- **Expected:** API chỉ trả về các sản phẩm có tên chứa từ khóa `wrench`.
- **Actual:** API trả về 4 sản phẩm:
  - `Adjustable Wrench`
  - `Angled Spanner`
  - `Phillips Screwdriver`
  - `Circular Saw`

  Trong đó chỉ `Adjustable Wrench` chứa từ khóa `wrench`.

- **Detected by:** `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]`
- **Evidence:** AssertionError tại `tests/api/test_products_api.py:43`, kèm danh sách tên sản phẩm trả về. Trace trong artifact `report-buggy`.
- **Screenshot:** API test không có screenshot giao diện; sử dụng AssertionError và trace làm bằng chứng.
- **Notes:** Lỗi xảy ra khi API trả về các sản phẩm không khớp với từ khóa tìm kiếm.

---

## BUG-002 - API đăng ký để lộ trường mật khẩu trong response

- **Feature:** User Registration / Data Security.
- **Environment:** BUGGY - `https://with-bugs.practicesoftwaretesting.com`.
- **Steps to reproduce:**
  1. Gửi request đăng ký tài khoản mới thông qua API.
  2. Sử dụng thông tin đăng ký hợp lệ.
  3. Nhận response từ API.
  4. Kiểm tra nội dung JSON trả về, đặc biệt là trường `password`.

- **Expected:** API không được trả về trường `password` hoặc giá trị mật khẩu của người dùng trong response đăng ký.
- **Actual:** Test phát hiện response đăng ký có chứa trường `password`, không đáp ứng yêu cầu bảo vệ thông tin mật khẩu.
- **Detected by:** `tests/api/test_users_api.py::test_register_response_does_not_expose_password`
- **Evidence:** AssertionError của test trong artifact `report-buggy`, kèm response đăng ký và trace.
- **Screenshot:** API test không có screenshot giao diện; sử dụng AssertionError và trace làm bằng chứng.
- **Notes:** Đây là lỗi bảo mật thông tin người dùng. API cần loại bỏ trường mật khẩu khỏi response sau khi đăng ký thành công.

---

## BUG-003 - Tổng tiền từng sản phẩm trong giỏ hàng hiển thị sai

- **Feature:** Shopping Cart / Line Total.
- **Environment:** BUGGY - `https://with-bugs.practicesoftwaretesting.com`.
- **Steps to reproduce:**
  1. Mở trang chủ.
  2. Chọn sản phẩm `Claw Hammer`.
  3. Thêm sản phẩm vào giỏ hàng.
  4. Thay đổi số lượng sản phẩm.
  5. Mở trang giỏ hàng và kiểm tra cột `Total`.

- **Expected:**
  - Với số lượng 1: `$11.48 × 1 = $11.48`.
  - Với số lượng 3: `$11.48 × 3 = $34.44`.

- **Actual:**
  - Giá trị tổng tiền của từng dòng sản phẩm không được tính và hiển thị đúng theo số lượng.
  - Báo cáo kiểm thử ghi nhận assertion thất bại khi kiểm tra tổng tiền dòng sản phẩm.

- **Detected by:** `tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity`
- **Evidence:** docs/screenshots/BUG-003.png, trace in artifact report-buggy
- **Notes:** Các trường hợp kiểm tra số lượng khác nhau cùng phản ánh một lỗi tính tổng tiền dòng sản phẩm, chỉ tính là một bug.

---

## BUG-004 - Bộ lọc giá vẫn hiển thị sản phẩm vượt quá mức giá tối đa

- **Feature:** Product Filter / Price Range.
- **Environment:** BUGGY - `https://with-bugs.practicesoftwaretesting.com`.
- **Steps to reproduce:**
  1. Mở trang danh sách sản phẩm.
  2. Điều chỉnh thanh trượt giá tối đa về `$20`.
  3. Quan sát danh sách sản phẩm được hiển thị.
  4. Kiểm tra giá của từng sản phẩm.

- **Expected:** Chỉ hiển thị những sản phẩm có giá không vượt quá `$20`.
- **Actual:** Danh sách vẫn hiển thị sản phẩm có giá `$48.41`, vượt quá mức giá tối đa đã chọn.
- **Detected by:** `tests/ui/test_filter.py::test_price_slider_max_20_shows_only_products_up_to_20`
- **Evidence:** docs/screenshots/BUG-004.png, trace in artifact report-buggy
- **Notes:** Bộ lọc giá không loại bỏ chính xác các sản phẩm có giá vượt quá giới hạn người dùng đã chọn.

---

## BUG-005 - Không hiển thị validation phù hợp khi bỏ trống form đăng nhập

- **Feature:** User Login / Form Validation.
- **Environment:** BUGGY - `https://with-bugs.practicesoftwaretesting.com`.
- **Steps to reproduce:**
  1. Mở trang đăng nhập.
  2. Để trống trường email và mật khẩu.
  3. Nhấn nút `Login`.
  4. Quan sát thông báo lỗi trên form.

- **Expected:** Hiển thị thông báo validation phù hợp cho các trường bắt buộc bị bỏ trống.
- **Actual:** Giao diện không hiển thị thông báo validation theo yêu cầu của test; test không tìm thấy locator `email-error`.
- **Detected by:** `tests/ui/test_auth.py::test_login_empty_form_shows_required_errors`
- **Evidence:** docs/screenshots/BUG-005.png, trace in artifact report-buggy
- **Notes:** Cần kiểm tra validation cho các trường bắt buộc để người dùng biết dữ liệu nào còn thiếu.

---

## BUG-006 - Menu hiển thị sai chính tả "Contakt"

- **Feature:** Navigation / Header Menu.
- **Environment:** BUGGY - `https://with-bugs.practicesoftwaretesting.com`.
- **Steps to reproduce:**
  1. Mở trang chủ.
  2. Quan sát menu điều hướng phía trên.
  3. Kiểm tra nhãn menu liên hệ.

- **Expected:** Menu hiển thị đúng nhãn `Contact`.
- **Actual:** Menu hiển thị nhãn `Contakt`.
- **Detected by:** `tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly`
- **Evidence:** docs/screenshots/BUG-006.png, trace in artifact report-buggy
- **Notes:** Đây là lỗi chính tả trên giao diện điều hướng, ảnh hưởng đến tính nhất quán và chất lượng nội dung hiển thị.

---

## BUG-007 - Không hiển thị thông báo khi không tìm thấy sản phẩm

- **Feature:** Product Search / Empty Product List.
- **Environment:** BUGGY - `https://with-bugs.practicesoftwaretesting.com`.
- **Steps to reproduce:**
  1. Mở trang danh sách sản phẩm.
  2. Nhập một từ khóa chắc chắn không có sản phẩm phù hợp, ví dụ `zz-no-such-product-987xyz`.
  3. Thực hiện tìm kiếm.
  4. Quan sát khu vực hiển thị kết quả.

- **Expected:** Trang hiển thị thông báo cho biết không tìm thấy sản phẩm nào, ví dụ `There are no products found.` hoặc thông báo tương đương.
- **Actual:** Test không tìm thấy thông báo kết quả rỗng theo yêu cầu; locator kiểm tra thông báo không hiển thị.
- **Detected by:**
  - `tests/ui/test_search.py::test_search_unknown_keyword_shows_no_results_message`
  - `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results`

- **Evidence:** docs/screenshots/BUG-007.png, trace in artifact report-buggy

---
## 3. Không tính

Các test dưới đây thất bại trên BUGGY nhưng chưa đủ căn cứ để kết luận là lỗi nghiệp vụ. Chúng được phân loại theo nguyên nhân khác dữ liệu, khác môi trường hoặc test sai/site chậm.

### 3.1. Khác dữ liệu

Hiện tại chưa ghi nhận test nào được xác minh là thất bại chỉ do khác biệt về số lượng, ID hoặc tên sản phẩm giữa PROD và BUGGY.

**Số lượng: 0 test.**

### 3.2. Khác môi trường

**Test:** `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored`

- **Hiện tượng:** Request đến API `/carts` trả về HTTP `404`.
- **Lý do:** Chưa xác minh endpoint `/carts` có tồn tại và được hỗ trợ trong môi trường đang chạy hay không.
- **Phân loại:** Khác môi trường.

**Test:** `tests/ui/test_contact_account.py::test_account_logged_in_user_sees_own_name`

- **Hiện tượng:** Test mở trang tài khoản nhưng trình duyệt vẫn ở `#/auth/login`.
- **Lý do:** Có thể fixture `logged_in_page` chưa thiết lập phiên đăng nhập hoặc token hợp lệ.
- **Phân loại:** Khác môi trường / trạng thái xác thực cần kiểm tra thêm.

**Số lượng: 2 test (tạm phân loại).**

### 3.3. Test sai, site chậm

**Test:** `tests/ui/test_search.py::test_search_unknown_keyword_shows_no_results_message`

- **Hiện tượng:** Test thất bại khi kiểm tra locator `search_completed` phải hiển thị.
- **Thực tế:** Trang vẫn hiển thị thông báo `0 products found for 'zz-no-such-product-987xyz'`.
- **Lý do:** Locator `search_completed` tồn tại nhưng đang ẩn, trong khi thông báo không có kết quả vẫn được hiển thị. Assertion của test chưa phù hợp với trạng thái thực tế của trang.
- **Phân loại:** Test sai (cần sửa assertion/locator).

**Số lượng:** Chỉ tính test này nếu nguyên nhân thất bại thực sự là assertion không phù hợp, không phải thiếu thông báo kết quả rỗng.
