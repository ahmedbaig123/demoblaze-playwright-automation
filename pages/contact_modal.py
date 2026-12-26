from playwright.sync_api import Page, expect


class ContactModal:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.contact_nav = page.locator("#navbarExample a.nav-link", has_text="Contact")
        self.toggler = page.locator(".navbar-toggler")
        self.modal = page.locator("#exampleModal")
        self.email_input = page.locator("#recipient-email")
        self.name_input = page.locator("#recipient-name")
        self.message_input = page.locator("#message-text")
        self.send_btn = page.locator("#exampleModal button", has_text="Send message")
        self.close_btn = page.locator("#exampleModal button", has_text="Close")
        self.dismiss_x = page.locator("#exampleModal button.close")

    def open_contact(self) -> None:
        # On narrow mobile viewports, expand the collapsed Bootstrap menu first.
        if self.toggler.is_visible() and not self.contact_nav.is_visible():
            self.toggler.click()
            expect(self.contact_nav).to_be_visible()

        self.contact_nav.click()
        expect(self.modal).to_be_visible()
        expect(self.email_input).to_be_visible()

    def fill_form(self, email: str, name: str, message: str) -> None:
        self.email_input.fill(email)
        self.name_input.fill(name)
        self.message_input.fill(message)

    def send_expect_alert(self, timeout: int = 15000) -> str:
        captured: list[str] = []

        def _on_dialog(dialog) -> None:
            captured.append(dialog.message)
            dialog.accept()

        self.page.once("dialog", _on_dialog)
        self.send_btn.click(force=True)
        self.page.wait_for_timeout(1200)
        return captured[0] if captured else ""

    def close_with_button(self) -> None:
        self.close_btn.click()
        expect(self.modal).to_be_hidden()

    def close_with_x(self) -> None:
        self.dismiss_x.click()
        expect(self.modal).to_be_hidden()