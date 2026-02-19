# SQL Query Examples — QA Data Validation

**Author:** Lauren Byrd
**Purpose:** Data validation queries used in QA testing
**Database:** MySQL

---

## Overview

These SQL queries are used to verify backend data integrity, validate that application actions produce correct database results, and support defect investigation.

---

## 1. Verify User Was Created Successfully

After a POST /users API call, confirm the record exists in the database:

```sql
SELECT id, name, email, role, created_at
FROM users
WHERE email = 'testuser@example.com'
ORDER BY created_at DESC
LIMIT 1;
```

**Expected:** 1 row returned with correct name, email, and role.

---

## 2. Check for Duplicate Records

Verify no duplicate emails exist after user creation tests:

```sql
SELECT email, COUNT(*) as count
FROM users
GROUP BY email
HAVING COUNT(*) > 1;
```

**Expected:** 0 rows returned (no duplicates).

---

## 3. Validate Order Status After Checkout

Confirm an order was created with the correct status:

```sql
SELECT order_id, user_id, status, total_amount, created_at
FROM orders
WHERE user_id = 12345
ORDER BY created_at DESC
LIMIT 1;
```

**Expected:** Status = 'pending', correct total_amount, recent timestamp.

---

## 4. Verify Deleted Record Is Removed

After a DELETE operation, confirm the record no longer exists:

```sql
SELECT * FROM users WHERE id = 99999;
```

**Expected:** 0 rows returned.

---

## 5. Check Null Values in Required Fields

Identify any records missing required data (data integrity check):

```sql
SELECT id, name, email
FROM users
WHERE email IS NULL
   OR name IS NULL
   OR name = '';
```

**Expected:** 0 rows returned in a clean dataset.

---

## 6. Count Records Within a Date Range

Validate that records created during a test run fall within expected timeframe:

```sql
SELECT COUNT(*) as total_created
FROM users
WHERE created_at BETWEEN '2025-09-01 00:00:00' AND '2025-09-30 23:59:59';
```

---

## 7. Join Query — Verify User and Order Relationship

Confirm that an order is correctly linked to the right user:

```sql
SELECT u.id as user_id, u.name, u.email,
       o.order_id, o.status, o.total_amount
FROM users u
JOIN orders o ON u.id = o.user_id
WHERE u.email = 'testuser@example.com';
```

**Expected:** Correct user details linked to the correct order.

---

## QA Data Validation Checklist

- [ ] Record created after POST request
- [ ] No duplicate records after repeated submissions
- [ ] Deleted records fully removed (or soft-deleted per spec)
- [ ] Required fields not null
- [ ] Timestamps fall within expected range
- [ ] Foreign key relationships intact
- [ ] Status fields match expected values after state changes
