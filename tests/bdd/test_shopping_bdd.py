
import pytest
from playwright.sync_api import expect
from pytest_bdd import given, when, then, parsers, scenarios

from pages.home_page import HomePage
from pages.cart_page import money

pytestmark = [
    pytest.mark.bdd,
    pytest.mark.ui,
    pytest.mark.regression,
]

scenarios("shopping.feature")


@given("I am on the home page", target_fixture="home")
def home_page(page):
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    return home


@when(parsers.parse('I search for "{keyword}"'))
def search(home, keyword):
    home.search(keyword)
    expect(home.search_completed).to_be_visible()


@when(parsers.parse('I open the product "{product}"'), target_fixture="product_page")
def open_product(home, product):
    return home.open_product(product)


@when(
    parsers.parse("I add it to the cart with quantity {quantity:d}"),
    target_fixture="purchase",
)
def add_to_cart(product_page, quantity):
    unit_price = product_page.price()
    product_page.add_to_cart(quantity=quantity)

    return {
        "unit_price": unit_price,
        "quantity": quantity,
    }


@when("I open the cart", target_fixture="cart")
def open_cart(product_page):
    return product_page.go_to_cart()


@then(parsers.parse('the cart contains "{product}"'))
def cart_contains_product(cart, product, purchase):
    expect(cart.product_titles).to_contain_text(product)

    expect(cart.quantities).to_have_count(1)
    expect(cart.quantities).to_have_value(str(purchase["quantity"]))


@then(parsers.parse(
    "the line price equals the unit price times {quantity:d}"
))
def line_price_is_correct(cart, purchase, quantity):
    assert quantity == purchase["quantity"]

    line_total = cart.line_totals()[0]
    expected_total = purchase["unit_price"] * quantity

    assert round(line_total, 2) == round(expected_total, 2)


@then("the cart total equals the sum of the line prices")
def cart_total_is_correct(cart):
    line_totals = cart.line_totals()
    expected_total = sum(line_totals)
    actual_total = cart.total_value()

    assert round(actual_total, 2) == round(expected_total, 2)
