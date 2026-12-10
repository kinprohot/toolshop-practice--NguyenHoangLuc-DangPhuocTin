"""Core UI tests owned by Member A (Home, Search, Filter, Price Slider, Product Detail, Login)."""
import re

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.login_page import LoginPage


@pytest.mark.smoke
@pytest.mark.ui
def test_home_lists_products_with_pagination(page, api):
    """Goal: verify product catalogue loads and displays pagination when total > per_page.
    Precondition: none.
    Expected: products are visible, header controls have exact labels, and pagination renders if total > per_page."""
    meta = api.get("/products", params={"page": 1}).json()
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    expect(home.nav_contact).to_have_text("Contact")
    expect(home.search_button).to_have_text("Search")
    if meta["total"] > meta["per_page"]:
        expect(home.pagination).to_be_visible()


@pytest.mark.smoke
@pytest.mark.ui
def test_search_keyword_shows_only_matching_products(page):
    """Goal: verify search filters the product grid by keyword.
    Precondition: none.
    Expected: search caption contains the keyword and every displayed product name contains it."""
    home = HomePage(page).open().search("pliers")
    expect(home.search_completed).to_be_visible()
    expect(home.search_caption).to_contain_text("pliers")
    names = home.product_names.all_inner_texts()
    assert names, "search returned no products"
    assert all("pliers" in n.lower() for n in names), names


@pytest.mark.ui
def test_search_unknown_keyword_shows_no_results(page):
    """Goal: verify empty search state when no products match.
    Precondition: none.
    Expected: 'There are no products found.' message is displayed and product count is 0."""
    home = HomePage(page).open().search("zzz-no-such-tool")
    expect(home.no_results).to_have_text("There are no products found.")
    expect(home.product_names).to_have_count(0)


@pytest.mark.ui
def test_filter_by_category_hammer_shows_matching_products(page):
    """Goal: verify category filter displays only matching products.
    Precondition: none.
    Expected: every filtered product name contains 'Hammer'."""
    home = HomePage(page).open().filter_by_category("Hammer")
    expect(home.product_names.first).to_contain_text("Hammer")
    names = home.product_names.all_inner_texts()
    assert names, "No products displayed for category Hammer"
    assert all("hammer" in n.lower() for n in names), names


@pytest.mark.ui
def test_price_slider_filters_products_under_max_price(page):
    """Goal: verify max price slider filters products to at most $15.
    Precondition: none.
    Expected: slider value is 15 and all displayed product prices are <= 15."""
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    home.set_max_price(15)
    expect(home.price_slider_max).to_have_attribute("aria-valuenow", "15")
    prices = home.prices()
    assert prices and all(p <= 15 for p in prices), prices


@pytest.mark.ui
@pytest.mark.parametrize("order", ["price,asc", "price,desc"])
def test_sort_by_price_orders_products(page, order):
    """Goal: verify sorting products by price in ascending and descending order.
    Precondition: none.
    Expected: prices on the first page match the selected sort direction."""
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    home.sort_by(order)
    expect(home.sorting_completed).to_be_visible()
    prices = home.prices()
    assert prices == sorted(prices, reverse=order.endswith("desc")), prices


@pytest.mark.smoke
@pytest.mark.ui
def test_product_detail_shows_name_price_and_add_to_cart_toast(page):
    """Goal: verify product detail page displays product info and updates cart badge on add.
    Precondition: product 'Claw Hammer' exists.
    Expected: title is 'Claw Hammer', unit price > 0, toast confirms add-to-cart, and badge shows 3."""
    product = HomePage(page).open().open_product("Claw Hammer")
    expect(product.name).to_have_text("Claw Hammer")
    assert product.price() > 0
    product.add_to_cart(quantity=3)
    expect(product.toast.first).to_contain_text("Product added to shopping cart")
    expect(product.cart_quantity).to_have_text("3")


@pytest.mark.smoke
@pytest.mark.ui
def test_login_wrong_password_shows_error(page):
    """Goal: verify invalid credentials are rejected without locking shared accounts.
    Precondition: non-existent email address (never use shared accounts).
    Expected: 'Invalid email or password' is displayed and URL stays on /auth/login."""
    login = LoginPage(page).open().login("nobody-exists-member-a@example.com", "WrongPassword123!")
    expect(login.error).to_contain_text("Invalid email or password")
    expect(page).to_have_url(re.compile(r"/auth/login$"))


@pytest.mark.ui
def test_login_empty_form_shows_required_errors(page):
    """Goal: verify client-side validation when submitting empty login form.
    Precondition: none.
    Expected: 'Email is required' and 'Password is required' error messages appear."""
    login = LoginPage(page).open()
    login.submit_button.click()
    expect(login.email_error).to_contain_text("Email is required")
    expect(login.password_error).to_contain_text("Password is required")


@pytest.mark.ui
def test_login_valid_user_redirects_to_account(page, test_user):
    """Goal: verify successful login with a fresh API-created user redirects to account page.
    Precondition: fresh user registered via test_user fixture.
    Expected: URL ends with /account and nav menu is visible."""
    login = LoginPage(page).open().login(test_user["email"], test_user["password"])
    expect(page).to_have_url(re.compile(r"/account$"))
    expect(login.nav_menu).to_be_visible()
