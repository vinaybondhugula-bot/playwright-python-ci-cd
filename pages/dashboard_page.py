from playwright.sync_api import expect, Page
import string


class Dashboard:
    def __init__(self, page:Page):
        self.page = page

        #locators
        #heading dashboard
        self.dashboard_heading = page.get_by_role("heading", name="Dashboard", exact=True)

        #quick Launch
        self.assign_leave_button = self.page.locator("button[title='Assign Leave']")

        #Leave page
        self.leave_heading = page.get_by_role("heading", name="Leave", exact = True)
        self.table_heading_leave = page.get_by_role("heading", name="Assign Leave", exact=True)

        #fill employe name details
        self.employee_name = page.locator("input[placeholder='Type for hints...']")
        self.list_box = page.locator("div[role='listbox']")
        self.role_option = page.locator("div[role='option']")
        self.insufficient_balance = page.get_by_text("Balance not sufficient", exact=True)

        #select leave type
        self.leave_type = self.page.locator(".oxd-input-group").filter(has_text="Leave Type").locator(".oxd-select-text")

        #select from date
        self.from_date = page.locator(".oxd-date-wrapper input").nth(0)#.locator("input")
        self.to_date = page.locator(".oxd-date-wrapper input").nth(1)#.locator("input")
        #self.today_in_from_date = self.page.locator(".oxd-date-input-link").filter(has_text="Today")

        #click on assign button
        self.assign_button = page.get_by_role("button",name="Assign",exact=True)
        #confirmation popup
        self.confirmation_popup = page.locator("div[role='document']")
        self.ok_button = self.confirmation_popup.get_by_role("button",name="Ok")
        self.cancel_button = self.confirmation_popup.get_by_role("button", name="Cancel")

        #header body
        self.header_body = page.locator(".oxd-topbar-body-nav")
        self.leave_list = self.header_body.get_by_text("Leave List")
        #self.ok_button = page.get_by_role("button", name="Ok")

        #details in leave page
        self.leave_table = page.locator(".oxd-table-body")
        self.leave_record = self.leave_table.locator(".oxd-table-row")

    def verify_dashboard_heading(self):
        expect(self.dashboard_heading).to_be_visible(timeout=15000)

    def click_assign_leave(self):
        self.assign_leave_button.click()

    def verify_leave_page_heading(self):
        expect(self.leave_heading).to_be_visible()
        self.page.wait_for_timeout(1000)

    def verify_table_heading_assign(self):
        expect(self.table_heading_leave).to_be_visible()

    # def update_employe_name_and_select(self,employee_name):
    #   self.page.wait_for_timeout(1000)
        
    #   self.employee_name.fill(employee_name)
        
    #   expect(self.list_box).to_be_visible(timeout=10000)
    #   expect(self.role_option.first).not_to_have_text("Searching....")

    #   usernames = self.role_option.all_inner_texts()
    #   print("available employee:",usernames)

    #   matching_option = self.role_option.filter(has_text=employee_name).first
    #   expect(matching_option).to_be_visible(timeout=20000)
    #   #expect(matching_option).to_have_count(1)

    #   matching_option.click()
        
    #   self.page.wait_for_timeout(2000)

    def select_leave_type(self):
        self.leave_type.click()

        self.page.get_by_role(
            "option", name = "CAN - Vacation").click()
        expect(self.leave_type).to_have_text("CAN - Vacation")
    
    # not executing
    def select_from_date(self):
        self.from_date.click()
        
        expect(self.today_in_from_date).to_be_visible()
        
        self.today_in_from_date.click()
        self.page.wait_for_timeout(2000)

    def o_select_from_and_to_date(self):

        print("Date input count:", self.page.locator(".oxd-date-wrapper input").count())
        #From Date: 2 December 2026
        self.from_date.fill("2026-02-12")

        # To Date: 3 December 2026
        self.to_date.fill("2026-03-12")
        
        expect(self.from_date).to_have_value("2026-02-12")
        expect(self.to_date).to_have_value("2026-03-12")

    def click_assign_button(self):
        expect(self.assign_button).to_be_visible()
        self.assign_button.click()

        expect(self.confirmation_popup).to_be_visible(timeout=15000)
        popup_text = self.confirmation_popup.inner_text()

        if "Employee does not have sufficient leave balance for leave request." in popup_text:
            print("Insufficient balance. Cancelling assignment.")
            self.cancel_button.click()
            return False
        return True

    def confirmation_assignment(self):
        expect(self.confirmation_popup).to_be_visible(timeout=15000)
        expect(self.ok_button).to_be_visible()
        self.ok_button.click()

    def leave_list_click(self):
        #verify details in leave list
        expect(self.leave_list).to_be_visible()
        self.leave_list.click()
        self.page.wait_for_url("**/leave/viewLeaveList**", timeout=20000)

    def verify_leave_record(self,employee,leave_type,date,status):
        #expect(self.leave_table).to_be_visible(timeout=20000)
        self.page.wait_for_load_state("domcontentloaded")
        employee_record = self.leave_record.filter(has_text=employee)

        if employee_record.count() == 0 or not employee_record.is_visible():
            print(f"No leave record found on employee{employee}")
            return
        expect(employee_record).to_be_visible(timeout=15000)

        leave_cells = employee_record.locator(".oxd-table-cell")

        expect(leave_cells.nth(0)).to_contain_text(date)
        expect(leave_cells.nth(1)).to_contain_text(employee)
        expect(leave_cells.nth(2)).to_contain_text(leave_type)
        expect(leave_cells.nth(5)).to_contain_text(status)

        print("leave cells data:",leave_cells.all_inner_texts())
        print("employe record inner text:",employee_record.inner_text())

    def select_from_and_to_date(self):
        self.from_date.click()
        self.from_date.fill("2026-02-12")
        self.from_date.press("Tab")
        self.to_date.click()
        self.to_date.fill("2026-03-12")
        self.to_date.press("Tab")
        
        print("From Date:", self.from_date.input_value())
        print("To Date:", self.to_date.input_value())

    def update_employe_name_and_select(self):

        for letter in string.ascii_lowercase:
            print(f"searching employee with : {letter}")

            self.employee_name.fill(letter)
            self.page.wait_for_timeout(1000)
            expect(self.role_option.first).not_to_have_text("Searching....",timeout=10000)

            usernames = self.role_option.all_inner_texts()

            available_names = [
                name.strip()
                for name in usernames
                if name.strip()
                not in ["Searching....", "No Records Found"]
            ]
            print(f"available_names:{available_names}")

            for name in available_names:
                self.employee_name.fill(name)
                self.page.wait_for_timeout(1000)
                expect(self.role_option.first).not_to_have_text("Searching....",timeout=10000)

                matching_option = self.role_option.filter(has_text=name).first
                
                # if matching_option.count() == 0:
                #     print(f"No records found for: {name}")
                #     continue
                try:
                    expect(matching_option).to_be_visible(timeout=20000)
                    matching_option.click()
                except AssertionError:
                    print(f"No records found for: {name}")
                    continue

                self.page.wait_for_timeout(1000)

                self.select_leave_type()
                self.select_from_and_to_date()

                # if self.insufficient_balance.is_visible():
                #     print(f"Insufficient balance: {name}")

                #     self.page.reload(wait_until="domcontentloaded")
                #     self.page.wait_for_timeout(3000)
                #     continue

                print(f"selected employee: {name}")
                return name
        raise AssertionError(f" No available employees found for letters a-z")





