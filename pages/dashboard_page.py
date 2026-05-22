from pages.base_page import BasePage


class DashboardPage(BasePage):

    DASHBOARD_TEXT = "//h6[text()='Dashboard']"

    def is_loaded(self):
        self.page.wait_for_selector(self.DASHBOARD_TEXT)
        return self.is_visible(self.DASHBOARD_TEXT)
