import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.data_reader import read_json
from utils.logger import get_logger
from config.config import BASE_URL

logger = get_logger()


@pytest.mark.order(1)
def test_login(page):

    logger.info("===== Test Login Started =====")

    # Read test data
    data = read_json("testdata/users.json")

    username = data["admin"]["username"]
    password = data["admin"]["password"]

    logger.info("User data loaded successfully")

    # Open application
    page.goto(BASE_URL, wait_until="domcontentloaded")

    logger.info("Application opened")

    # Page objects
    login = LoginPage(page)
    dashboard = DashboardPage(page)

    # Perform login
    login.login(username, password)
    logger.info("Login action performed")

    # Validation
    assert dashboard.is_loaded()
    logger.info("Dashboard validation successful")

    print("Login successful")
