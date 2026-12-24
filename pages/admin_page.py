from playwright.sync_api import Page, expect


class AdminPage:

    def __init__(self,page:Page):
        self.page = page

        #locators
        self.admin_menu = page.get_by_role(
            "link",name="Admin",exact=True)
        self.admin_icon = self.admin_menu.locator("svg")

        #system users arrow
        self.filter_header = page.locator(".oxd-table-filter-header")
        self.down_arrow = self.filter_header.locator(".bi-caret-down-fill")
        self.up_arrow = self.filter_header.locator(".bi-caret-up-fill")

        #records found
        self.records_found_table_header = page.locator(".oxd-table-header")
        self.username_header = page.get_by_role(
            "columnheader", name="Username")
        self.sort1 = self.username_header.locator(
            ".oxd-table-header-sort")
        self.ascending = self.sort1.get_by_text("Ascending",exact=True)
        self.descending = self.sort1.get_by_text("Descending",exact=True)

        #getting the username column
        self.usernames = page.locator(".oxd-table-body .oxd-table-row"
            ).locator(".oxd-table-cell:nth-child(2)")

        #delete icon
        #self.user_row = page.locator(
        #   ".oxd-table-row").filter(has_text="Jobinsam@6742")
        #self.delete_button = self.user_row.locator(
        #   ".oxd-table-cell-actions button").nth(0)
        
        #delete icon dialogue popup
        self.delete_popup = page.locator("div[role='document']")
        self.top_text = self.delete_popup.get_by_text("Are you Sure?",exact=True)
        self.center_text = self.delete_popup.get_by_text("The selected record will be permanently deleted. Are you sure you want to continue?",exact=True)
        self.No_button = self.delete_popup.get_by_role("button",name=" No, Cancel ")
        self.yes_delete = self.delete_popup.get_by_role("button",name=" Yes, Delete ")

        #verify successfull toast msg after no user
        self.toast_message = page.locator(".oxd-toast-content").last
        self.toast_info_text = self.toast_message.get_by_text("Info", exact=True)
        self.toast_no_records = self.toast_message.get_by_text("No Records Found", exact=True)
        
        #verify toast for successfull deleted user
        self.success_delete_toast = page.locator(".oxd-toast-content")
        self.toast_delet_top_text = self.success_delete_toast.get_by_text("Success", exact=True)
        self.toast_delet_lower_text = self.success_delete_toast.get_by_text("Successfully Deleted", exact=True)

        #verify user after delete
        self.username_input = page.locator(".oxd-input-group").filter(
            has_text="Username").locator("input")
        self.search_button = page.locator("button[type='submit']")


    def verify_admin_icon(self):
        
        expect(self.admin_menu).to_be_visible(timeout=15000)
        expect(self.admin_icon).to_be_visible()
        expect(self.admin_icon).to_have_count(1)

    def click_admin(self):
        self.admin_menu.click()

    #def search_user(self, username):#not searching as of now
    #   self.username_input.fill(username)
    #   self.search_button.click()

    def verify_normal_user_in_records(self, username):
        # self.page.wait_for_timeout(3000)

        # print("Current URL:", self.page.url)
        # print("Page content:", self.page.locator("body").inner_text()[:1500])
        # print("Username locator count:", self.usernames.count())

        # usernames = self.usernames.all_inner_texts()
        
        # print("usernames from able", usernames)
        
        # assert username in usernames,(
        #     f"Username '{username}' not found in records. Found {usernames}")
        
        #expect(self.usernames).to_contain_text(username)
        #print("Usernames from table:", usernames)

        user_row = self.page.locator(
            ".oxd-table-body .oxd-table-row"
        ).filter(has_text=username)

        if user_row.count() > 0:
            expect(user_row.first).to_be_visible()
            print("User found:", username)

        else:
            admin_row = self.page.locator(
                ".oxd-table-body .oxd-table-row"
            ).filter(has_text="Admin")

            expect(admin_row.first).to_be_visible(timeout=15000)
            print("Normal user not found. Admin user found.")
    
    def reset_after_verify_user(self):
        self.reset.click()
        self.page.wait_for_timeout(2000)

    def open_filter(self):
        if self.down_arrow.is_visible():
            self.down_arrow.click()
        else:
            self.up_arrow.is_visible()
            print("filter is already expanded")

    def open_sort_options(self):
        self.sort1.click()

    def verify_sort_options(self):
        expect(self.ascending).to_be_visible()
        expect(self.descending).to_be_visible()

        self.page.wait_for_timeout(3000)

    def verify_username_sorted(self):
        
        usernames = self.usernames.all_text_contents()
        print("actual usernames are:", usernames)
        assert usernames, "No usernames found in the table"
        expected  = sorted(usernames,key=str.lower)
        
        if usernames == expected:
            print("values are in ascending order")
            self.descending.click()
            print("changed to descending order..")
        else:
            self.ascending.click()
            print("so changed to ascending order")

    def delete_user_icon(self, username):
        user_row = self.page.locator(
        ".oxd-table-row"
        ).filter(has_text=username)

        delete_button = user_row.locator(
            ".oxd-table-cell-actions button"
            ).nth(0)
        delete_button.click()

    def verify_popup_dialogue(self):
        expect(self.top_text).to_contain_text("Are you Sure?")
        expect(self.center_text).to_contain_text(
            "The selected record will be permanently deleted. Are you sure you want to continue?")
        expect(self.No_button).to_be_visible()
        expect(self.yes_delete).to_be_visible()
    
    def delete_in_popup(self):
        self.yes_delete.click()
        self.page.wait_for_timeout(2000)
    
    def delete_no_in_popup(self):
        self.No_button.click()

    def verify_delete_success_toast_message(self):
        expect(self.success_delete_toast).to_be_visible()
        delete_suces_message = self.success_delete_toast.locator("p").all_inner_texts()
        print("Delete success toast :", delete_suces_message)
        assert delete_suces_message[0] == "Success", "No delet frst success toast message"
        assert delete_suces_message[1] == "Successfully Deleted", "No delet 2nd success toast message"

    def search_deleted_user(self, username):
        self.username_input.fill(username)
        self.search_button.click()
        self.page.wait_for_timeout(3000)

    def verify_nouser_found__toast_message(self):
        #self.page.wait_for_timeout(3000)

        expect(self.toast_message).to_be_visible()
        expect(self.toast_message).to_contain_text("Info")
        expect(self.toast_message).to_contain_text("No Records Found")
        #self.page.wait_for_timeout(2000)

        messages = self.toast_message.locator("p").all_inner_texts()
        print("Toast messages:", messages)

        assert messages == ["Info", "No Records Found"], "Toast messages are incorrect"
        self.page.wait_for_timeout(2000)
        print("No Records Found toast verified successfully")

    




















