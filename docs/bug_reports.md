# Bug Reports

## BUG-01: Contact form accepts completely empty fields and shows success alert

**Environment:** [https://www.demoblaze.com/](https://www.demoblaze.com/), Chromium (Playwright), Desktop `1280×720`

**Severity / Priority:** Medium / High

**Linked Test:** `tests/test_contact.py::test_tc11_submit_contact_with_empty_fields_candidate_bug`

**Steps to Reproduce:**

1. Open [https://www.demoblaze.com/](https://www.demoblaze.com/).
2. Click **Contact** in the top navigation bar to open `#exampleModal`.
3. Leave Contact Email, Contact Name, and Message blank.
4. Click **Send message**.

**Expected Result:** Submission is blocked and a validation message prompts the user to fill in required fields. No success confirmation should appear.

**Actual Result:** The form submits with empty values and triggers a native browser alert reading: `Thanks for the message!!`.

**Evidence:** `AssertionError: BUG (TC-11): Empty Contact form succeeded with alert: 'Thanks for the message!!'`

![BUG-01 Screenshot](BUG-01.jpeg)

---

## BUG-02: Contact modal retains draft input after closing and reopening

**Environment:** [https://www.demoblaze.com/](https://www.demoblaze.com/), Chromium (Playwright), Desktop `1280×720`

**Severity / Priority:** Low–Medium / Medium

**Linked Test:** `tests/test_contact.py::test_tc12_close_contact_modal_discards_or_retains_draft`

**Steps to Reproduce:**

1. Click **Contact** in the navbar.
2. Enter `draft@example.com` in Email, `Draft User` in Name, and `Temporary message` in Message.
3. Click **Close** to dismiss the modal.
4. Click **Contact** again to reopen `#exampleModal`.

**Expected Result:** Closing the modal without sending resets the form fields to empty, or explicitly warns the user that the draft will be discarded.

**Actual Result:** Previously entered values remain populated (`email='draft@example.com'`, `msg='Temporary message'`).

**Evidence:** `AssertionError: BUG/UX (TC-12): Draft persisted after close: email='draft@example.com', msg='Temporary message'`

![BUG-02 Screenshot](BUG-02.jpeg)

---

## BUG-03: Navbar Sign up link clips past right edge on 320×568 mobile viewport

**Environment:** [https://www.demoblaze.com/](https://www.demoblaze.com/), Chromium (Playwright), Mobile `320×568`

**Severity / Priority:** Medium / Medium

**Linked Test:** `tests/test_navbar_mobile.py::test_tc15_no_nav_clipping_overlap_or_horizontal_overflow[page0]`

**Steps to Reproduce:**

1. Open [https://www.demoblaze.com/](https://www.demoblaze.com/) at viewport `320×568`.
2. Expand or inspect the navbar (`#navbarExample`).
3. Measure the bounding boxes of the top-level navigation links.

**Expected Result:** All navbar links fit completely inside the `320px` viewport width (`x + width <= 321`).

**Actual Result:** The **Sign up** link extends past the right edge of the viewport (`x=292.32`, `width=46.23`, right edge approximately `338.55px`, which exceeds `320px`).

**Evidence:** `AssertionError: Sign up clipped on right at {'width': 320, 'height': 568}: {'x': 292.32269287109375, 'y': 65.97272491455078, 'width': 46.227294921875, 'height': 63.95453643798828}`

![BUG-03 Screenshot](BUG-03.jpeg)

---

## BUG-04: Checkout succeeds with an empty cart

**Environment:** [https://www.demoblaze.com/cart.html](https://www.demoblaze.com/cart.html), Chromium (Playwright), Desktop `1280×720`

**Severity / Priority:** High / High

**Linked Test:** `tests/test_checkout_and_persistence.py::test_tc19_place_order_with_empty_cart_candidate_bug`

**Steps to Reproduce:**

1. Open `/cart.html` with 0 rows in `#tbodyid`.
2. Click **Place Order**.
3. Enter Name (`Fab QA`) and Card (`4111222233334444`).
4. Click **Purchase**.

**Expected Result:** Ordering is blocked when the cart is empty.

**Actual Result:** SweetAlert displays `Thank you for your purchase!`.

**Evidence:** `AssertionError: BUG: Checkout succeeded with empty cart! Confirmation: 'Thank you for your purchase!'`

![BUG-04 Screenshot](BUG-04.jpeg)

---

## BUG-05: Checkout accepts non-numeric credit card input

**Environment:** [https://www.demoblaze.com/cart.html](https://www.demoblaze.com/cart.html), Chromium (Playwright), Desktop `1280×720`

**Severity / Priority:** High / High

**Linked Test:** `tests/test_checkout_and_persistence.py::test_tc20_place_order_with_non_numeric_card_candidate_bug`

**Steps to Reproduce:**

1. Add a product to the cart and navigate to `/cart.html`.
2. Open **Place Order**.
3. Enter Name (`Fab QA`) and Card (`not-a-card-number`).
4. Click **Purchase**.

**Expected Result:** Client-side or server-side validation rejects non-numeric card data.

**Actual Result:** The order completes with `Thank you for your purchase!`.

**Evidence:** `AssertionError: BUG: Checkout accepted non-numeric card! Confirmation: 'Thank you for your purchase!'`

![BUG-05 Screenshot](BUG-05.jpeg)

---

## BUG-06: Login modal retains draft username/password after closing

**Environment:** [https://www.demoblaze.com/](https://www.demoblaze.com/), Chromium (Playwright), Desktop `1280×720`

**Severity / Priority:** Low–Medium / Medium

**Linked Test:** `tests/test_checkout_and_persistence.py::test_tc21_login_modal_retains_draft_after_close_candidate_bug`

**Steps to Reproduce:**

1. Open **Log in** (`#logInModal`).
2. Fill in username `draft_login_user` and password `DraftPass123`.
3. Click **Close**.
4. Reopen **Log in**.

**Expected Result:** Input fields reset to empty when the modal is closed and reopened.

**Actual Result:** `#loginusername` retains `'draft_login_user'`.

**Evidence:** `AssertionError: BUG: Login username persisted after close: 'draft_login_user'`

![BUG-07 Screenshot](BUG-06.jpeg)

---

## BUG-07: Place Order modal retains draft buyer/card inputs after closing

**Environment:** [https://www.demoblaze.com/cart.html](https://www.demoblaze.com/cart.html), Chromium (Playwright), Desktop `1280×720`

**Severity / Priority:** Low–Medium / Medium

**Linked Test:** `tests/test_checkout_and_persistence.py::test_tc22_order_modal_retains_draft_after_close_candidate_bug`

**Steps to Reproduce:**

1. Open **Place Order** (`#orderModal`) on `/cart.html`.
2. Enter `Draft Buyer` in Name and `9999888877776666` in Card.
3. Click **Close**.
4. Reopen **Place Order**.

**Expected Result:** Modal inputs reset when dismissed without purchasing.

**Actual Result:** `name='Draft Buyer'` and `card='9999888877776666'` persist.

**Evidence:** `AssertionError: BUG: Order modal draft persisted: name='Draft Buyer', card='9999888877776666'`

![BUG-07 Screenshot](BUG-07.jpeg)