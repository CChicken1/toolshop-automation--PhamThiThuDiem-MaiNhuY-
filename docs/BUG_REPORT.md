# BUG_REPORT - Toolshop BUGGY

## 1. Thông tin lần kiểm thử

A defect counts when: green on PROD, red on BUGGY, evidence attached (trace or screenshot), and the behavior violates the expected functionality.

Several red tests caused by one defect count as one bug.

- **Run:** [https://github.com/CChicken1/toolshop-automation--PhamThiThuDiem-MaiNhuY-/actions/runs/46614926114]
- **Date:** 1/12/2026
- **Commit:** 
- **BUGGY URL:** https://with-bugs.practicesoftwaretesting.com
- **PROD URL:** https://github.com/CChicken1/toolshop-automation--PhamThiThuDiem-MaiNhuY-/actions/runs/45535800273
- **Artifact:** `report-buggy`

## 2. Danh sách lỗi thật

| Code | Feature | Title | Severity | Detected by |
|---|---|---|---|---|
| BUG-001 | Product Search | API tìm kiếm trả về sản phẩm không khớp từ khóa | Major | `test_search_api_returns_only_matching_names[wrench]` |
| BUG-002 | User Registration | API đăng ký chấp nhận mật khẩu bị rò rỉ | Major | `test_register_leaked_password_is_rejected` |
| BUG-003 | Shopping Cart | Tổng tiền từng sản phẩm trong giỏ hàng hiển thị sai | Major | `test_add_different_quantities_of_a_product_to_the_cart[1]`, `[3]` |
| BUG-004 | Shopping Cart | Thiếu chức năng Continue Shopping | Medium | `test_smoke_continue_shopping` |
| BUG-005 | User Login | Không hiển thị validation phù hợp khi bỏ trống form đăng nhập | Medium | `test_smoke_login_empty_form` |

---

## BUG-001 - API tìm kiếm trả về sản phẩm không khớp từ khóa

- **Feature:** Product Search / API.
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD).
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
- **Screenshot:** API test không có screenshot giao diện; sử dụng log AssertionError và trace làm bằng chứng.
- **Notes:** Không ghi nhận test khác gây ra cùng lỗi ở thời điểm hiện tại.

---

## BUG-002 - API đăng ký chấp nhận mật khẩu bị rò rỉ

- **Feature:** User Registration / Password Policy.
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD).
- **Steps to reproduce:**
  1. Gửi request đăng ký tài khoản mới.
  2. Sử dụng mật khẩu `Welcome01!`.
  3. Kiểm tra HTTP status trong response.
- **Expected:** API trả về HTTP `422` và từ chối đăng ký vì mật khẩu `Welcome01!` xuất hiện trong dữ liệu rò rỉ đã biết.
- **Actual:** API trả về HTTP `201 Created`, tài khoản được tạo thành công.
- **Detected by:** `tests/api/test_users_api.py::test_register_leaked_password_is_rejected`
- **Evidence:** AssertionError cho thấy expected `422`, actual `201`. Response đăng ký và trace trong artifact `report-buggy`.
- **Screenshot:** API test không có screenshot giao diện; sử dụng log AssertionError và trace làm bằng chứng.
- **Notes:** Không ghi nhận test khác gây ra cùng lỗi ở thời điểm hiện tại.

---

## BUG-003 - Tổng tiền từng sản phẩm trong giỏ hàng hiển thị sai

- **Feature:** Shopping Cart / Line Total.
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD).
- **Steps to reproduce:**
  1. Mở trang chủ.
  2. Chọn sản phẩm `Claw Hammer`.
  3. Thêm sản phẩm vào giỏ hàng với số lượng 1 hoặc 3.
  4. Mở trang giỏ hàng.
  5. Kiểm tra cột `Total` của sản phẩm.
- **Expected:**
  - Với số lượng 1: `$11.48 × 1 = $11.48`.
  - Với số lượng 3: `$11.48 × 3 = $34.44`.
- **Actual:**
  - Với số lượng 1: cột `Total` hiển thị `$0.00`.
  - Với số lượng 3: cột `Total` hiển thị `$0.00`.
  - Tổng tiền cuối giỏ hàng vẫn hiển thị đúng theo số lượng.
- **Detected by:**
  - `tests/bdd/test_cart.py::test_add_different_quantities_of_a_product_to_the_cart[1]`
  - `tests/bdd/test_cart.py::test_add_different_quantities_of_a_product_to_the_cart[3]`
  - `tests/ui/test_smoke.py::test_smoke_cart_line_total`
- **Evidence:**
  - `docs/screenshots/BUG-003.png`
  - AssertionError tại `pages/cart_page.py:38` và `tests/ui/test_smoke.py:145`.
  - Trace trong artifact `report-buggy`.
