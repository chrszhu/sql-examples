SQL Examples Project
====================

This small project demonstrates a variety of SQL concepts using SQLite and Python.

Contents:

- `data/` - sample CSV data for `customers` and `orders`.
- `db/` - generated SQLite database (created by the setup script).
- `scripts/setup_db.py` - creates the SQLite database and loads CSVs.
- `scripts/queries.sql` - a set of SQL examples (joins, CTEs, window functions, transactions, indexes).
- `examples/run_queries.py` - executes selected queries and prints results.
- `requirements.txt` - Python dependencies.

Quick start

1. Create a virtualenv and install dependencies:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run the DB setup script:

```
python scripts/setup_db.py
```

3. Run the examples:

```
python examples/run_queries.py
```

Feel free to browse `scripts/queries.sql` and edit queries.
