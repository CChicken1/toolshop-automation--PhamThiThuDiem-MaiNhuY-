
import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage

pytestmark = [pytest.mark.ui, pytest.mark.regression]


@pytest.mark.smoke
def test_login_unknown_email_shows_invalid_credentials(page):
    """Goal: reject an unknown email and password.
    Precondition: the login page is open.
    Expected: the invalid credentials error is displayed."""
    login = LoginPage(page).open()
    login.login("unknown.qa@example.com", "WrongPassword123")

    expect(login.error).to_be_visible()


def test_login_empty_form_shows_required_errors(page):
    """Goal: validate required fields in the login form.
    Precondition: the login page is open and both fields are empty.
    Expected: email and password required errors are displayed."""
    login = LoginPage(page).open()
    login.submit_empty()

    expect(login.email_error).to_be_visible()
    expect(login.password_error).to_be_visible()