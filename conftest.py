from playwright.sync_api import sync_playwright
from pathlib import Path
import pytest
from slugify import slugify
import allure


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        page = item.funcargs.get("orangehrm_page")

        if page is not None:

            screenshot_dir = Path("screenshots")
            screenshot_dir.mkdir(exist_ok=True)

            screen_file = screenshot_dir / (
                f"{slugify(item.nodeid)}.png"
            )

            #page.screenshot(
            #    path=str(screen_file),
            #    full_page=True,
            #    timeout=60000,
            #    animations="disabled"
            #)

            # Allure attachment
            #allure.attach.file(
            #    str(screen_file),
            #    name="Failure Screenshot",
            #    attachment_type=allure.attachment_type.PNG
            #)

            # HTML attachment
            #pytest_html = item.config.pluginmanager.getplugin("html")

            #if pytest_html:

            #    extras = getattr(report, "extras", [])

            #    extras.append(
            #        pytest_html.extras.png(str(screen_file))
            #    )

            #    report.extras = extras

@pytest.mark.skip
@pytest.fixture
def orangehrm_page():

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            slow_mo=500
            )
        try:
            page = browser.new_page()

            response = page.goto(
                "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login",
                wait_until="commit",
                timeout=60000
                )
            page.locator("input[name=username]").wait_for(state="visible",timeout=30000)

            print("Username count:",page.locator("input[name='username']").count())
            print("response status:", response.status if response else "No response")
            print("Current URL:", page.url)
            print("Page titile:",page.title())
            print("Page content:", page.locator("body").inner_text()[:1000])

            yield page
            
        finally:

            page.wait_for_timeout(3000)

            browser.close()


@pytest.fixture
def orangehrm_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        page.on("requestfailed", lambda request:
                print("REQUEST FAILED:", request.url, request.failure))

        page.on("pageerror", lambda error:
                print("PAGE ERROR:", error))

        try:
            response = page.goto(
                "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login",
                wait_until="commit",
                timeout=60000
            )

            print("Response:", response.status if response else None)
            page.wait_for_timeout(10000)
            print("URL:", page.url)
            print("Title:", page.title())
            print("Username count:",
                  page.locator("input[name='username']").count())

            yield page

        finally:
            browser.close()