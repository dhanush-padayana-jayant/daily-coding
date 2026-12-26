"""Runs queries.sql in an in-memory SQLite database and prints each result."""
import sqlite3
from pathlib import Path

sql = (Path(__file__).with_name("queries.sql")).read_text()
con = sqlite3.connect(":memory:")
statements = [s.strip() for s in sql.split(";") if s.strip()]
for st in statements:
    body = "\n".join(l for l in st.splitlines() if not l.strip().startswith("--")).strip()
    if not body:
        continue
    cur = con.execute(body)
    if body.upper().startswith("SELECT"):
        print([c[0] for c in cur.description])
        for row in cur.fetchall():
            print(row)
        print()
