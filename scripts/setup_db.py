#!/usr/bin/env python3
"""Create SQLite DB and load CSV data into tables.

Generates `db/example.db` by reading CSVs from `data/`.
"""
import sqlite3
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
DB_DIR = ROOT / "db"
DB_DIR.mkdir(exist_ok=True)
DB_PATH = DB_DIR / "example.db"

def create_tables(conn):
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY,
        first_name TEXT,
        last_name TEXT,
        email TEXT,
        signup_date TEXT,
        country TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        product TEXT,
        quantity INTEGER,
        price REAL,
        order_date TEXT,
        status TEXT,
        FOREIGN KEY(customer_id) REFERENCES customers(customer_id)
    )
    """)
    conn.commit()

def load_csv(conn, table_name, csv_path):
    with open(csv_path, newline='') as f:
        reader = csv.reader(f)
        headers = next(reader)
        placeholders = ','.join('?' for _ in headers)
        sql = f"INSERT OR REPLACE INTO {table_name} ({','.join(headers)}) VALUES ({placeholders})"
        cur = conn.cursor()
        cur.executemany(sql, reader)
        conn.commit()

def main():
    if DB_PATH.exists():
        print(f"Removing existing DB at {DB_PATH}")
        DB_PATH.unlink()

    conn = sqlite3.connect(DB_PATH)
    create_tables(conn)

    load_csv(conn, 'customers', DATA_DIR / 'customers.csv')
    load_csv(conn, 'orders', DATA_DIR / 'orders.csv')

    print(f"Database created at {DB_PATH}")

if __name__ == '__main__':
    main()
