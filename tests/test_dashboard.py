from pages.login_page import LoginPage
from pages.dashboard_page import Dashboard
from config import ORANGEHRM_USERNAME,ORANGEHRM_PASSWORD


def test_dashboard_page(orangehrm_page):

    employee_name = "savina dulvin dulvin"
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
    dashboard.update_employe_name_and_select(employee_name)
    dashboard.select_leave_type()
    #dashboard.select_from_date()
    dashboard.select_from_and_to_date()
    dashboard.click_assign_button()
    dashboard.confirmation_assignment()

    # Leave List
    dashboard.leave_list_click()
    dashboard.verify_leave_record(
        employee_name, leave_type, date, status
    )


#pytest tests/test_dashboard.py -v -s
