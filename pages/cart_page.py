import re
from pages.base_page import BasePage


def money(text: str) -> float:
    """Convert a currency label such as '$28.30' to a number."""
    return float(text.replace("$", "").replace(",", "").strip())


class CartPage(BasePage):
    path = "/checkout"

    def __init__(self, page):
        super().__init__(page)
        self.product_rows = page.locator("tbody tr")
        self.product_titles = page.get_by_test_id("product-title")
        self.empty_message = page.get_by_text("The cart is empty. Nothing to display.", exact=True)
        self.quantities = page.get_by_test_id("product-quantity")
        self.line_prices = page.get_by_test_id("line-price")
        self.total = page.get_by_test_id("cart-total")
        self.continue_shopping = page.get_by_test_id("continue-shopping")
        self.checkout_button = page.get_by_role("button", name=re.compile(r"checkout|proceed", re.I))
        self.remove_buttons = page.locator("tbody tr .btn-danger")

    def set_quantity(self, index: int, quantity: int):
        self.quantities.nth(index).fill(str(quantity))
        return self

    def update_quantity(self, index: int, quantity: int):
        self.set_quantity(index, quantity)
        self.quantities.nth(index).press("Enter")
        return self

    def remove_product(self, index: int = 0):
        self.remove_buttons.nth(index).click()
        return self

    def line_totals(self) -> list[float]:
        return [money(t) for t in self.line_prices.all_inner_texts()]

    def total_value(self) -> float:
        return money(self.total.inner_text())
