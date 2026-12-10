import re

from pages.base_page import BasePage

# PROD loads the grid with "QUERY /products", BUGGY with "GET /products?...". Not /products/search.
PRODUCT_LIST = re.compile(r"/products(\?.*)?$")


class HomePage(BasePage):
    path = "/"

    def __init__(self, page):
        super().__init__(page)
        self.search_box = page.get_by_test_id("search-query")
        self.search_result_count = page.get_by_test_id("search-result-count")
        self.search_button = page.get_by_test_id("search-submit")
        self.search_caption = page.get_by_test_id("search-caption")
        self.search_completed = page.get_by_test_id("search_completed")
        self.product_names = page.get_by_test_id("product-name")
        self.no_results = page.get_by_test_id("no-results")
        self.sort_select = page.get_by_test_id("sort")
        self.sorting_completed = page.get_by_test_id("sorting_completed")
        self.product_prices = page.get_by_test_id("product-price")
        self.pagination = page.locator("ul.pagination")
        self.price_slider_max = page.get_by_role("slider").nth(1)

    def open(self):
        """Return only after the first product list has arrived."""
        with self.page.expect_response(lambda r: PRODUCT_LIST.search(r.url) is not None):
            super().open()
        return self

    def search(self, keyword: str):
        self.search_box.fill(keyword)
        self.search_button.click()
        return self

    def sort_by(self, value: str):
        """value: name,asc | name,desc | price,asc | price,desc"""
        self.sort_select.select_option(value)
        return self

    def filter_by_category(self, name: str):
        self.page.get_by_label(name).check()
        return self

    def set_max_price(self, target: int):
        """Move the max price slider left until aria-valuenow reaches target."""
        self.price_slider_max.focus()
        current = int(self.price_slider_max.get_attribute("aria-valuenow") or 100)
        steps = max(0, current - target)
        for _ in range(steps):
            self.page.keyboard.press("ArrowLeft")
        self.page.wait_for_function(
            f"() => {{ const els = document.querySelectorAll('[data-test=\"product-price\"]'); "
            f"return els.length > 0 && Array.from(els).every(e => parseFloat(e.textContent.replace('$', '')) <= {target}); }}"
        )
        return self

    def product_card(self, name: str):
        return self.product_names.filter(has_text=re.compile(rf"^\s*{re.escape(name)}\s*$"))

    def open_product(self, name: str):
        from pages.product_page import ProductPage

        self.product_card(name).first.click()
        return ProductPage(self.page)

    def prices(self) -> list[float]:
        return [float(p.replace("$", "")) for p in self.product_prices.all_inner_texts()]
