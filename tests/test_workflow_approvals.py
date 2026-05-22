import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.leave_page import LeavePage
from utils.data_reader import read_json
from config.config import BASE_URL


@pytest.mark.order(5)
def test_workflow_approval(page):

    # Read user data
    user_data = read_json("testdata/users.json")

    username = user_data["admin"]["username"]
    password = user_data["admin"]["password"]

    # Open application
    page.goto(BASE_URL, wait_until="domcontentloaded")

    # Page objects
    login = LoginPage(page)
    dashboard = DashboardPage(page)
    leave = LeavePage(page)

    # Login
    login.login(username, password)

    # Verify dashboard
    assert dashboard.is_loaded()

    # Open Leave module
    leave.open_leave_page()

    # Open Apply page
    leave.open_apply_leave()

    page.wait_for_timeout(5000)

    # Validation
    assert "applyLeave" in page.url

    print("Workflow approval page opened successfully")
