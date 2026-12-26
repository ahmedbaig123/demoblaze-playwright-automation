from playwright.sync_api import expect
from pages.contact_modal import ContactModal


def test_tc09_open_contact_modal_from_navbar(page):
    contact = ContactModal(page)
    contact.open_contact()

    expect(contact.email_input).to_be_visible()
    expect(contact.name_input).to_be_visible()
    expect(contact.message_input).to_be_visible()
    expect(contact.send_btn).to_be_visible()


def test_tc10_send_valid_contact_message(page):
    contact = ContactModal(page)
    contact.open_contact()
    contact.fill_form("qa.tester@example.com", "Fahad QA", "Checking contact form flow.")

    alert_text = contact.send_expect_alert()
    assert "thanks" in alert_text.lower(), f"Unexpected alert: {alert_text!r}"
    expect(contact.modal).to_be_hidden()


def test_tc11_submit_contact_with_empty_fields_candidate_bug(page):
    contact = ContactModal(page)
    contact.open_contact()

    alert_text = contact.send_expect_alert()
    # Expected validation behavior: must NOT accept a completely blank form.
    assert "thanks" not in alert_text.lower(), (
        f"BUG (TC-11): Empty Contact form succeeded with alert: {alert_text!r}"
    )


def test_tc12_close_contact_modal_discards_or_retains_draft(page):
    contact = ContactModal(page)
    contact.open_contact()
    contact.fill_form("draft@example.com", "Draft User", "Temporary message")
    contact.close_with_button()

    contact.open_contact()
    remaining_email = contact.email_input.input_value()
    remaining_msg = contact.message_input.input_value()
    # Log as a UX bug report if draft text leaks across modal open/close cycles.
    assert remaining_email == "" and remaining_msg == "", (
        f"BUG/UX (TC-12): Draft persisted after close: email={remaining_email!r}, msg={remaining_msg!r}"
    )