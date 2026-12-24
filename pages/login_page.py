from playwright.sync_api import Page, expect

class LoginPage:

    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.username = page.locator("input[name='username']")
        self.password = page.locator("input[name='password']")
        self.login_button = page.locator("button[type='submit']")

    # Actions
    def enter_username(self, username):
        self.username.fill(username)

    def enter_password(self, password):
        self.password.fill(password)

    def click_login(self):
        self.login_button.click(no_wait_after=True)

    # Reusable login method
    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

        self.page.wait_for_url("**/dashboard/index", timeout=30000)
        expect(
            self.page.get_by_role("heading", name="Dashboard", exact=True)
        ).to_be_visible()
        # print("URL after login:", self.page.url)
        # print("Page title:", self.page.title())
        # print("Page content:", self.page.locator("body").inner_text()[:1000])

#login_page = LoginPage(page)
#login_page.login("Admin","admin123")

#this way we can get data fromt he class and reuse the
#login and directly start from login .