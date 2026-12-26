from playwright.sync_api import expect
from pages.auth_modal import AuthModal
from pages.cart_page import CartPage
from pages.store_page import StorePage


def test_tc19_place_order_with_empty_cart_candidate_bug(page):
    cart = CartPage(page)
    cart.open_cart()

    assert cart.rows.count() == 0, "Expected empty cart for TC-19"
    cart.open_order_modal()
    cart.fill_order(name="Fahad QA", card="4111222233334444")

    confirmation = cart.submit_purchase()
    assert "thank you" not in confirmation.lower(), (
        f"BUG: Checkout succeeded with empty cart! Confirmation: {confirmation!r}"
    )


def test_tc20_place_order_with_non_numeric_card_candidate_bug(page):
    store = StorePage(page)
    store.open_first_product()
    alert_msg = store.add_current_product_to_cart()
    assert "added" in alert_msg.lower()

    cart = CartPage(page)
    cart.open_cart()
    expect(cart.rows.first).to_be_visible()

    cart.open_order_modal()
    cart.fill_order(name="Fahad QA", card="not-a-card-number")

    confirmation = cart.submit_purchase()
    assert "thank you" not in confirmation.lower(), (
        f"BUG: Checkout accepted non-numeric card! Confirmation: {confirmation!r}"
    )


def test_tc21_login_modal_retains_draft_after_close_candidate_bug(page):
    auth = AuthModal(page)
    auth.open_login()
    auth.username_input.fill("draft_login_user")
    auth.password_input.fill("DraftPass123")

    page.locator("#logInModal button", has_text="Close").click()
    expect(auth.modal).to_be_hidden()

    auth.open_login()
    assert auth.username_input.input_value() == "", (
        f"BUG: Login username persisted after close: {auth.username_input.input_value()!r}"
    )


def test_tc22_order_modal_retains_draft_after_close_candidate_bug(page):
    cart = CartPage(page)
    cart.open_cart()
    cart.open_order_modal()
    cart.fill_order(name="Draft Buyer", card="9999888877776666")

    cart.close_btn.click()
    expect(cart.order_modal).to_be_hidden()

    cart.open_order_modal()
    assert cart.name_input.input_value() == "" and cart.card_input.input_value() == "", (
        f"BUG: Order modal draft persisted: name={cart.name_input.input_value()!r}, "
        f"card={cart.card_input.input_value()!r}"
    )