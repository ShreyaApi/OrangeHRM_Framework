from pages.base_page import BasePage


class LeavePage(BasePage):

    LEAVE_MENU = "//span[text()='Leave']"

    APPLY_TAB = "//a[text()='Apply']"

    LEAVE_TYPE = "//div[contains(text(),'-- Select --')]"

    LEAVE_OPTION = "//span[text()='CAN - FMLA']"

    FROM_DATE = "(//input[@placeholder='yyyy-dd-mm'])[1]"

    COMMENT_BOX = "textarea"

    APPLY_BUTTON = "button[type='submit']"

    LOADER = "//div[contains(@class,'oxd-form-loader')]"

    def open_leave_page(self):

        self.click(self.LEAVE_MENU)

    def open_apply_leave(self):

        self.click(self.APPLY_TAB)

    def wait_for_loader(self):

        self.page.wait_for_selector(self.LOADER, state="hidden")

    def apply_leave(self, from_date, comment):

        self.open_leave_page()

        self.open_apply_leave()

        # Wait for page loader
        self.wait_for_loader()

        # Select leave type
        self.click(self.LEAVE_TYPE)

        self.click(self.LEAVE_OPTION)

        # Fill date
        self.fill(self.FROM_DATE, from_date)

        # Fill comment
        self.fill(self.COMMENT_BOX, comment)

        # Apply leave
        self.click(self.APPLY_BUTTON)
