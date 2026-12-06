
import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@pytest.mark.smoke
def test_cart_line_price_equals_unit_price_times_quantity(page):
    """Goal: verify the cart line price calculation.
    Precondition: add three Claw Hammers to the cart.
    Expected: line price equals unit price multiplied by quantity."""
    home = HomePage(page).open()
    product = home.open_product("Claw Hammer")
    unit_price = product.price()

    product.add_to_cart(quantity=3)
    cart = product.go_to_cart()

    expect(cart.line_prices.first).to_be_visible()

    line_total = cart.line_totals()[0]
    assert round(line_total, 2) == round(unit_price * 3, 2)


def test_cart_continue_shopping_returns_to_product_list(page):
    """Goal: return to the product list from the cart.
    Precondition: one Claw Hammer is in the cart.
    Expected: the product grid is visible after clicking Continue Shopping."""
    product = HomePage(page).open().open_product("Claw Hammer").add_to_cart()
    expect(product.cart_quantity).to_have_text("1")

    cart = product.go_to_cart()
    expect(cart.product_titles.first).to_have_text("Claw Hammer")

    cart.continue_shopping.click()
    expect(HomePage(page).product_names.first).to_be_visible()
