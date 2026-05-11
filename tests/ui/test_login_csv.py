import pandas as pd
import pytest

from pages.login_page import LoginPage

data = pd.read_csv("data/users.csv").values.tolist()

@pytest.mark.parametrize("username,password", data)
def test_login_csv(driver, username, password):

    login = LoginPage(driver)

    login.open()
    login.login(username, password)

    assert driver.current_url