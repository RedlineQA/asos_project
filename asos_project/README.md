# ASOS UI Test Automation (Python + Playwright)

This project is a Python + Playwright UI test automation suite for core ASOS user flows.

---

## Project Goals

Cover core ASOS flows with stable tests:
- Login: negative scenarios only (malformed email, unregistered email, wrong password). Live positive login is excluded by default.
- Preferences: set country to Israel and attempt currency change to USD; document and mark the current currency-persistence issue as xfail; verify product price currency.
- Add to bag: add an item and verify cart state/counter.
- Saved items: save an item, remove it, and verify the empty state.

---

## Tools & Technologies

- Python
- Playwright (`pytest-playwright`)
- Pytest
- Page Object Model structure

---

## Login Test Notes

The following login scenarios are covered:
- Login with valid existing user
- Login attempt with invalid email format
- Login attempt with unregistered email
- Login attempt with incorrect password

### Known Issue with the login:

Due to ASOS's bot protection mechanisms, login attempts may occasionally fail even with correct credentials.
This is likely caused by server-side anti-automation measures, including:
- Bot detection
- Rate limiting
- Temporary blocking

### Important Note on User Blocking:

If login consistently fails for a specific account, even after multiple retries and across devices or networks, the user account itself may have been flagged and temporarily blocked by ASOS.
This can happen after repeated login attempts or fast, bot-like behavior.

### Recommendation:

- If login fails without clear reason, wait a few minutes and try again.
- Avoid repeated login attempts in short periods.
- Add small delays between actions (e.g. ```await page.wait_for_timeout(1000)```).
- If an account gets blocked, create a new test user and continue testing with that.

---

## Country & Currency Preferences Test

This test ensures that updating the user's **country** and **currency** preferences works correctly and is reflected in both:

- The **selected values in the preferences modal**
- The **pricing of actual listed products**


### Test Flow:

1. Change Country to Israel in the Preferences modal using select_option("#country", value="IL").
   - This step is required, as currency selection is only available for Israel
2. Reopen the Preferences modal and verify the selected country is Israel.
3. Change Country to Israel again (prerequisite for currency change), then change Currency using select_option("#currency", value="2").
4. Reopen the Preferences modal and verify both selections: Israel for country and $ USD for currency.
5. Navigate to the product list (Men → New in → View all).
6. Extract the first product’s price text.
7. Assert that the currency symbol is $ or USD.


### Note: Currency Selector is Region-Specific

The currency dropdown is **only available when the selected country is set to Israel**.  
In all other regions (e.g. US, UK, EU), the currency is fixed and the dropdown is disabled.  
As a result, the test explicitly sets the country to **Israel** before attempting to change the currency.


### Known Issue with the Currency Dropdown

Despite selecting USD via code and confirming that the correct option is visually marked as `selected`, the preference often **reverts back to ILS (₪)**.


### Conclusion:

This is assumed to be a bug in the website’s behavior or intentional server-side validation.
The test includes assertions and will log a warning if the change doesn’t persist.
Failures in this area are considered known and documented.

---

## Bag Add Test (Product to Cart)

This test attempts to **navigate the site, select a product, choose a size**, and **add it to the shopping bag**.

### Test Flow:

1. Navigate to **Men → New In → View All**
2. Iterate through the product list  
3. For each product:
   - Skip products marked as `Out of stock`
   - If available:
     - Select the **first valid size**
     - Click the **"Add to Bag"** button
4. Open the bag via the mini icon
5. Assert that at least one item appears in the cart

### Known Issues

Adding items to the bag may fail even when everything seems correct:

- Product *appears available* but triggers a hidden server-side validation
- Site may return a `200 OK` response without actually adding the item
- `bag-error-message` may appear with no explanation
- Anti-bot mechanisms may silently interfere with the request

### Conclusion

The test simulates a full add-to-bag flow and logs failures clearly.  
However, **failure does not always mean test bug** — sometimes it's site logic or protection.

If the bag still shows empty, the test raises:
```
Expected item in bag, but got 'Your bag is empty' message
```

---

## Saved Items Test

This test validates the ability to **save a product for later** and optionally **remove it** from the Saved Items list.

### Test Flow:

1. Navigate to **Men → New In → View All**
2. Click on the **first product**
3. Add the product to **Saved Items**
4. Open the **Saved Items** page
5. Assert that the product is **visible** in the list
6. Remove the product from Saved Items
7. Assert that the list now displays **"You have no Saved Items"**

Simple and fast test, minimal risk of flakiness compared to login/cart flows

### Conclusion

This test verifies both adding and removing Saved Items with clear feedback.  
It can serve as a **quick sanity check** for user wishlist functionality.

---

## Additional Notes

This project will be expanded in the future to include further automation scenarios such as:

- Product search

- Product sorting

- Checkout flow

---

## Authors

Made by:

Yuri Kirsanov

🔗 [LinkedIn](https://www.linkedin.com/in/yuri-kirsanov/)  
🐙 [GitHub](https://github.com/RedlineQA)

And
Lia Prokopiev

🔗 [LinkedIn](https://www.linkedin.com/in/lia-p-0abb89136/)  
🐙 [GitHub](https://github.com/LiaProkopiev)