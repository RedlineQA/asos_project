import pytest
from playwright.sync_api import sync_playwright

from asos_project.globals import BASE_URL
from asos_project.pages.bag_page import BagPage
from asos_project.pages.login_page import LoginPage
from asos_project.pages.preferences_page import PreferencesPage
from asos_project.pages.saved_items_page import SavedItemsPage


@pytest.fixture()
def setup_asos():
    print("\n### Test start ###")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=500)
        page = browser.new_page()
        page.goto(BASE_URL)

        bag_page = BagPage(page)
        login_page = LoginPage(page)
        preferences_page = PreferencesPage(page)
        saved_items_page = SavedItemsPage(page)

        yield page, bag_page, login_page, preferences_page, saved_items_page

        print("\n### Test end ###")

        page.close()
        browser.close()