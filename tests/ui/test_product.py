
import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@pytest.mark.smoke
def test_product_add_quantity_three_updates_cart_badge(page):
    """Goal: add three products to the shopping cart.
    Precondition: Claw Hammer is available in the catalogue.
    Expected: the cart badge displays quantity 3."""
    home = HomePage(page).open()
    product = home.open_product("Claw Hammer")
    product.add_to_cart(quantity=3)

    expect(product.cart_quantity).to_have_text("3")


def test_product_add_to_cart_shows_success_message(page):
    """Goal: check the success message after adding a product.
    Precondition: the Claw Hammer product page is open.
    Expected: the message reads "Product added to shopping cart."."""
    home = HomePage(page).open()
    product = home.open_product("Claw Hammer")
    product.add_to_cart()

    expect(product.toast).to_have_text("Product added to shopping cart.")
