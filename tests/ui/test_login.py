from pages.login_page import LoginPage

def test_login_success(driver):

    login_page = LoginPage(driver)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    assert "inventory" in driver.current_url


def test_login_invalid(driver):

    login_page = LoginPage(driver)

    login_page.open()
    login_page.login("locked_user", "wrong_password")

    assert "Epic sadface" in login_page.get_error_message()