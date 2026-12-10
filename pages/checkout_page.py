import re

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Checkout form actions. The cart and checkout are steps on the checkout route."""

    path = "/checkout"

    def __init__(self, page):
        super().__init__(page)
        self.first_name = page.get_by_label("First name")
        self.last_name = page.get_by_label("Last name")
        self.street = page.get_by_label(re.compile(r"Street|Address", re.I))
        self.city = page.get_by_label("City")
        self.state = page.get_by_label("State")
        self.country = page.get_by_label("Country")
        self.postcode = page.get_by_label(re.compile(r"Postal code|Postcode", re.I))
        self.payment_methods = page.locator("input[name*='payment' i]")
        self.next_button = page.get_by_role("button", name=re.compile(r"continue|next|proceed", re.I))
        self.confirm_button = page.get_by_role("button", name=re.compile(r"place order|confirm|pay", re.I))
        self.success_message = page.get_by_role("alert")

    def fill_billing_details(self, first, last, address, city, state, country, postcode):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.street.fill(address)
        self.city.fill(city)
        self.state.fill(state)
        self.country.select_option(label=country)
        self.postcode.fill(postcode)
        return self

    def choose_payment(self, method: str):
        self.page.get_by_label(method, exact=True).check()
        return self

    def continue_to_next_step(self):
        self.next_button.click()
        return self

    def confirm(self):
        self.confirm_button.click()
        return self
