# API Testing Examples — Postman

**Tester:** Lauren Byrd
**Tool:** Postman
**Type:** REST API Validation

---

## Overview

This document contains sample API test cases and validation checks performed using Postman. Tests cover standard CRUD operations, authentication, error handling, and response validation.

---

## Test Suite: User API

**Base URL:** `https://api.example.com/v1`

---

### AT-001 — GET User by ID (Valid)

**Method:** `GET`
**Endpoint:** `/users/{id}`
**Auth:** Bearer Token

**Request:**
```
GET /users/12345
Authorization: Bearer {{token}}
```

**Expected Response:**
- Status: `200 OK`
- Response time: < 500ms
- Body contains: `id`, `name`, `email`, `created_at`

**Postman Test Script:**
```javascript
pm.test("Status code is 200", function () {
    pm.response.to.have.status(200);
});

pm.test("Response time is acceptable", function () {
    pm.expect(pm.response.responseTime).to.be.below(500);
});

pm.test("User ID matches request", function () {
    const jsonData = pm.response.json();
    pm.expect(jsonData.id).to.eql(12345);
});
```

**Result:** ✅ Pass

---

### AT-002 — GET User by ID (Invalid ID)

**Method:** `GET`
**Endpoint:** `/users/{id}`

**Request:**
```
GET /users/99999
Authorization: Bearer {{token}}
```

**Expected Response:**
- Status: `404 Not Found`
- Body: `{ "error": "User not found" }`

**Result:** ✅ Pass

---

### AT-003 — POST Create New User

**Method:** `POST`
**Endpoint:** `/users`

**Request Body:**
```json
{
  "name": "Test User",
  "email": "testuser@example.com",
  "role": "viewer"
}
```

**Expected Response:**
- Status: `201 Created`
- Body contains new user `id`
- `created_at` timestamp present

**Result:** ✅ Pass

---

### AT-004 — POST Create User (Missing Required Field)

**Method:** `POST`
**Endpoint:** `/users`

**Request Body:**
```json
{
  "name": "Test User"
}
```

**Expected Response:**
- Status: `400 Bad Request`
- Body: `{ "error": "email is required" }`

**Result:** ✅ Pass

---

### AT-005 — Unauthorized Request (No Token)

**Method:** `GET`
**Endpoint:** `/users/12345`
**Auth:** None

**Expected Response:**
- Status: `401 Unauthorized`
- Body: `{ "error": "Authentication required" }`

**Result:** ✅ Pass

---

## Response Validation Checklist

- [ ] Status code matches expected
- [ ] Response time under 500ms
- [ ] Required fields present in response body
- [ ] Data types match API schema
- [ ] Error messages are clear and accurate
- [ ] Auth headers required where expected
- [ ] No sensitive data exposed in responses
