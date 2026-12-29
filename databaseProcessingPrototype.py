import sqlite3

def listAll():
  for row in cursor.execute("SELECT * FROM Enemy"):
    print (list(row))

conn = sqlite3.connect("stealTheSpire.db")
cursor = conn.cursor()

listAll()

conn.commit()
conn.close()