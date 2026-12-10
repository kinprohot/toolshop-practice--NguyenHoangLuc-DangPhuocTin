import pytest
from playwright.sync_api import expect
from pytest_bdd import given, parsers, scenarios, then, when

from pages.home_page import HomePage


pytestmark = [pytest.mark.bdd, pytest.mark.ui, pytest.mark.regression]
scenarios("cart.feature")


@given("I am on the home page", target_fixture="home")
def home(page):
    result = HomePage(page).open()
    expect(result.product_names.first).to_be_visible()
    return result


@when(parsers.parse('I search for "{term}"'), target_fixture="search_results")
def search_products(home, term):
    result = home.search(term)
    expect(result.product_names.first).to_be_visible()
    return result


@when(parsers.parse('I open the product "{product}"'), target_fixture="product_page")
def open_product(search_results, product):
    return search_results.open_product(product)


@when(parsers.parse("I add it to the cart with quantity {quantity:d}"), target_fixture="unit_price")
def add_to_cart(product_page, quantity):
    price = product_page.price()
    product_page.add_to_cart(quantity=quantity)
    expect(product_page.cart_quantity).to_have_text(str(quantity))
    return price


@when("I go to the cart", target_fixture="cart_page")
def go_to_cart(product_page):
    return product_page.go_to_cart()


@then(parsers.parse('the cart shows "{product}" with quantity {quantity:d}'))
def cart_contains_product(cart_page, product, quantity):
    expect(cart_page.product_titles).to_have_text([product])
    expect(cart_page.quantities.first).to_have_value(str(quantity))


@then(parsers.parse("the line total equals the unit price times {quantity:d}"))
def line_total_is_correct(cart_page, unit_price, quantity):
    assert cart_page.line_totals() == [pytest.approx(unit_price * quantity)]
    assert cart_page.total_value() == pytest.approx(unit_price * quantity)
