import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE USERS (id TEXT, name TEXT)")
cur.executemany("INSERT INTO USERS VALUES (?, ?)", [("1", "Dana"), ("2", "Noam"), ("3", "Admin")])

user_id = "1' OR '1'='1"
query = f"SELECT * FROM USERS WHERE id = '{user_id}'"
cur.execute(query)
print(cur.fetchall())