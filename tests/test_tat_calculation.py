import pytest
import time

from pages.login_page import LoginPage
from pages.pim_page import PIMPage
from pages.dashboard_page import DashboardPage
from config.config import BASE_URL
from utils.data_reader import read_json


@pytest.mark.order(10)
def test_tat_calculation(page):

    # Read data
    user_data = read_json("testdata/users.json")

    employee_data = read_json("testdata/employees.json")

    username = user_data["admin"]["username"]

    password = user_data["admin"]["password"]

    first_name = employee_data["employee"]["first_name"]

    last_name = employee_data["employee"]["last_name"]

    # Start timer
    start_time = time.time()

    # Open app
    page.goto(BASE_URL, wait_until="domcontentloaded")

    # Page objects
    login = LoginPage(page)

    dashboard = DashboardPage(page)

    pim = PIMPage(page)

    # Login
    login.login(username, password)

    assert dashboard.is_loaded()

    # Open PIM
    page.click("text=PIM")

    # Create employee
    pim.create_employee(first_name, last_name)

    # End timer
    end_time = time.time()

    tat = end_time - start_time

    print(f"TAT: {tat} seconds")

    assert tat < 60
