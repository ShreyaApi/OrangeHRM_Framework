import pytest

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.pim_page import PIMPage
from config.config import BASE_URL
from utils.data_reader import read_json


@pytest.mark.order(8)
def test_sop_validation(page):

    # Read login data
    data = read_json("testdata/users.json")

    username = data["admin"]["username"]
    password = data["admin"]["password"]

    # Open application
    page.goto(BASE_URL, wait_until="domcontentloaded")

    # Page objects
    login = LoginPage(page)

    dashboard = DashboardPage(page)

    pim = PIMPage(page)

    # Login
    login.login(username, password)

    # Dashboard validation
    assert dashboard.is_loaded()

    # Open PIM module
    page.click("text=PIM")

    # Open Add Employee page
    pim.open_add_employee()

    # Verify SOP flow
    assert "addEmployee" in page.url

    print("SOP workflow validated successfully")
