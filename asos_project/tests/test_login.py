import pytest

from asos_project.globals import *


def test_login_existing_user(setup_asos):
    page, _, login_page, _, _ = setup_asos

    login_page.login_user_email(VALID_USER_EMAIL_SUCCESS_LOGIN)

    page.wait_for_timeout(2000)

    enter_email_message = page.locator("text=Enter your email to sign in or join for")
    if enter_email_message.is_visible():
        pytest.skip("Skipping test due to website's automation security")

    login_page.login_user_password(VALID_USER_PASSWORD_SUCCESS_LOGIN)

    login_page.verify_login_success()

def test_login_invalid_email_format(setup_asos):
    page, _, login_page, _, _ = setup_asos

    login_page.login_user_email(INVALID_USER_EMAIL_FORMAT)

    login_page.verify_login_invalid_email_format()

def test_login_unregistered_email(setup_asos):
    page, _, login_page, _, _ = setup_asos

    login_page.login_user_email(UNREGISTERED_EMAIL)

    page.wait_for_timeout(2000)

    enter_email_message = page.locator("text=Enter your email to sign in or join for")
    if enter_email_message.is_visible():
        pytest.skip("Skipping test due to website's automation security")

    login_page.verify_login_unregistered_email()

def test_login_wrong_password(setup_asos):
    page, _, login_page, _, _ = setup_asos

    login_page.login_user_email(VALID_USER_EMAIL_WRONG_PASSWORD)

    page.wait_for_timeout(2000)

    enter_email_message = page.locator("text=Enter your email to sign in or join for")
    if enter_email_message.is_visible():
        pytest.skip("Skipping test due to website's automation security")

    lock_message = page.locator("text=This account is locked")
    if lock_message.is_visible():
        pytest.skip("Account temporarily locked (30 minutes) – skipping invalid password test.")

    login_page.login_user_password(WRONG_PASSWORD)

    login_page.verify_login_wrong_password()