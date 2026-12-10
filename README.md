# Toolshop Automation Testing (Nguyễn Hoàng Lực & Đặng Phước Tín)

[![CI](https://github.com/kinprohot/toolshop-practice--NguyenHoangLuc-DangPhuocTin/actions/workflows/ci.yml/badge.svg)](https://github.com/kinprohot/toolshop-practice--NguyenHoangLuc-DangPhuocTin/actions/workflows/ci.yml)

Dự án kiểm thử tự động cho hệ thống thương mại điện tử **Practice Software Testing (Toolshop)**, xây dựng theo kiến trúc **Page Object Model (POM)** với Python 3.12, Playwright, Pytest, pytest-bdd, Docker và GitHub Actions CI/CD.

---

## 1. Phân công công việc

| Thành viên | Vai trò | Phạm vi phụ trách |
|---|---|---|
| **Nguyễn Hoàng Lực (Member A)** | Hạ tầng, POM & UI cốt lõi, CI/CD | Cấu trúc repo, `.gitignore`, `pytest.ini`, `requirements.txt`, `.env.example`, `conftest.py` (fixture & `storage_state`), `BasePage`, `HomePage`, `ProductPage`, `LoginPage`, bộ UI test cốt lõi (`test_core_ui.py`), Docker `toolshop/`, GitHub Actions CI (3 trình duyệt + job BUGGY), báo cáo lỗi `BUG-A-001`..`005`, `README.md`. |
| **Đặng Phước Tín (Member B)** | Nghiệp vụ, API, Route/Mock & BDD | `CartPage`, `CheckoutPage`, `ContactPage`, `AccountPage`, test nghiệp vụ (`test_member_b_business.py`), test route/mock (`test_member_b_routes.py`), API testing (`test_member_b_api.py`), dữ liệu JSON (`data/search_keywords.json`), BDD (`cart.feature`, `test_cart_bdd.py`), báo cáo lỗi `BUG-B-001`..`002`. |

---

## 2. Công nghệ & Kiến trúc

- **Ngôn ngữ & Framework:** Python 3.12+, Pytest 9.2, Playwright 1.64.
- **Kiến trúc:** Page Object Model (POM) — tách biệt hoàn toàn locator/thao tác (`pages/`) và assertion (`tests/`). Cấu hình `data-test` làm test ID thông qua fixture `configure_playwright` (`scope="session", autouse=True`) trong `conftest.py`.
- **BDD & Data-driven:** `pytest-bdd` (`tests/bdd/`) và `@pytest.mark.parametrize` kết hợp tệp JSON (`data/search_keywords.json`).
- **Tối ưu & Chống Flaky:** `pytest-xdist` (chạy song song), `pytest-rerunfailures` (tối đa 1 rerun trên CI PROD), tái sử dụng phiên đăng nhập qua `storage_state` (`auth_state` & `logged_in_page`), tuyệt đối không dùng `time.sleep()`.
- **CI/CD & Docker:** GitHub Actions chạy ma trận `chromium`, `firefox`, `webkit` trên Toolshop tự dựng bằng Docker (`toolshop/`), xuất báo cáo `pytest-html` (`--self-contained-html`), lưu trace và screenshot khi fail.

---

## 3. Cấu trúc thư mục

```text
.
├── .github/workflows/ci.yml           # GitHub Actions CI (3 trình duyệt PROD + job BUGGY)
├── data/search_keywords.json          # Dữ liệu JSON cho API data-driven test
├── docs/
│   ├── BUG_REPORT.md                  # Báo cáo 7 lỗi thật trên BUGGY + phân loại
│   ├── API_TEST_CASES.md              # Tài liệu test case API
│   ├── screenshots/                   # Ảnh bằng chứng BUG-A-* và BUG-B-*
│   └── traces/                        # File Playwright trace (.zip) của lỗi BUGGY
├── pages/                             # Page Object Model (BasePage, Home, Product, Login, Cart, Checkout, Contact, Account)
├── tests/
│   ├── api/test_member_b_api.py       # Test REST API bằng APIRequestContext
│   ├── bdd/                           # Feature Gherkin & step definitions (pytest-bdd)
│   └── ui/                            # UI cốt lõi (A), UI nghiệp vụ & Route/Mock (B)
├── toolshop/                          # Docker Compose dựng Toolshop nội bộ cho CI
├── conftest.py                        # Fixture dùng chung (api, test_user, auth_state, logged_in_page)
├── pytest.ini                         # Marker và cấu hình bdd_features_base_dir
├── requirements.txt                   # Thư viện Python
└── .env.example                       # Mẫu biến môi trường (BASE_URL, API_URL, ROUTE_PREFIX)
```

---

## 4. Hướng dẫn cài đặt và chạy test

### 4.1 Cài đặt môi trường (Windows PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
Copy-Item .env.example .env
```

*(Trên macOS/Linux: dùng `python3.12 -m venv .venv`, `source .venv/bin/activate`, `cp .env.example .env`.)*

### 4.2 Chạy kiểm thử trên PROD & BUGGY

Các URL được cấu hình qua `.env` hoặc biến môi trường shell (biến shell được ưu tiên):

**Chạy toàn bộ bộ test trên PROD (Windows PowerShell):**
```powershell
$env:BASE_URL = "https://practicesoftwaretesting.com"
$env:API_URL = "https://api.practicesoftwaretesting.com"
$env:ROUTE_PREFIX = ""
pytest -v -n 2
```

**Chạy theo nhóm / marker:**
```powershell
pytest -m smoke -v                     # Chạy nhanh các smoke test
pytest -m api -v                       # Chạy bộ API test
pytest tests/bdd -v                    # Chạy kịch bản BDD
```

**Chạy kiểm chứng trên BUGGY (kèm lưu trace & screenshot khi lỗi):**
```powershell
$env:BASE_URL = "https://with-bugs.practicesoftwaretesting.com"
$env:API_URL = "https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX = "/#"
pytest -v --tracing retain-on-failure --screenshot only-on-failure
```

### 4.3 Chạy bằng Docker (giống môi trường CI)

```bash
bash toolshop/start.sh                                   # Khởi động PROD tại localhost:4200
SPRINT=sprint5-with-bugs bash toolshop/start.sh          # Hoặc khởi động bản BUGGY
BASE_URL=http://localhost:4200 API_URL=http://localhost:8091 pytest -v
docker compose -f toolshop/docker-compose.yml down       # Dọn dẹp container
```

### 4.4 Xem báo cáo HTML và Playwright Trace Viewer

```powershell
# Sinh báo cáo HTML độc lập
pytest --html=report.html --self-contained-html

# Mở Trace Viewer cho một file trace (ví dụ trace lỗi đã lưu)
playwright show-trace docs/traces/BUG-A-002.zip
```

---

## 5. Bảng Test Case tổng hợp

| ID | Nhóm | File / Test | Mô tả | Dữ liệu đầu vào | Kết quả mong đợi |
|---|---|---|---|---|---|
| TC-A-01 | Danh sách & Header (`smoke`) | `test_core_ui.py::test_home_lists_products_with_pagination` | Kiểm tra tải trang chủ, nhãn header và phân trang | `GET /products` | Hiện sản phẩm, `Contact`/`Search` đúng chính tả, hiện `ul.pagination` |
| TC-A-02 | Tìm kiếm (`smoke`) | `test_core_ui.py::test_search_keyword_shows_only_matching_products` | Tìm kiếm theo từ khóa | `"pliers"` | Caption chứa `pliers`, mọi sản phẩm trả về chứa `pliers` |
| TC-A-03 | Tìm kiếm | `test_core_ui.py::test_search_unknown_keyword_shows_no_results` | Tìm từ khóa không tồn tại | `"zzz-no-such-tool"` | Hiện `"There are no products found."`, 0 sản phẩm |
| TC-A-04 | Bộ lọc | `test_core_ui.py::test_filter_by_category_hammer_shows_matching_products` | Lọc theo danh mục Hammer | `"Hammer"` | Mọi sản phẩm hiển thị chứa chữ `hammer` |
| TC-A-05 | Thanh trượt giá | `test_core_ui.py::test_price_slider_filters_products_under_max_price` | Kéo thanh trượt giá tối đa xuống 15 | `target = 15` | `aria-valuenow="15"` và mọi giá sản phẩm `<= 15` |
| TC-A-06 | Sắp xếp (`parametrize`) | `test_core_ui.py::test_sort_by_price_orders_products` | Sắp xếp giá tăng/giảm dần | `price,asc`, `price,desc` | Danh sách giá sắp xếp đúng chiều |
| TC-A-07 | Chi tiết sản phẩm (`smoke`) | `test_core_ui.py::test_product_detail_shows_name_price_and_add_to_cart_toast` | Xem chi tiết & thêm 3 sản phẩm | `"Claw Hammer"`, `3` | Đúng tên, giá > 0, toast xác nhận, badge giỏ hiện `3` |
| TC-A-08 | Xác thực (`smoke`) | `test_core_ui.py::test_login_wrong_password_shows_error` | Đăng nhập bằng email không tồn tại | `nobody-exists-member-a@example.com` | Hiện `"Invalid email or password"`, giữ nguyên `/auth/login` |
| TC-A-09 | Xác thực | `test_core_ui.py::test_login_empty_form_shows_required_errors` | Nộp form đăng nhập trống | Trống | Hiện `"Email is required"` và `"Password is required"` |
| TC-A-10 | Xác thực | `test_core_ui.py::test_login_valid_user_redirects_to_account` | Đăng nhập với tài khoản tạo từ API | `test_user` | Chuyển tới `/account`, hiện `nav-menu` |
| TC-B-01 | Giỏ hàng | `test_member_b_business.py::test_cart_quantity_controls_line_total_and_cart_total` | Kiểm tra thành tiền & tổng giỏ | `"Combination Pliers"`, `2` | Line total = đơn giá x 2, tổng giỏ khớp |
| TC-B-02 | Giỏ hàng | `test_member_b_business.py::test_cart_update_quantity_recalculates_totals` | Cập nhật số lượng trong giỏ | `1` → `3` | Thành tiền & tổng giỏ tự động tính lại |
| TC-B-03 | Giỏ hàng | `test_member_b_business.py::test_cart_remove_item_leaves_empty_cart` | Xóa sản phẩm khỏi giỏ | `"Combination Pliers"` | Giỏ trống, không còn dòng sản phẩm |
| TC-B-04 | Liên hệ (Upload) | `test_member_b_business.py::test_contact_valid_form_accepts_empty_attachment` | Gửi form kèm tệp rỗng 0 byte | `empty.txt` (0 byte) | Gửi thành công, hiện thông báo xác nhận |
| TC-B-05 | Liên hệ | `test_member_b_business.py::test_contact_requires_subject_and_message` | Nộp form liên hệ trống | Trống | Hiện lỗi `Subject is required` và `Message is required` |
| TC-B-06 | Tab mới | `test_member_b_business.py::test_footer_github_link_opens_github_in_new_tab` | Click link GitHub ở footer | Footer link | Mở tab mới trỏ tới `https://github.com/...` |
| TC-B-07 | Tài khoản | `test_member_b_business.py::test_account_page_shows_authenticated_user_and_profile` | Xem hồ sơ người dùng | `test_user` | Hiện `My account` và đúng thông tin profile |
| TC-B-08 | Route / Mock | `test_member_b_routes.py` (2 tests) | Chặn ảnh & giả lập API rỗng | `route.abort()`, `data: []` | Trang vẫn chạy khi chặn ảnh; hiện empty state khi API rỗng |
| TC-B-09 | API Testing | `test_member_b_api.py` (10 tests) | Contract `/products`, search JSON, 401/404/422, Bearer token | `search_keywords.json`, `auth_headers` | Đúng HTTP status, schema JSON và phân quyền |
| TC-B-10 | BDD | `tests/bdd/features/cart.feature` (2 rows) | Scenario Outline tính tiền giỏ hàng | `Combination Pliers (1)`, `Claw Hammer (3)` | Line total = unit price x quantity |

---

## 6. Kết quả CI/CD & Báo cáo lỗi trên BUGGY

- **Lượt CI xanh mới nhất trên `main`:** [Run #48632728621](https://github.com/kinprohot/toolshop-practice--NguyenHoangLuc-DangPhuocTin/actions/runs/48632728621) — cả 3 job `test (chromium)`, `test (firefox)`, `test (webkit)` đều **Success**, job `regression on BUGGY (expected to fail)` hoàn tất với `continue-on-error: true` và xuất artifact `report-buggy`.
- **Báo cáo lỗi BUGGY:** Xem chi tiết **7 lỗi thật** (`BUG-A-001`..`005` và `BUG-B-001`..`002`) kèm ảnh chụp và file trace tại [docs/BUG_REPORT.md](docs/BUG_REPORT.md).

### Kết quả CI xanh

![Kết quả CI xanh 3 trình duyệt](docs/screenshots/ci-green.png)

### Playwright Trace Viewer

![Playwright Trace Viewer](docs/screenshots/trace-viewer.png)

---

## 7. Sử dụng AI có kiểm chứng

- Nhóm sử dụng trợ lý AI trong quá trình dựng khung Page Object, rà soát cấu trúc fixture, chuẩn hóa docstring và tổng hợp tài liệu báo cáo.
- Mọi mã kiểm thử sau khi AI hỗ trợ đều được thành viên kiểm tra lại tuân thủ luật POM (không locator trong `tests/`, không assertion trong `pages/`, không dùng `time.sleep()`), chạy thực tế đạt **100% PASS trên PROD** và xác minh bắt đúng lỗi thật trên **BUGGY** trước khi merge Pull Request.
