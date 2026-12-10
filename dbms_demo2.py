import sqlite3

con=sqlite3.connect("college.db")
cursor=con.cursor()
print("Database connected successfully")
cursor.execute("""CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY, 
name TEXT)""")

data=[
    (101,"Anu"),
    (102,"Rahul"),
    (103,"Meera"),
    (104,"John")
]

cursor.executemany("INSERT INTO students VALUES (?,?)",data)

cursor.execute("SELECT * FROM students ORDER BY id")
for row in cursor.fetchall():
    print(row)

con.close()