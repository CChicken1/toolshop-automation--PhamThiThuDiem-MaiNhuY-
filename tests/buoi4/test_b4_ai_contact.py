from playwright.sync_api import expect

from pages.contact_page import ContactPage


def test_contact_without_subject_shows_error(page):
    contact = ContactPage(page).open()
    contact.first_name.fill("Lan")
    contact.last_name.fill("Nguyen")
    contact.email.fill("lan.nguyen@example.com")
    contact.message.fill("I have a question about my order.")

    # Để trống Subject rồi gửi form.
    contact.submit()

    expect(contact.subject_error).to_have_text("Subject is required")