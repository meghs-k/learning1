class LoginPage:
    def __init__(self,page):
        self.page=page

    def open(self):
        self.page.goto("https://the-internet.herokuapp.com/login")

    def login(self,username,password):
        self.page.fill("#username",username)
        self.page.fill("#password",password)
        self.page.get_by_role("button", name="Login").click()

    def get_msg(self):
        return self.page.locator("#flash").text_content()








