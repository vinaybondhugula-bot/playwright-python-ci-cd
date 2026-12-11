from pages.admin_page import AdminPage
from pages.login_page import LoginPage
from config import ORANGEHRM_USERNAME,ORANGEHRM_PASSWORD


def test_admin_page(orangehrm_page):

    #Login
    login_page = LoginPage(orangehrm_page)
    login_page.login(ORANGEHRM_USERNAME,ORANGEHRM_PASSWORD)

    #admin
    admin = AdminPage(orangehrm_page)

    admin.verify_admin_icon()
    admin.click_admin()

    # 1. verifying existing user
    admin.verify_normal_user_in_records("johndoe1796402167905")

    # 2. sorting
    admin.open_filter()
    admin.open_sort_options()
    admin.verify_sort_options()
    admin.verify_username_sorted()

    # 3. delete user
    #admin.delete_user_icon("johndoe1796402167905")
    #admin.verify_popup_dialogue()
    #admin.delete_in_popup()
    #admin.delete_no_in_popup()
    
    # 4. Verify successful deletion
    #admin.verify_delete_success_toast_message()

    # 5. Search deleted user
    #admin.search_deleted_user("Admin")

    # 6. Verify no records found
    #admin.verify_nouser_found__toast_message()


#pytest tests/test_admin.py -v -s --headed