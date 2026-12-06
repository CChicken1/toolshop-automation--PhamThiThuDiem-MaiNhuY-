
import re

from pages.base_page import BasePage

# PROD loads the grid with "QUERY /products", BUGGY with "GET /products?...".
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

        # Filters and slider
        self.filter_completed = page.get_by_test_id("filter_completed")
        self.price_slider_max = page.get_by_role("slider").nth(1)

        # Pagination: test id first, CSS fallback
        self.pagination_next = (
            page.get_by_test_id("pagination-next")
            .or_(page.locator(".pagination-next a"))
        )

        # Footer link that opens a new tab
        self.footer_github = page.get_by_role(
            "link", name=re.compile(r"^GitHub")
        )

    def open(self):
        """Wait for the initial product list response."""
        with self.page.expect_response(
            lambda r: PRODUCT_LIST.search(r.url) is not None
        ):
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

    def product_card(self, name: str):
        return self.product_names.filter(
            has_text=re.compile(rf"^\s*{re.escape(name)}\s*$")
        )

    def open_product(self, name: str):
        from pages.product_page import ProductPage

        self.product_card(name).first.click()
        return ProductPage(self.page)

    def filter_by_category(self, category: str):
        """Tick a category checkbox in the sidebar."""
        self.page.get_by_label(category, exact=True).check()
        return self

    def lower_max_price(self, presses: int) -> list[str]:
        """Press PageDown on the right slider handle."""
        self.price_slider_max.focus()

        for _ in range(presses):
            with self.page.expect_response(
                lambda r: PRODUCT_LIST.search(r.url) is not None
            ) as last:
                self.page.keyboard.press("PageDown")

        return [p["name"] for p in last.value.json()["data"]]

    def go_to_next_page(self):
        """Click next page and wait for the new product list."""
        with self.page.expect_response(
            lambda r: PRODUCT_LIST.search(r.url) is not None
        ):
            self.pagination_next.click()
        return self

    def open_github_in_new_tab(self):
        """Click GitHub footer link and return the new tab."""
        with self.page.context.expect_page() as new_tab:
            self.footer_github.click()
        return new_tab.value

    def prices(self) -> list[float]:
        return [
            float(p.replace("$", ""))
            for p in self.product_prices.all_inner_texts()
        ]
