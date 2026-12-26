import os
import pytest
from playwright.sync_api import expect
from pages.auth_modal import AuthModal
from dotenv import load_dotenv

load_dotenv()


def test_login_invalid_password_shows_alert(page):
    auth = AuthModal(page)
    message = auth.login_expect_alert("nonexistent_qa_user", "WrongPass!123")
    assert message.strip() != ""
    expect(auth.logout_nav).to_be_hidden()


def test_login_empty_fields_shows_alert(page):
    auth = AuthModal(page)
    auth.open_login()

    dialog_messages = []
    page.once("dialog", lambda d: (dialog_messages.append(d.message), d.accept()))

    auth.submit_btn.click()
    page.wait_for_timeout(1500)

    assert dialog_messages, "BUG: Empty login did not show any alert dialog"
    assert "please fill out" in dialog_messages[0].lower()


@pytest.mark.skipif(
    not (os.getenv("DEMOBLAZE_USER") and os.getenv("DEMOBLAZE_PASS")),
    reason="Set DEMOBLAZE_USER and DEMOBLAZE_PASS to run valid login test",
)
def test_login_and_logout_valid_user(page):
    username = os.environ["DEMOBLAZE_USER"]
    password = os.environ["DEMOBLAZE_PASS"]

    auth = AuthModal(page)
    auth.login_expect_success(username, password)
    auth.logout()