"""Executable SQL data-validation suite.
Builds the demo database from sql/schema.sql, seeds it, and runs
the same integrity checks a QA analyst performs after release testing.
Run: pytest tests/data -m data
"""
import sqlite3
from pathlib import Path

import pytest

pytestmark = [pytest.mark.data, pytest.mark.regression]

SCHEMA_PATH = Path(__file__).parents[2] / "sql" / "schema.sql"


@pytest.fixture(scope="module")
def db():
    conn = sqlite3.connect(":memory:")
    conn.executescript(SCHEMA_PATH.read_text())
    conn.executescript("""
        INSERT INTO customers (name, email, signup_date) VALUES
            ('Leanne Graham', 'leanne@demo.test', '2026-01-05'),
            ('Ervin Howell',  'ervin@demo.test',  '2026-02-11'),
            ('Clementine Bauch', 'clem@demo.test', '2026-03-19');

        INSERT INTO products (name, price) VALUES
            ('Widget', 19.99),
            ('Gadget', 49.50),
            ('Doohickey', 7.25);

        INSERT INTO orders (customer_id, status, created_at) VALUES
            (1, 'pending',    '2026-08-20 10:00'),
            (1, 'fulfilled', '2026-08-25 14:30'),
            (2, 'pending',   '2026-09-01 09:15');

        INSERT INTO order_items (order_id, product_id, quantity) VALUES
            (1, 1, 2),
            (1, 2, 1),
            (2, 3, 4),
            (3, 1, 1);
    """)
    yield conn
    conn.close()


def test_no_duplicate_customer_emails(db):
    rows = db.execute(
        "SELECT email, COUNT(*) FROM customers GROUP BY email HAVING COUNT(*) > 1"
    ).fetchall()
    assert rows == [], f"Duplicate emails found: {rows}"


def test_no_orphaned_orders(db):
    rows = db.execute(
        "SELECT o.order_id FROM orders o "
        "LEFT JOIN customers c ON c.customer_id = o.customer_id "
        "WHERE c.customer_id IS NULL"
    ).fetchall()
    assert rows == [], f"Orphaned orders found: {rows}"


def test_foreign_key_integrity_is_clean(db):
    violations = db.execute("PRAGMA foreign_key_check").fetchall()
    assert violations == [], f"FK violations: {violations}"


def test_order_calculations_are_consistent(db):
    rows = db.execute(
        "SELECT oi.order_id, SUM(p.price * oi.quantity) AS total "
        "FROM order_items oi JOIN products p ON p.product_id = oi.product_id "
        "GROUP BY oi.order_id"
    ).fetchall()
    assert len(rows) == 3
    totals = dict(rows)
    assert totals[1] == pytest.approx(19.99 * 2 + 49.50)
    assert totals[2] == pytest.approx(7.25 * 4)


def test_every_pending_order_has_line_items(db):
    rows = db.execute(
        "SELECT o.order_id FROM orders o "
        "LEFT JOIN order_items oi ON oi.order_id = o.order_id "
        "WHERE o.status = 'pending' AND oi.order_item_id IS NULL"
    ).fetchall()
    assert rows == [], "Pending orders without line items found"
