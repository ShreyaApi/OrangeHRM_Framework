import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.leave_page import LeavePage
from utils.data_reader import read_json
from config.config import BASE_URL


@pytest.mark.order(6)
def test_status_transition(page):

    # Read user data
    data = read_json("testdata/users.json")

    username = data["admin"]["username"]
    password = data["admin"]["password"]

    # Open application
    page.goto(BASE_URL, wait_until="domcontentloaded")

    # Page objects
    login = LoginPage(page)
    dashboard = DashboardPage(page)
    leave = LeavePage(page)

    # Login
    login.login(username, password)

    # Dashboard validation
    assert dashboard.is_loaded()

    # Open Leave module
    leave.open_leave_page()

    # Open Leave List
    page.click("text=Leave List")

    # Validation
    assert "viewLeaveList" in page.url
    print("Status transition page opened successfully")
