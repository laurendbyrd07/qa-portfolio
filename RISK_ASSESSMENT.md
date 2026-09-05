# Risk Assessment — qa-portfolio

**Author:** Lauren Byrd | **System under test:** JSONPlaceholder demo API + demo application database

---

## 1. Approach

Risks below are the quality risks that motivated this suite's design. Each row maps to concrete tests — this register drives the test strategy, rather than decorating it.

## 2. Risk Register

| # | Risk | Likelihood | Impact | Mitigation (implemented) | Residual risk |
|---|------|-----------|--------|--------------------------|---------------|
| R1 | Response-contract drift: a release changes field names/types silently | Medium | High — downstream consumers break | Contract suite validates every post/user field and type (`test_schema.py`) | New fields added upstream pass unnoticed (contract is closed-set) |
| R2 | Silent data corruption: invalid records accepted into the system | Medium | High — corrupted state, downstream failures | Negative suite (empty-payload finding, BUG-004); documented as P2-style defect with user impact | Demo API has no real persistence, so corruption is observed at response level only |
| R3 | Duplicated customer records / orphaned foreign keys in application DB | Low–Medium | High — bad reporting, broken references | SQL validation tests: duplicate-email check, orphan detection, `PRAGMA foreign_key_check` (`test_sql_validation.py`) | Only the demo schema is covered; real DBs need production-specific rules |
| R4 | Order calculation errors (pricing × quantity) | Low | High — financial impact | Order-math consistency test recalculates totals from line items | Only arithmetic consistency; no tax/shipping complexity in demo |
| R5 | Latency degradation after a change | Low | Medium — UX impact | Performance smoke with a generous 5s budget (intentionally non-flaky) | Genuinely slow-but-under-5s regressions pass; not a load test |
| R6 | Test-harness defect masks a real regression (false confidence) | Low | High — suite reports green while broken | Deliberate redundancy: key assertions exist in both pytest and Postman/Newman suites | — |
| R7 | Third-party demo service outage breaks CI (false negatives) | Medium | Medium — blocked pipeline, wasted triage | Single-source dependency documented; assertions would fail loudly rather than silently skip | CI red ≠ product bug; triage requires checking service status first |
| R8 | Incomplete checkout flow ships (order without line items) | Low | High — user-facing data loss | `test_every_pending_order_has_line_items` | Only the demo schema's semantics |

## 3. Accepted Risks & Explicit Non-Risks

- **Write persistence untested (accepted):** the demo API does not persist; response-contract coverage only. Addressed in the planned `api-contract-testing-lab` tier against a stateful target.
- **AuthN/AuthZ untested (accepted):** no auth exists on the demo service. Deferred to the API contract tier.
- **UI risk (non-risk here):** out of scope for this repo; covered by the UI-automation tier of the portfolio.

## 4. Regression Considerations

Any contract, status-code, or shape change fails CI immediately. Because the same assertions run in two harnesses (R6), a single tooling regression cannot green-light a broken product. The SQL suite pins the demo DB's integrity rules so schema changes surface on the next push.
