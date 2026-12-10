# BUG Report - Toolshop BUGGY (Member A & Member B)

Environment tested: BUGGY (`https://with-bugs.practicesoftwaretesting.com`, hash route `/#/`).

> **Classification rule:** A defect counts as a confirmed product bug when it is **GREEN on PROD**, **RED on BUGGY**, violates expected business behavior, and has screenshot/trace evidence attached.

---

## Summary Table (7 Confirmed Product Bugs)

| Code | Owner | Feature | Title | Test case | Evidence |
|---|---|---|---|---|---|
| BUG-A-001 | Member A | Header / Navigation | Header link & search button contain typos (`Contakt`, `Serch`) | `tests/ui/test_core_ui.py::test_home_lists_products_with_pagination` | [Screenshot](screenshots/BUG-A-001.png) |
| BUG-A-002 | Member A | Product Search | Empty search result does not display `"There are no products found."` | `tests/ui/test_core_ui.py::test_search_unknown_keyword_shows_no_results` | [Screenshot](screenshots/BUG-A-002.png), [Trace](traces/BUG-A-002.zip) |
| BUG-A-003 | Member A | Product / Cart | Add to cart displays error toast `"Oeps, something went wrong."` | `tests/ui/test_core_ui.py::test_product_detail_shows_name_price_and_add_to_cart_toast` | [Screenshot](screenshots/BUG-A-003.png), [Trace](traces/BUG-A-003.zip) |
| BUG-A-004 | Member A | Authentication | Empty login form submission shows no required field errors | `tests/ui/test_core_ui.py::test_login_empty_form_shows_required_errors` | [Screenshot](screenshots/BUG-A-004.png), [Trace](traces/BUG-A-004.zip) |
| BUG-A-005 | Member A | Authentication / Nav | Logged-in user menu displays `"User Data not found"` instead of user name | `tests/ui/test_core_ui.py::test_login_valid_user_redirects_to_account` | [Screenshot](screenshots/BUG-A-005.png), [Trace](traces/BUG-A-005.zip) |
| BUG-B-001 | Member B | Cart | Cart item removal leaves the item in the cart | `tests/ui/test_member_b_business.py::test_cart_remove_item_leaves_empty_cart` | [Screenshot](screenshots/BUG-B-001.png), [Trace](traces/BUG-B-001.zip) |
| BUG-B-002 | Member B | Contact | Contact form rejects a selected subject | `tests/ui/test_member_b_business.py::test_contact_valid_form_accepts_empty_attachment` | [Screenshot](screenshots/BUG-B-002.png), [Trace](traces/BUG-B-002.zip) |

---

## Member A Confirmed Bugs

### BUG-A-001 - Header link & search button contain typos (`Contakt`, `Serch`)

- **Feature:** Header / Global Navigation
- **Classification:** Confirmed product bug on BUGGY
- **Test case:** `tests/ui/test_core_ui.py::test_home_lists_products_with_pagination`
- **Steps to reproduce:**
  1. Open `/#/`.
  2. Inspect the top navigation bar and the search submit button.
- **Expected:** The contact navigation link displays `Contact` and the search button displays `Search`.
- **Actual:** The navigation link displays `Contakt` (`[data-test="nav-contact"]`) and the search button displays `Serch`.
- **Evidence:** [Screenshot](screenshots/BUG-A-001.png).

### BUG-A-002 - Empty search result does not display `"There are no products found."`

- **Feature:** Product Search
- **Classification:** Confirmed product bug on BUGGY
- **Test case:** `tests/ui/test_core_ui.py::test_search_unknown_keyword_shows_no_results`
- **Steps to reproduce:**
  1. Open `/#/`.
  2. Enter `zzz-no-such-tool` into the search input and submit.
- **Expected:** `[data-test="no-results"]` displays `"There are no products found."` and product count is `0`.
- **Actual:** `[data-test="no-results"]` is missing from the DOM; only `"0 products found for 'zzz-no-such-tool'"` appears.
- **Evidence:** [Screenshot](screenshots/BUG-A-002.png), [Playwright trace](traces/BUG-A-002.zip).

### BUG-A-003 - Add to cart displays error toast `"Oeps, something went wrong."`

- **Feature:** Product Detail / Add to Cart
- **Classification:** Confirmed product bug on BUGGY
- **Test case:** `tests/ui/test_core_ui.py::test_product_detail_shows_name_price_and_add_to_cart_toast`
- **Steps to reproduce:**
  1. Open `/#/` and click product **Claw Hammer**.
  2. Set quantity to `3` and click **Add to cart**.
