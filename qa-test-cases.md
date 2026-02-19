# Manual Test Cases — Web Application Login Flow

**Project:** Sample Web App
**Tester:** Lauren Byrd
**Tool:** TestRail / Jira
**Last Updated:** 2025

---

## Test Suite: User Authentication

---

### TC-001 — Valid Login with Correct Credentials

| Field | Detail |
|-------|--------|
| **Test Case ID** | TC-001 |
| **Module** | Authentication |
| **Priority** | High |
| **Type** | Functional |

**Preconditions:** User has a registered account. App is accessible.

**Steps:**
1. Navigate to the login page
2. Enter a valid registered email address
3. Enter the correct password
4. Click the "Sign In" button

**Expected Result:** User is redirected to the dashboard. Welcome message displays the user's name.

**Status:** Pass ✅

---

### TC-002 — Login with Incorrect Password

| Field | Detail |
|-------|--------|
| **Test Case ID** | TC-002 |
| **Module** | Authentication |
| **Priority** | High |
| **Type** | Negative / Functional |

**Preconditions:** User has a registered account.

**Steps:**
1. Navigate to the login page
2. Enter a valid registered email address
3. Enter an incorrect password
4. Click "Sign In"

**Expected Result:** Error message displayed: "Invalid email or password." User remains on login page. No account lockout on first attempt.

**Status:** Pass ✅

---

### TC-003 — Login with Empty Fields

| Field | Detail |
|-------|--------|
| **Test Case ID** | TC-003 |
| **Module** | Authentication |
| **Priority** | Medium |
| **Type** | Negative / UI Validation |

**Steps:**
1. Navigate to login page
2. Leave email and password fields empty
3. Click "Sign In"

**Expected Result:** Inline validation messages appear on both fields: "This field is required." Sign In button does not submit.

**Status:** Pass ✅

---

### TC-004 — Password Field Masking

| Field | Detail |
|-------|--------|
| **Test Case ID** | TC-004 |
| **Module** | Authentication |
| **Priority** | Medium |
| **Type** | UI / Security |

**Steps:**
1. Navigate to login page
2. Click into the password field
3. Type any characters

**Expected Result:** Characters display as dots or asterisks. Toggle show/hide works correctly if present.

**Status:** Pass ✅

---

### TC-005 — Forgot Password Flow

| Field | Detail |
|-------|--------|
| **Test Case ID** | TC-005 |
| **Module** | Authentication |
| **Priority** | High |
| **Type** | Functional |

**Steps:**
1. Click "Forgot Password" on login page
2. Enter registered email address
3. Submit the form
4. Check email for reset link
5. Click link and set new password

**Expected Result:** Reset email received within 2 minutes. Link is functional and expires after use. New password login succeeds.

**Status:** Pass ✅

---

### TC-006 — Cross-Browser Login Validation

| Field | Detail |
|-------|--------|
| **Test Case ID** | TC-006 |
| **Module** | Authentication |
| **Priority** | High |
| **Type** | Compatibility |

**Browsers Tested:** Chrome, Safari, Firefox, Edge

**Steps:**
1. Repeat TC-001 on each browser listed above

**Expected Result:** Login behavior and UI rendering are consistent across all browsers. No layout breaks or functional differences.

| Browser | Result |
|---------|--------|
| Chrome | ✅ Pass |
| Safari | ✅ Pass |
| Firefox | ✅ Pass |
| Edge | ✅ Pass |

---

## Defect Log

| Bug ID | Summary | Severity | Status |
|--------|---------|----------|--------|
| BUG-001 | Error message not displaying on mobile Safari for TC-002 | Medium | Resolved |
| BUG-002 | Password toggle icon misaligned on Firefox | Low | Resolved |
