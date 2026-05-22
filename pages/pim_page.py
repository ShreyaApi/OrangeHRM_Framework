from pages.base_page import BasePage


class PIMPage(BasePage):

    ADD_EMPLOYEE = "text=Add Employee"
    FIRST_NAME = "input[name='firstName']"
    LAST_NAME = "input[name='lastName']"
    SAVE_BUTTON = "button[type='submit']"

    # Open Add Employee page
    def open_add_employee(self):

        self.click(self.ADD_EMPLOYEE)

    # Create employee
    def create_employee(self, first_name, last_name):

        self.open_add_employee()

        self.fill(self.FIRST_NAME, first_name)
        self.fill(self.LAST_NAME, last_name)

        self.click(self.SAVE_BUTTON)

    # Submit empty form
    def submit_empty_employee_form(self):

        self.open_add_employee()

        self.click(self.SAVE_BUTTON)
