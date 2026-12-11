from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.pim_page import PIMPage
from config import ORANGEHRM_USERNAME,ORANGEHRM_PASSWORD



def test_add_employee(orangehrm_page):

	#login
	login_page = LoginPage(orangehrm_page)
	login_page.login(ORANGEHRM_USERNAME,ORANGEHRM_PASSWORD)

	# navigate to pim
	pim_page = PIMPage(orangehrm_page)

	pim_page.click_pim()
	pim_page.verify_pim_page()

	#open add employee
	pim_page.click_add_employee()
	pim_page.verify_add_employee_page()

	#Enter employee details
	pim_page.enter_employee_details(
		"vin",
		"bond",
		"kumar"
		)
	pim_page.save_employee()

	#verify perspnal details
	expect(
		orangehrm_page.get_by_role(
			"heading",name="Personal Details")
		).to_be_visible(timeout=10000)

#pytest tests/test_pim_add_employee.py -v -s