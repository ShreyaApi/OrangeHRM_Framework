import pytest
import os
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def browser():

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False, slow_mo=1500, args=["--start-maximized"]
        )

        yield browser

        browser.close()


@pytest.fixture(scope="function")
def page(browser, request):

    context = browser.new_context(no_viewport=True, record_video_dir="videos/")

    page = context.new_page()

    page.set_default_timeout(60000)

    yield page

    # Screenshot on failure
    if request.node.rep_call.failed:

        page.screenshot(path=f"screenshots/{request.node.name}.png")

    # Store video path before closing
    video_path = page.video.path()

    context.close()

    # Delete video if passed
    if request.node.rep_call.passed:

        if os.path.exists(video_path):
            os.remove(video_path)

        print("\nPassed video deleted")

    else:

        print("\nFailed video kept")


# Pytest hook
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield

    rep = outcome.get_result()

    setattr(item, "rep_" + rep.when, rep)
