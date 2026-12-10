from playwright.sync_api import Page

class PIMPage:
	
	def __init__(self,page:Page):
		self.page = page

		#locators
		self.pim_link = page.get_by_role(
			"link", name="PIM", exact=True)
		self.add_button = page.get_by_role(
			"button", name="Add")
		self.pim_heading = page.get_by_role(
			"heading", name="PIM")
		self.add_employee_heading = page.get_by_role(
			"heading", name="Add Employee")

		#locators
		self.first_name = page.locator("input[name='firstName']")
		self.middle_name = page.locator("input[name='middleName']")
		self.last_name = page.locator("input[name='lastName']")

		self.employee_id = page.locator(
			"div.oxd-grid-2 input.oxd-input")

		self.save_button = page.locator("button[type='submit']")

	#Actions 
	def click_pim(self):
		self.pim_link.click()

	def click_add_employee(self):
		self.add_button.click()

	def verify_pim_page(self):
		self.page.wait_for_url(
			"**/pim/viewEmployeeList",
			timeout=30000)
		self.pim_heading.wait_for(state='visible')

	def verify_add_employee_page(self):
		self.add_employee_heading.wait_for(state='visible')

	def enter_employee_details(self,first, middle,last):
		self.first_name.fill(first)
		self.middle_name.fill(middle)
		self.last_name.fill(last)

	def save_employee(self):
		self.save_button.click()







