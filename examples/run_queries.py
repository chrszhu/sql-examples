#!/usr/bin/env python3
"""Run selected SQL queries against the example SQLite DB and print results."""
import sqlite3
from pathlib import Path
import textwrap

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / 'db' / 'example.db'

QUERIES = {
    'list_customers': "SELECT * FROM customers ORDER BY customer_id;",
    'join_orders': textwrap.dedent('''
        SELECT c.customer_id, c.first_name || ' ' || c.last_name AS name,
               o.order_id, o.product, o.quantity, o.price, o.status
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        ORDER BY o.order_date;
    '''),
    'total_spent': textwrap.dedent('''
        SELECT c.customer_id, c.first_name || ' ' || c.last_name AS name,
               SUM(o.quantity * o.price) AS total_spent,
               COUNT(o.order_id) AS orders_count
        FROM customers c
        LEFT JOIN orders o ON c.customer_id = o.customer_id
        GROUP BY c.customer_id
        ORDER BY total_spent DESC;
    '''),
}

def run_query(conn, sql):
    cur = conn.cursor()
    cur.execute(sql)
    cols = [d[0] for d in cur.description] if cur.description else []
    rows = cur.fetchall()
    return cols, rows

def print_table(cols, rows, limit=20):
    if not cols:
        print("(No results)")
        return
    widths = [max(len(str(c)), *(len(str(r[i])) for r in rows[:limit])) for i,c in enumerate(cols)]
    fmt = ' | '.join('{:' + str(w) + '}' for w in widths)
    print(fmt.format(*cols))
    print('-' * (sum(widths) + 3 * (len(widths)-1)))
    for r in rows[:limit]:
        print(fmt.format(*[str(x) for x in r]))
    if len(rows) > limit:
        print(f"... {len(rows)-limit} more rows ...")

def main():
    if not DB_PATH.exists():
        print("Database not found. Run `python scripts/setup_db.py` first.")
        return
    conn = sqlite3.connect(DB_PATH)
    for name, sql in QUERIES.items():
        print(f"\n== {name} ==")
        cols, rows = run_query(conn, sql)
        print_table(cols, rows)

if __name__ == '__main__':
    main()
