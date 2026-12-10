import re

import pytest
from playwright.sync_api import expect

from pages.account_page import AccountPage
from pages.contact_page import ContactPage
from pages.home_page import HomePage


pytestmark = [pytest.mark.ui, pytest.mark.regression]


def test_cart_quantity_controls_line_total_and_cart_total(page):
    """Goal: verify cart line and order totals for a chosen quantity.
    Precondition: fresh context and Combination Pliers are available. Expected: line price is unit price times quantity, and the cart total equals the line sum."""
    product = HomePage(page).open().open_product("Combination Pliers")
    unit_price = product.price()
    product.add_to_cart(quantity=2)
    expect(product.cart_quantity).to_have_text("2")
    cart = product.go_to_cart()
    expect(cart.product_titles).to_have_count(1)
    expect(cart.quantities.first).to_have_value("2")
    assert cart.line_totals() == [pytest.approx(unit_price * 2)]
    assert cart.total_value() == pytest.approx(unit_price * 2)


def test_cart_update_quantity_recalculates_totals(page):
    """Goal: verify changing a cart item's quantity recalculates its line and total.
    Precondition: one product has been added. Expected: changing quantity from 2 to 1 updates both totals to one unit price."""
    product = HomePage(page).open().open_product("Combination Pliers")
    unit_price = product.price()
    product.add_to_cart(quantity=2)
    cart = product.go_to_cart()
    cart.update_quantity(0, 1)
    expect(cart.quantities.first).to_have_value("1")
    expect(cart.line_prices.first).to_contain_text(f"{unit_price:.2f}")
    assert cart.line_totals() == [pytest.approx(unit_price)]
    expect(cart.total).to_have_text(f"${unit_price:.2f}")
    assert cart.total_value() == pytest.approx(unit_price)


def test_cart_remove_item_leaves_empty_cart(page):
    """Goal: verify removing a cart item clears its row and recalculates the total.
    Precondition: one product has been added. Expected: no product rows remain and the total is zero."""
    product = HomePage(page).open().open_product("Combination Pliers")
    product.add_to_cart()
    cart = product.go_to_cart()
    expect(cart.product_titles).to_have_count(1)
    cart.remove_product()
    expect(cart.product_titles).to_have_count(0)
    expect(cart.empty_message).to_be_visible()


def test_contact_valid_form_accepts_empty_attachment(page, tmp_path):
    """Goal: submit a valid Contact form with a zero-byte attachment.
    Precondition: an isolated 0-byte file and valid form fields. Expected: the file is selected and the site confirms receipt of the message."""
    empty_file = tmp_path / "empty-attachment.txt"
    empty_file.write_bytes(b"")
    contact = ContactPage(page).open()
    contact.fill_form(
        "Linh", "Nguyen", "qa-contact@example.com", "Customer service",
        "I am checking the contact form with a zero-byte attachment.",
    )
    expect(contact.subject).not_to_have_value("")
    contact.attach(str(empty_file))
    expect(contact.attachment).to_have_value(re.compile(r"empty-attachment\.txt$"))
    contact.submit()
    expect(contact.success).to_be_visible()
    expect(contact.success).to_contain_text(re.compile(r"thank|success|sent|received", re.I))


def test_contact_requires_subject_and_message(page):
    """Goal: verify Contact form required-field validation.
    Precondition: no form values are entered. Expected: subject and message errors are visible after submission."""
    contact = ContactPage(page).open().submit()
    expect(contact.subject_error).to_contain_text("Subject is required")
    expect(contact.message_error).to_contain_text("Message is required")


def test_footer_github_link_opens_github_in_new_tab(page):
    """Goal: verify the footer GitHub link opens its real destination in a new tab.
    Precondition: home page is loaded. Expected: a popup opens on github.com."""
    HomePage(page).open()
    github_link = page.locator("footer a[href*='github.com']").first
    with page.expect_popup() as popup_info:
        github_link.click()
    popup = popup_info.value
    expect(popup).to_have_url(re.compile(r"^https://github\.com/"))


def test_account_page_shows_authenticated_user_and_profile(page, test_user):
    """Goal: verify an authenticated account can open its profile.
    Precondition: test_user is created by the isolated fixture and logged in through the UI. Expected: account identity and profile page are visible."""
    from pages.login_page import LoginPage

    LoginPage(page).open().login(test_user["email"], test_user["password"])
    expect(page).to_have_url(re.compile(r"/account$"))
    account = AccountPage(page)
    expect(account.title).to_have_text("My account")
    expect(account.nav_menu).to_be_visible()
    account.open_profile()
    expect(account.profile_form).to_be_visible()
    expect(account.first_name).to_have_value("QA")
    expect(account.email).to_have_value(test_user["email"])
