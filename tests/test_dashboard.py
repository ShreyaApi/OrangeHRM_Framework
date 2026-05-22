import pytest

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from config.config import BASE_URL
from utils.data_reader import read_json


@pytest.mark.order(9)
def test_dashboard_checks(page):

    # Read login data
    data = read_json("testdata/users.json")

    username = data["admin"]["username"]
    password = data["admin"]["password"]

    # Open application
    page.goto(BASE_URL, wait_until="domcontentloaded")

    # Page objects
    login = LoginPage(page)

    dashboard = DashboardPage(page)

    # Login
    login.login(username, password)

    # Dashboard validations
    assert page.locator("text=Quick Launch").is_visible()

    assert page.locator("text=Time at Work").is_visible()

    assert page.locator("text=My Actions").is_visible()

    print("Dashboard validation successful")
