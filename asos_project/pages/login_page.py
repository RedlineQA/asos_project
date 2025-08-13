class LoginPage:
    def __init__(self, page):
        self.page = page

    def login_user_email(self, user_email):
        self.page.locator("#myAccountDropdown").hover()
        self.page.locator("text=Sign In").click()

        self.page.locator("#email").fill(user_email)

        self.page.get_by_role("button", name="Continue").click()

    def login_user_password(self, user_password):
        self.page.locator("#password").fill(user_password)

        self.page.get_by_role("button", name="Sign in").click()

    def verify_login_success(self):
        self.page.locator("#myAccountDropdown").hover()
        sign_out_button = self.page.locator("text=Sign out")

        assert sign_out_button.is_visible()

    def verify_login_invalid_email_format(self):
        self.page.get_by_role("button", name="Continue").click()

        error_locator = self.page.locator("text=Oops! Please type in your correct email address")

        assert error_locator.is_visible()

    def verify_login_unregistered_email(self):
        join_button = self.page.get_by_role("button", name="Join ASOS")

        assert join_button.is_visible()

    def verify_login_wrong_password(self):
        error_locator = self.page.locator("text=email or password were incorrect")

        assert error_locator.is_visible()