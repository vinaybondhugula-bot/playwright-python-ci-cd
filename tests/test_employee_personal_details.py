from pages.login_page import LoginPage
from pages.pim_page import PIMPage
from pages.add_employe_personal import PersonalDetailsPage
from pathlib import Path
from config import ORANGEHRM_USERNAME,ORANGEHRM_PASSWORD


def test_employee_personal_details(orangehrm_page):

    #Login
    login_page = LoginPage(orangehrm_page)
    login_page.login(ORANGEHRM_USERNAME,ORANGEHRM_PASSWORD)
    print("Login successful")

    # Navigate to PIM
    print("Navigating to PIM")
    pim_page = PIMPage(orangehrm_page)
    pim_page.click_pim()
    pim_page.verify_pim_page()

    # Add Employee
    print("Opening Add Employee")
    pim_page.click_add_employee()
    pim_page.verify_add_employee_page()

    pim_page.enter_employee_details(
        "Vincy",
        "Bond",
        "Kumar"
    )

    print("Saving employee")
    pim_page.save_employee()
    #print("Checking personal details page")
    #pim_page.verify_personal_details_page()

    #personal details
    print("Starting personal details")
    personal_page = PersonalDetailsPage(orangehrm_page)
    #personal_page.verify_personal_details_page()

    personal_page.select_nationality("Indian")
    personal_page.verify_nationality("Indian")

    personal_page.select_marital_status("Other")
    personal_page.verify_marital_status("Other")

    #personal_page.select_gender("Female")
    #personal_page.verify_gender("Female")
    personal_page.select_gender("Female")
    personal_page.verify_gender("Female")

    personal_page.enter_expiry_date("2026-21-12")
    personal_page.verify_expiry_date("2026-21-12")

    file_path = Path(__file__).resolve().parents[1] / "test_data" / "Git_hub_picture.png"
    personal_page.upload_attachment(str(file_path))
    personal_page.verify_attachment_upload(
        "Git_hub_picture.png"
        )

#pytest tests/test_employee_personal_details.py -v -s








