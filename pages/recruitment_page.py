from pages.base_page import BasePage


class RecruitmentPage(BasePage):

    # Locators
    RECRUITMENT_MENU = "//span[text()='Recruitment']"

    ADD_BUTTON = "//button[normalize-space()='Add']"

    FIRST_NAME = "input[name='firstName']"

    LAST_NAME = "input[name='lastName']"

    VACANCY_DROPDOWN = "//label[text()='Vacancy']/../following-sibling::div"

    VACANCY_OPTION = "//span[contains(text(),'Senior QA Lead')]"

    EMAIL = "(//input[@placeholder='Type here'])[1]"

    SAVE_BUTTON = "//button[normalize-space()='Save']"

    STATUS_DROPDOWN = "//div[contains(@class,'oxd-select-text-input')]"

    STATUS_OPTION = "//span[text()='Shortlisted']"

    SHORTLIST_BUTTON = "//button[normalize-space()='Shortlist']"

    SUCCESS_MESSAGE = "//p[contains(@class,'oxd-text--toast-message')]"

    def open_recruitment(self):

        self.click(self.RECRUITMENT_MENU)

    def add_candidate(self, first_name, last_name, email):

        self.click(self.ADD_BUTTON)

        self.fill(self.FIRST_NAME, first_name)

        self.fill(self.LAST_NAME, last_name)

        self.click(self.VACANCY_DROPDOWN)

        self.click(self.VACANCY_OPTION)

        self.fill(self.EMAIL, email)

        self.click(self.SAVE_BUTTON)

    def shortlist_candidate(self):

        self.click(self.SHORTLIST_BUTTON)

        self.click(self.SAVE_BUTTON)

    def success_visible(self):

        return self.page.locator(self.SUCCESS_MESSAGE).is_visible()
