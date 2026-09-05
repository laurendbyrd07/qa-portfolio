# Sample Defect Reports — Jira Format

**Author:** Lauren Byrd
**Purpose:** Demonstrate defect reporting standards — severity/priority discipline, clear reproduction steps, and effective communication to developers.

---

## BUG-001 — Checkout total does not reflect discounted price

| Field | Detail |
|-------|--------|
| **Severity** | Critical |
| **Priority** | P1 |
| **Environment** | Chrome 126 / macOS 14 / Staging v2.4.1 |
| **Reported by** | Lauren Byrd (QA) |

**Steps to Reproduce:**
1. Add an item with a 20% promo discount to the cart
2. Proceed to checkout
3. Review the order total on the payment page

**Expected Result:** Order total reflects the discounted price (e.g., $80.00 for a $100.00 item with 20% off).

**Actual Result:** Total shows the full, undiscounted price ($100.00). The discount appears in the cart but is dropped at the payment step.

**Impact:** Customers are overcharged at checkout; blocks the release. Payment calculation API drops the `discount_amount` field between the cart and payment services.

---

## BUG-002 — Login error message reveals whether email exists

| Field | Detail |
|-------|--------|
| **Severity** | High |
| **Priority** | P2 |
| **Environment** | Safari 17 / iOS 17.5 / Staging v2.4.1 |

**Steps to Reproduce:**
1. Navigate to the login page
2. Enter a **registered** email with a wrong password
3. Observe the error message
4. Repeat with an **unregistered** email

**Expected Result:** Same generic message ("Invalid email or password") in both cases.

**Actual Result:** Registered emails show "Invalid password"; unregistered emails show "No account found" — enabling user-enumeration.

**Impact:** Security/privacy concern; an attacker can confirm which emails are registered.

---

## BUG-003 — Search results page loses filter on pagination

| Field | Detail |
|-------|--------|
| **Severity** | Medium |
| **Priority** | P3 |
| **Environment** | Firefox 127 / Windows 11 / Staging v2.4.1 |

**Steps to Reproduce:**
1. Search for products and apply the "In stock" filter
2. Navigate to page 2 of results

**Expected Result:** Filter persists; page 2 shows only in-stock items.

**Actual Result:** Filter is cleared; page 2 shows all items, including out-of-stock ones.

**Impact:** Users silently lose filtered results, leading to confusion and erroneous "out of stock" complaints. The filter state isn't carried into the pagination URL params.

---

## BUG-004 — API accepts empty POST body; required fields silently omitted

| Field | Detail |
|-------|--------|
| **Severity** | Medium |
| **Priority** | P2 |
| **Environment** | jsonplaceholder demo service (documented live finding) |

**Steps to Reproduce:**
1. `POST /posts` with an empty JSON object `{}`

**Expected Result:** `400 Bad Request` — required field validation (title, body, userId).

**Actual Result:** `201 Created` with a response body containing **only** `{"id": 101}` — the required fields are silently omitted rather than validated or echoed back.

**Impact:** Silent data corruption — a record enters the system with unpopulated required fields, and the caller receives a misleading success response. Reproduced by the automated test `test_post_with_empty_payload_is_accepted_but_omits_required_fields` in `tests/api/test_negative.py`. (Known quirk of the demo service; reported as it would be in a production API.)
