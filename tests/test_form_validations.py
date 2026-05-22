import pytest
from pages.login_page import LoginPage
from pages.pim_page import PIMPage
from utils.data_reader import read_json
from config.config import BASE_URL


@pytest.mark.order(2)
def test_employee_form_validation(page):

    # Read login data
    data = read_json("testdata/users.json")

    username = data["admin"]["username"]
    password = data["admin"]["password"]

    # Open application
    page.goto(BASE_URL, wait_until="domcontentloaded")

    # Login
    login = LoginPage(page)
    login.login(username, password)

    # Navigate to PIM
    page.click("text=PIM")

    # Open Add Employee form
    pim = PIMPage(page)
    pim.open_add_employee()

    # Click Save without entering data
    page.click("button[type='submit']")

    # Wait for validation message
    page.wait_for_timeout(2000)

    # Verify Required validation
    required_msg = page.locator("//span[text()='Required']").first

    assert required_msg.is_visible()

    print("Required validation displayed successfully")
