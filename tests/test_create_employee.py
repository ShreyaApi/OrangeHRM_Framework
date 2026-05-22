import pytest
from pages.login_page import LoginPage
from pages.pim_page import PIMPage
from pages.dashboard_page import DashboardPage
from utils.data_reader import read_json
from config.config import BASE_URL


@pytest.mark.order(4)
def test_create_employee(page):

    # Read login data
    user_data = read_json("testdata/users.json")

    username = user_data["admin"]["username"]
    password = user_data["admin"]["password"]

    # Read employee data
    employee_data = read_json("testdata/employees.json")

    first_name = employee_data["employee"]["first_name"]
    last_name = employee_data["employee"]["last_name"]

    print(f"Creating Employee: {first_name} {last_name}")

    # Open application
    page.goto(BASE_URL, wait_until="domcontentloaded")

    # Page objects
    login = LoginPage(page)
    dashboard = DashboardPage(page)
    pim = PIMPage(page)

    # Login
    login.login(username, password)

    # Verify dashboard
    assert dashboard.is_loaded()

    # Navigate to PIM
    page.click("text=PIM")

    # Create employee
    pim.create_employee(first_name, last_name)

    # Validation
    page.wait_for_url("**/viewPersonalDetails/**")

    assert "viewPersonalDetails" in page.url

    print("Employee created successfully")
