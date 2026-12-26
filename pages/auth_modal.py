from playwright.sync_api import Page, expect

class AuthModal:
    def __init__(self, page:Page)-> None:
        self.page = page
        self.login_nav = page.locator("#login2")
        self.logout_nav = page.locator('#logout2')
        self.modal = page.locator('#logInModal')
        self.username_input = page.locator('#loginusername')
        self.password_input= page.locator('#loginpassword')
        self.submit_btn = page.locator("#logInModal button", has_text="Log in")
        self.welcome_label = page.locator("#nameofuser")

    def open_login(self) -> None:
        self.login_nav.click()
        expect(self.modal).to_be_visible()
        expect(self.username_input).to_be_visible()

    def login_expect_success(self, username:str, password:str) -> None:
        self.open_login()
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.submit_btn.click()

        expect(self.modal).to_be_hidden(timeout=15000)
        expect(self.welcome_label).to_contain_text(f"Welcome {username}",timeout=15000)
        expect(self.logout_nav).to_be_visible()

    def login_expect_alert(self, username: str, password: str) -> str:
        self.open_login()
        self.username_input.fill(username)
        self.password_input.fill(password)

        with self.page.expect_event("dialog", timeout=15000) as dialog_info:
            self.submit_btn.click()

        dialog = dialog_info.value
        message = dialog.message
        dialog.accept()
        return message

    def logout(self) -> None:
        self.logout_nav.click()
        expect(self.login_nav).to_be_visible(timeout=15000)
        expect(self.welcome_label).to_be_hidden()