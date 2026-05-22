import time
from pages.base_page import BasePage


class TATPage(BasePage):

    SAVE_BUTTON = "button[type='submit']"

    def measure_save_time(self):

        start_time = time.time()

        self.click(self.SAVE_BUTTON)

        self.page.wait_for_load_state("networkidle")

        end_time = time.time()

        tat = end_time - start_time

        return tat
