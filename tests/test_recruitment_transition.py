import pytest

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.recruitment_page import RecruitmentPage
from config.config import BASE_URL
from utils.data_reader import read_json


@pytest.mark.order(7)
def test_recruitment_status_transition(page):

    # Read login data
    user_data = read_json("testdata/users.json")

    username = user_data["admin"]["username"]
    password = user_data["admin"]["password"]

    # Read candidate data
    candidate_data = read_json("testdata/recruitment_data.json")

    first_name = candidate_data["candidate"]["first_name"]

    last_name = candidate_data["candidate"]["last_name"]

    email = candidate_data["candidate"]["email"]

    # Open application
    page.goto(BASE_URL, wait_until="domcontentloaded")

    # Page objects
    login = LoginPage(page)

    dashboard = DashboardPage(page)

    recruitment = RecruitmentPage(page)

    # Login
    login.login(username, password)

    # Dashboard validation
    assert dashboard.is_loaded()

    # Open Recruitment module
    recruitment.open_recruitment()

    # Add candidate
    recruitment.add_candidate(first_name, last_name, email)

    # Shortlist candidate
    recruitment.shortlist_candidate()

    # Validation
    assert "changeCandidateVacancyStatus" in page.url

    print("Recruitment status transition successful")
