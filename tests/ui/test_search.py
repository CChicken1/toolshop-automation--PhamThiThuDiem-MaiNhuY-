
import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@pytest.mark.smoke
def test_search_keyword_shows_only_matching_products(page):
    """Goal: search for products by keyword.
    Precondition: the home page is open.
    Expected: every displayed product name contains "pliers"."""
    home = HomePage(page).open().search("pliers")

    expect(home.search_completed).to_be_visible()

    names = home.product_names.all_inner_texts()
    assert names, "search returned no products"
    assert all("pliers" in name.lower() for name in names), names


def test_search_unknown_keyword_shows_no_results_message(page):
    """Goal: search for a keyword that does not exist.
    Precondition: the home page is open.
    Expected: the no-results message is displayed."""
    home = HomePage(page).open().search("zz-no-such-product-987xyz")

    expect(home.search_completed).to_be_visible()
    expect(home.no_results).to_be_visible()


@pytest.mark.parametrize(
    "sort_type, expected_order",
    [
        ("price,asc", "ascending"),
        ("price,desc", "descending"),
    ],
)
def test_sort_by_price_orders_products(page, sort_type, expected_order):
    """Goal: sort products by price in both directions.
    Precondition: the product list is open.
    Expected: prices follow the selected order."""
    home = HomePage(page).open().sort_by(sort_type)

    expect(home.sorting_completed).to_be_visible()

    prices = home.prices()
    assert len(prices) > 1, prices

    if expected_order == "ascending":
        assert prices == sorted(prices), prices
    else:
        assert prices == sorted(prices, reverse=True), prices


def test_catalogue_next_page_shows_other_products(page):
    """Goal: navigate to the next catalogue page.
    Precondition: the first catalogue page is open.
    Expected: the next page displays different products."""
    home = HomePage(page).open()

    # Wait until products are actually rendered.
    expect(home.product_names.first).to_be_visible()

    first_page_names = home.product_names.all_inner_texts()
    assert first_page_names, "the first page has no products"

    home.go_to_next_page()

    # Wait until the first product changes.
    expect(home.product_names.first).not_to_have_text(
        first_page_names[0]
    )

    second_page_names = home.product_names.all_inner_texts()
    assert second_page_names, "the second page has no products"
    assert first_page_names != second_page_names