- **Notes:** Ba test cùng phát hiện một lỗi về tổng tiền dòng sản phẩm, chỉ tính là một bug.

---

## BUG-004 - Thiếu chức năng Continue Shopping trong giỏ hàng

- **Feature:** Shopping Cart / Continue Shopping.
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD).
- **Steps to reproduce:**
  1. Mở trang chủ.
  2. Chọn sản phẩm `Claw Hammer`.
  3. Thêm sản phẩm vào giỏ hàng.
  4. Mở trang giỏ hàng.
  5. Kiểm tra chức năng quay lại danh sách sản phẩm.
- **Expected:** Trang giỏ hàng có chức năng `Continue Shopping` để người dùng quay lại danh sách sản phẩm.
- **Actual:** Trang giỏ hàng không hiển thị nút `Continue Shopping`. Trang chỉ hiển thị sản phẩm, số lượng, đơn giá, tổng tiền, nút xóa và `Proceed to checkout`.
- **Detected by:** `tests/ui/test_smoke.py::test_smoke_continue_shopping`
- **Evidence:** `docs/screenshots/BUG-004.png`; Playwright TimeoutError khi tìm `get_by_test_id("continue-shopping")`. Trace trong artifact `report-buggy`.
- **Notes:** Không ghi nhận test khác gây ra cùng lỗi ở thời điểm hiện tại.

---

## BUG-005 - Không hiển thị validation phù hợp khi bỏ trống form đăng nhập

- **Feature:** User Login / Form Validation.
- **Environment:** https://with-bugs.practicesoftwaretesting.com (green on PROD).
- **Steps to reproduce:**
  1. Mở trang đăng nhập.
  2. Để trống trường email và mật khẩu.
  3. Nhấn nút `Login`.
  4. Quan sát thông báo lỗi trên form.
- **Expected:** Hiển thị thông báo validation cho các trường bắt buộc bị bỏ trống.
- **Actual:** Giao diện hiển thị thông báo chung `Invalid email or password` thay vì thông báo validation cho trường email bị bỏ trống.
- **Detected by:** `tests/ui/test_smoke.py::test_smoke_login_empty_form`
- **Evidence:** `docs/screenshots/BUG-005.png`; AssertionError khi không tìm thấy `get_by_test_id("email-error")` tại `tests/ui/test_smoke.py:171`. Trace trong artifact `report-buggy`.
- **Notes:** Cần kiểm tra thêm thông báo validation của trường mật khẩu nếu muốn mô tả riêng từng trường.

---

## 3. Không tính

Các test dưới đây thất bại trên BUGGY nhưng chưa đủ căn cứ để xác định là lỗi nghiệp vụ độc lập nên không tính vào danh sách lỗi thật.

### 3.1. Khác dữ liệu

Hiện tại chưa ghi nhận test nào thất bại do khác biệt về số lượng, ID, tên sản phẩm hoặc dữ liệu giữa PROD và BUGGY.

**Số lượng: 0 test.**

### 3.2. Khác môi trường

**Test:** `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored`

- **Hiện tượng:** Request đến API `/carts` trả về HTTP `404`.
- **Lý do:** Chưa xác minh endpoint `/carts` có tồn tại và được hỗ trợ trong môi trường đang chạy hay không.

**Test:** `tests/ui/test_smoke.py::test_smoke_logged_in_account`

- **Hiện tượng:** Test mở trang tài khoản nhưng trình duyệt vẫn ở `#/auth/login`.
- **Lý do:** Chưa xác minh fixture `logged_in_page` đã đăng nhập thành công và thiết lập phiên hợp lệ hay chưa.

**Số lượng: 2 test (tạm phân loại).**

### 3.3. Test sai, site chậm

**Test:** `tests/ui/test_smoke_search_no_results`

- **Hiện tượng:** Test thất bại khi kiểm tra locator `search_completed` phải hiển thị.
- **Thực tế:** Trang vẫn hiển thị thông báo `0 products found for 'zz-no-such-product-987xyz'`.
- **Lý do:** Locator `search_completed` tồn tại nhưng đang ẩn, trong khi nội dung thông báo không có kết quả vẫn được hiển thị. Assertion của test chưa phù hợp với trạng thái thực tế của trang.

**Số lượng: 1 test.**

### 3.4. Test chờ xác minh

**Test:** `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results`

- **Hiện tượng:** Test mock API trả về danh sách sản phẩm rỗng nhưng không tìm thấy locator `no-results`.
- **Kết quả mong đợi:** Hiển thị `There are no products found.`
- **Kết quả thực tế:** Không tìm thấy locator `no-results`.
- **Lý do:** Chưa kiểm tra trace để xác nhận request đã được mock đúng URL và ứng dụng thực sự nhận được dữ liệu rỗng.
- **Trạng thái:** Chưa đủ bằng chứng để xếp vào một trong bốn nhóm phân loại.