- **Expected:** A success toast containing `"Product added to shopping cart"` is displayed.
- **Actual:** A red error toast (`bg-danger`) appears with `"Oeps, something went wrong."`.
- **Evidence:** [Screenshot](screenshots/BUG-A-003.png), [Playwright trace](traces/BUG-A-003.zip).

### BUG-A-004 - Empty login form submission shows no required field errors

- **Feature:** Authentication / Login
- **Classification:** Confirmed product bug on BUGGY
- **Test case:** `tests/ui/test_core_ui.py::test_login_empty_form_shows_required_errors`
- **Steps to reproduce:**
  1. Open `/#/auth/login`.
  2. Leave Email and Password blank and click **Login**.
- **Expected:** Validation errors `"Email is required"` and `"Password is required"` are displayed.
- **Actual:** Neither `[data-test="email-error"]` nor `[data-test="password-error"]` is rendered.
- **Evidence:** [Screenshot](screenshots/BUG-A-004.png), [Playwright trace](traces/BUG-A-004.zip).

### BUG-A-005 - Logged-in user menu displays `"User Data not found"` instead of user name

- **Feature:** Authentication / Account Navigation
- **Classification:** Confirmed product bug on BUGGY
- **Test case:** `tests/ui/test_core_ui.py::test_login_valid_user_redirects_to_account`
- **Steps to reproduce:**
  1. Register a fresh user via API (`POST /users/register`).
  2. Open `/#/auth/login` and log in with the newly registered credentials.
- **Expected:** Redirects to `/#/account` and `[data-test="nav-menu"]` displays the authenticated user's name.
- **Actual:** Redirects to `/#/account`, but the header menu shows `"User Data not found"` without `[data-test="nav-menu"]`.
- **Evidence:** [Screenshot](screenshots/BUG-A-005.png), [Playwright trace](traces/BUG-A-005.zip).

---

## Member B Confirmed Bugs

### BUG-B-001 - Cart item removal leaves the item in the cart

- **Feature:** Cart
- **Classification:** Confirmed product bug on BUGGY
- **Test case:** `tests/ui/test_member_b_business.py::test_cart_remove_item_leaves_empty_cart`
- **Steps to reproduce:**
  1. Open `/#/` and select **Combination Pliers**.
  2. Add one item to the cart.
  3. Open the cart and click the red **X** in the product row.
- **Expected:** The product row is removed, the cart badge updates, and the cart total becomes zero.
- **Actual:** The row remains with quantity `1`; its line total shows `$00.00` while the cart total remains `$14.15`. The test still finds one product row after clicking remove.
- **Evidence:** [Screenshot](screenshots/BUG-B-001.png), [Playwright trace](traces/BUG-B-001.zip).

### BUG-B-002 - Contact form rejects a selected subject

- **Feature:** Contact
- **Classification:** Confirmed product bug on BUGGY
- **Test case:** `tests/ui/test_member_b_business.py::test_contact_valid_form_accepts_empty_attachment`
- **Steps to reproduce:**
  1. Open `/#/contact`.
  2. Enter valid first name, last name, email, and message.
  3. Select **Customer service** as the subject and attach an empty `.txt` file (0 bytes).
  4. Click **Send**.
- **Expected:** The selected subject is accepted and the valid message is submitted.
- **Actual:** The test confirms the selected subject value is non-empty before submission, but the form displays **Subject is required** and does not submit.
- **Evidence:** [Screenshot](screenshots/BUG-B-002.png), [Playwright trace](traces/BUG-B-002.zip).

---

## Regression Run Notes & Non-Bug Classification

| Category | Reason / Observation |
|---|---|
| **Environment differences** | Hash routing (`/#/`) handled via `ROUTE_PREFIX=/#`; `register_user()` in `conftest.py` handles legacy flat address schema on BUGGY; `/carts` API is unavailable on BUGGY (excluded/not a bug). |
| **Data differences** | PROD has 50 products (string IDs) while BUGGY has 26 products (numeric IDs); tests never assert hardcoded counts or IDs. |
| **Network / Timeout** | During Member B's API/BDD run against public BUGGY, some `/products` requests timed out due to public server load; `test_price_slider_filters_products_under_max_price` also timed out waiting for filtered prices <= 15 on BUGGY. |
