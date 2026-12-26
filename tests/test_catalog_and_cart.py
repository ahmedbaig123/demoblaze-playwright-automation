from playwright.sync_api import expect
from pages.store_page import StorePage


def test_categories_and_product_cards_render(page):
    store = StorePage(page)
    store.wait_for_catalog()
    expect(store.cards.first).to_be_visible()

    for category in ("Phones", "Laptops", "Monitors"):
        store.select_category(category)
        expect(store.cards.first).to_be_visible()


def test_add_product_and_verify_cart_total(page):
    store = StorePage(page)
    title = store.open_first_product()
    alert_msg = store.add_current_product_to_cart()
    assert "added" in alert_msg.lower()

    store.go_to_cart()
    expect(page.locator("#tbodyid tr", has_text=title).first).to_be_visible()
    total_text = page.locator("#totalp").inner_text().strip()
    assert total_text.isdigit() and int(total_text) > 0