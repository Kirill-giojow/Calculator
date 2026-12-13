import sqlite3

with sqlite3.connect(":memory:") as db:
    db.execute("CREATE TABLE users (name TEXT NOT NULL)")
    db.executemany("INSERT INTO users (name) VALUES (?)",
                   [("Анна",), ("О'Нил",)])

    for name in ("Анна", "Иван", "О'Нил"):
        row = db.execute("SELECT name FROM users WHERE name = ?",
                         (name,)).fetchone()
        print(f"{name}: {row[0] if row else 'не найдено'}")