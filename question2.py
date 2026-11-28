import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE USERS (id TEXT, name TEXT)")
cur.executemany("INSERT INTO USERS VALUES (?, ?)", [("1", "Dana"), ("2", "Noam"), ("3", "Admin")])

user_id = "1' OR '1'='1"
query = "SELECT * FROM USERS WHERE id = ?"
cur.execute(query, (user_id,))
print(cur.fetchall())