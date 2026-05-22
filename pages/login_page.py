from pages.base_page import BasePage


class LoginPage(BasePage):

    USERNAME = "input[name='username']"
    PASSWORD = "input[name='password']"
    LOGIN_BTN = "button[type='submit']"

    def login(self, user, pwd):
        self.fill(self.USERNAME, user)
        self.fill(self.PASSWORD, pwd)
        self.click(self.LOGIN_BTN)

        self.page.wait_for_load_state("networkidle")
