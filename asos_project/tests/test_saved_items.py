def test_saved_items(setup_asos):
    page, _, _, _, saved_items_page = setup_asos

    saved_items_page.add_to_saved_items()

    saved_items_page.verify_add_to_saved_items()

def test_remove_from_saved_item(setup_asos):
    page, _, _, _, saved_items_page = setup_asos

    saved_items_page.remove_from_saved_items()

    saved_items_page.verify_remove_from_saved_items()