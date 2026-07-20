from app.login_page import LoginPage


def test_valid_login(page):
    login=LoginPage(page)

    login.open()   #1st method
    login.login("tomsmith","SuperSecretPassword!")  #2nd method
    assert "You logged into a secure area!" in login.get_msg()


def test_invalid_login(page):
    login=LoginPage(page)

    login.open()
    login.login("tomsmith123","SuperSecret123Password!")
    assert "Your username is invalid!" in login.get_msg()


