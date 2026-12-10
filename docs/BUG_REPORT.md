# BUG Report - Member B

Environment tested: BUGGY (`https://with-bugs.practicesoftwaretesting.com`, hash route `/#/`).

## BUG-B-001 - Cart item removal leaves the item in the cart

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

## BUG-B-002 - Contact form rejects a selected subject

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

## Regression run notes

- The BUGGY API requests timed out during this run; no API failures are classified as product bugs without a response.
- The cart API is a documented environment difference and is excluded on BUGGY because `/carts` is unavailable there.
- Product-list requests also timed out in several UI/BDD cases. Those failures are service/network interruptions, not confirmed application bugs.
- The empty-catalogue route test reproduced the missing empty-state message. Search/empty-state behavior is assigned to Member A's core UI scope, so it is not duplicated here.
- Hash routing (`/#/`) was configured as required and is an environment difference, not a bug.
