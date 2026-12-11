import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage
from config import ORANGEHRM_USERNAME, ORANGEHRM_PASSWORD

pytestmark = pytest.mark.skip(reason="Login page loading timeout - temporarily skipped")
@pytest.mark.parametrize(
    "username, password, expected",
    [
        (ORANGEHRM_USERNAME, ORANGEHRM_PASSWORD, "Dashboard"),
        ("Admin098", ORANGEHRM_PASSWORD, "Invalid credentials"),
        (ORANGEHRM_USERNAME, "admin12321", "Invalid credentials"),
        ("Admin876", "admin12321", "Invalid credentials"),
        ("", "", "Required"),
        ("", ORANGEHRM_PASSWORD, "Required"),
        (ORANGEHRM_USERNAME, "", "Required"),
    ],
    ids=[
        "Valid Login",
        "Invalid Username",
        "Invalid Password",
        "Invalid Both",
        "Empty Both Fields",
        "Empty Username",
        "Empty Password"
    ]
)


def test_ogin_scenarios(orangehrm_page,username, password, expected):

    login_page = LoginPage(orangehrm_page)
    login_page.login(username,password)

    if expected == "Dashboard":
        expect(
            orangehrm_page.get_by_role("heading", name="Dashboard")
            ).to_be_visible()
    else:
        expect(
            orangehrm_page.get_by_text(expected).first
            ).to_be_visible()

#pytest tests/test_login.py -v -s




