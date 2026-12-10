from pages.base_page import BasePage


class AccountPage(BasePage):
    path = "/account"

    def __init__(self, page):
        super().__init__(page)
        self.title = page.get_by_test_id("page-title")
        self.nav_invoices = page.get_by_test_id("nav-invoices")
        self.nav_profile = page.get_by_test_id("nav-profile")
        self.profile_heading = page.get_by_role("heading", name="Profile", exact=True)
        self.profile_form = page.locator("form").filter(has=self.profile_heading)
        self.first_name = page.get_by_label("First name")
        self.email = page.get_by_label("Email address")
        self.save_button = page.get_by_role("button", name="Update Profile", exact=True)
        self.success = page.get_by_role("alert")

    def open_invoices(self):
        self.nav_invoices.click()
        return self

    def open_profile(self):
        self.nav_profile.click()
        return self

    def save_profile(self):
        self.save_button.click()
        return self
