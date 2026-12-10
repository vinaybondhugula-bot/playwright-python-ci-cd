from playwright.sync_api import Page
import uuid
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError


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

		#duplicate error message for employee_id
		self.employee_id_error = page.locator(
			".oxd-input-field-error-message"
			).filter(has_text="Employee Id already exists")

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
		# First attempt with the default Employee ID
		self.save_button.click()

		try:
			self.employee_id_error.wait_for(
				state="visible",
				timeout=2000)
			print("Employee ID already exists. Generating a new ID.")

			# Generate a random Employee ID
			random_id = "QA" + uuid.uuid4().hex[:6].upper()

			self.employee_id.fill("")
			self.employee_id.fill(random_id)

			print("New employee id:",random_id)

			self.save_button.click()
		except PlaywrightTimeoutError:
			print("DEfault Employee ID accepted.")








