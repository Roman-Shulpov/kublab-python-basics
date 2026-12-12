import sqlite3
with sqlite3.connect(":memory:") as db:
    print(db.execute("SELECT 2 + 3").fetchone()[0])
