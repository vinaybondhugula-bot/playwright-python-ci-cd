from pages.login_page import LoginPage
from pages.dashboard_page import Dashboard
from config import ORANGEHRM_USERNAME,ORANGEHRM_PASSWORD
import pytest


def test_dashboard_page(orangehrm_page):

    leave_type = "CAN - Vacation"
    date = "2026-01-12 to 2026-02-12"
    status = "Pending Approval"

    # Login
    login_page = LoginPage(orangehrm_page)
    login_page.login(ORANGEHRM_USERNAME,ORANGEHRM_PASSWORD)

    # Dashboard
    dashboard = Dashboard(orangehrm_page)
    dashboard.verify_dashboard_heading()

    # Assign Leave
    dashboard.click_assign_leave()
    dashboard.verify_leave_page_heading()
    dashboard.verify_table_heading_assign()
    employee_name = dashboard.update_employe_name_and_select()

    #dashboard.select_leave_type()
    #dashboard.select_from_and_to_date()

    #dashboard.select_from_date()# already commented
    
    if not dashboard.click_assign_button():
        print("Test completed: Insufficient balance handled.")
        return
    dashboard.confirmation_assignment()

    # Leave List
    dashboard.leave_list_click()
    orangehrm_page.wait_for_load_state("domcontentloaded")

    print("\n========== LEAVE LIST DEBUG ==========")
    print("Current URL:", orangehrm_page.url)
    print("Page title:", orangehrm_page.title())
    print("Page content:")
    print(orangehrm_page.locator("body").inner_text())

    print("\n========== PAGE HTML ==========")
    print(orangehrm_page.locator("body").inner_html())
    dashboard.verify_leave_record(
        employee_name, leave_type, date, status
    )


#pytest tests/test_dashboard.py -v -s
