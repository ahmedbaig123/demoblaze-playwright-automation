from playwright.sync_api import Page, expect


class CartPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.cart_nav = page.locator("#cartur")
        self.rows = page.locator("#tbodyid tr")
        self.total = page.locator("#totalp")
        self.place_order_btn = page.locator("button", has_text="Place Order")

        # Place Order modal
        self.order_modal = page.locator("#orderModal")
        self.name_input = page.locator("#name")
        self.country_input = page.locator("#country")
        self.city_input = page.locator("#city")
        self.card_input = page.locator("#card")
        self.month_input = page.locator("#month")
        self.year_input = page.locator("#year")
        self.purchase_btn = page.locator("#orderModal button", has_text="Purchase")
        self.close_btn = page.locator("#orderModal button", has_text="Close")

        # SweetAlert confirmation dialog
        self.sweet_alert = page.locator(".sweet-alert")
        self.sweet_alert_title = page.locator(".sweet-alert h2")
        self.sweet_alert_ok = page.locator(".sweet-alert button.confirm")

    def open_cart(self) -> None:
        self.cart_nav.click()
        self.page.wait_for_url("**/cart.html", timeout=15000)
        expect(self.place_order_btn).to_be_visible()

    def open_order_modal(self) -> None:
        self.place_order_btn.click()
        expect(self.order_modal).to_be_visible()
        expect(self.name_input).to_be_visible()

    def fill_order(
        self,
        name: str,
        country: str = "India",
        city: str = "Hyderabad",
        card: str = "4111222233334444",
        month: str = "12",
        year: str = "2028",
    ) -> None:
        self.name_input.fill(name)
        self.country_input.fill(country)
        self.city_input.fill(city)
        self.card_input.fill(card)
        self.month_input.fill(month)
        self.year_input.fill(year)

    def submit_purchase(self) -> str:
        self.purchase_btn.click()
        expect(self.sweet_alert).to_be_visible(timeout=15000)
        title = self.sweet_alert_title.inner_text().strip()
        self.sweet_alert_ok.click()
        expect(self.sweet_alert).to_be_hidden()
        return title