def test_add_to_bag(setup_asos):
    page, bag_page, _, _, _ = setup_asos
    bag_page.add_to_bag()

    bag_page.verify_added_to_bag()