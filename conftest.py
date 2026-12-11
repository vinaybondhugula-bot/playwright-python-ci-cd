from playwright.sync_api import sync_playwright
from pathlib import Path
import pytest
from slugify import slugify
import allure, os
from playwright.sync_api import TimeoutError

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    setattr(item, f"rep_{report.when}", report)

    if report.when == "call" and report.failed:

        page = item.funcargs.get("orangehrm_page")

        if page is not None:

            screenshot_dir = Path("screenshots")
            screenshot_dir.mkdir(exist_ok=True)

            screen_file = screenshot_dir / (
                f"{slugify(item.nodeid)}.png"
            )

            page.screenshot(
                path=str(screen_file),
                full_page=True,
                timeout=60000,
                animations="disabled"
            )

            #Allure attachment
            allure.attach.file(
               str(screen_file),
               name="Failure Screenshot",
               attachment_type=allure.attachment_type.PNG
            )

            # HTML attachment
            #pytest_html = item.config.pluginmanager.getplugin("html")

            #if pytest_html:

            #    extras = getattr(report, "extras", [])

            #    extras.append(
            #        pytest_html.extras.png(str(screen_file))
            #    )

            #    report.extras = extras

#@pytest.mark.skip
@pytest.fixture
def orangehrm_page(request):

    with sync_playwright() as p:
        browser_name = os.getenv("BROWSER", "chromium")
        browser_type = getattr(p, browser_name)

        browser = browser_type.launch(
            headless=True,
            slow_mo=500
        )

        context = browser.new_context(
            record_video_dir="videos"
        )

        trace_dir = Path("traces")
        trace_dir.mkdir(exist_ok=True)

        trace_file = trace_dir / f"{slugify(request.node.nodeid)}.zip"

        context.tracing.start(
            screenshots=True,
            snapshots=True,
            sources=True
        )

        page = context.new_page()


        try:
            page = browser.new_page()

            response = page.goto(
                "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login",
                wait_until="commit",
                timeout=90000
                )
            #page.locator("input[name=username]").wait_for(state="visible",timeout=30000)
            username_filed = page.locator("input[name='username']")
            username_filed.wait_for(state="visible", timeout=90000)

            print("Username count:",page.locator("input[name='username']").count())
            print("response status:", response.status if response else "No response")
            print("Current URL:", page.url)
            print("Page titile:",page.title())
            print("Page content:", page.locator("body").inner_text()[:1000])

            yield page
            
        finally:

            page.wait_for_timeout(3000)

            report = getattr(request.node, "rep_call", None)
            failed = report is not None and report.failed

            if failed:
                context.tracing.stop(path=str(trace_file))
            else:
                context.tracing.stop()

            video = page.video

            context.close()

            if video:
                video_path = Path(video.path())

                if not failed and video_path.exists():
                    video_path.unlink()

            browser.close()
