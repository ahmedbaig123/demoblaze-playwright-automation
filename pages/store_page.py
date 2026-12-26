from playwright.sync_api import Page


class StorePage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.cards = page.locator("#tbodyid .card")
        self.product_links = page.locator("#tbodyid .card-title a")

    def wait_for_catalog(self, timeout: int = 15000) -> None:
        self.cards.first.wait_for(state="visible", timeout=timeout)

    def select_category(self, name: str) -> None:
        self.wait_for_catalog()
        with self.page.expect_response(
            lambda r: "bycat" in r.url and r.status == 200,
            timeout=15000,
        ):
            self.page.get_by_role("link", name=name, exact=True).click()
        self.page.wait_for_load_state("domcontentloaded")
        self.wait_for_catalog()

    def open_first_product(self) -> str:
        self.wait_for_catalog()
        first_link = self.product_links.first
        title = first_link.inner_text().strip()
        first_link.click()
        self.page.get_by_role("link", name="Add to cart").wait_for(state="visible")
        return title

    def add_current_product_to_cart(self) -> str:
        with self.page.expect_event("dialog", timeout=15000) as dialog_info:
            self.page.locator("a:has-text('Add to cart')").click()
        dialog = dialog_info.value
        message = dialog.message
        dialog.accept()
        return message
    def go_to_cart(self) -> None:
        self.page.locator("#cartur").click()
        self.page.wait_for_url("**/cart.html", timeout=15000)
        self.page.locator("#totalp").wait_for(state="visible", timeout=15000)