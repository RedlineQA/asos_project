def test_change_country(setup_asos):
    page, _, _, preferences_page, _ = setup_asos

    preferences_page.change_country()

    preferences_page.verify_country_change()

def test_change_currency_in_preferences(setup_asos):
    page, _, _, preferences_page, _ = setup_asos

    preferences_page.change_currency()

    preferences_page.verify_currency_change_in_preferences()

def test_change_currency_in_products(setup_asos):
    page, _, _, preferences_page, _ = setup_asos

    preferences_page.change_currency()

    preferences_page.verify_currency_change_in_products()