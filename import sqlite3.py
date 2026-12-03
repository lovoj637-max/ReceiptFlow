import sqlite3
conn=sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute (
    """ CREATE TABLE IF DOOES NOT EXIST expenses(
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    title TEXT, amount REAL,
      category TEXT, 
      date TEXT) """
    )
cursor.execute
("INSERT INTO expenses(title,amount,category,date) VALUES(?,?,?,?)", ("groceries",65.20,"Food", "2026-08-14"))
conn.commit()
cursor.execute("SELECT * FROM Expenses WHERE category=?", ("Food",))
rows = cursor.fetchall()
print(rows)
conn.close()
