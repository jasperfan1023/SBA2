import sqlite3
con = sqlite3.connect("game.db")
cursor = con.cursor()
cursor.execute("""
            SELECT * FROM GAME ORDER BY TIME_SPENT ASC LIMIT 10
            """)
print(cursor.fetchall())