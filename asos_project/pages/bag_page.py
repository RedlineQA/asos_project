import re


class BagPage:
    def __init__(self, page):
        self.page = page

    def add_to_bag(self):
        self.page.get_by_test_id("men-floor").click()

        self.page.get_by_role("button", name="New in").hover()
        self.page.get_by_role("link", name="View all").first.click()

        product_link = self.page.locator(".productLink_KM4PI")
        product_count = product_link.count()

        for product in range(product_count):
            product_link.nth(product).click()

            if self.page.locator("h2.Owf2X", has_text=re.compile("out of stock.*won't be back", re.I)).is_visible():
                self.page.go_back()
                continue

            if self.page.locator("#variantSelector").is_visible():
                options = self.page.locator("#variantSelector option")

                for size_choice in range(options.count()):
                    text = options.nth(size_choice).inner_text().lower()

                    if "select" in text or "out of stock" in text:
                        continue

                    value = options.nth(size_choice).get_attribute("value")
                    self.page.select_option("#variantSelector", value=value)
                    result = self.page.locator('#pdp-react-critical-app [data-testid="add-button"]').click()
                    if result:
                        return True
                    else:
                        return False
                self.page.go_back()
                continue

            elif self.page.locator('#pdp-react-critical-app [data-testid="add-button"]').is_visible():
                result = self.page.locator('#pdp-react-critical-app [data-testid="add-button"]').click()
                if result:
                    return True
                else:
                    return False
            else:
                self.page.go_back()
        return False

    def verify_added_to_bag(self):
        self.page.get_by_test_id("miniBagIcon").click()

        self.page.wait_for_timeout(2000)

        empty_bag_title = self.page.locator("h1.empty-bag-title")
        if empty_bag_title.is_visible():
            raise Exception("Expected item in bag, but got 'Your bag is empty' message")

        items_in_bag = self.page.locator("ul.bag-items > li")
        count = items_in_bag.count()
        assert count > 0