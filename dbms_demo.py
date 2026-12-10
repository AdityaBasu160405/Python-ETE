import sqlite3

con=sqlite3.connect("college.db")
cursor=con.cursor()
print("Database connected successfully")
cursor.execute("""CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY, 
name TEXT, 
course TEXT, 
marks INTEGER)""")

cursor.execute("INSERT OR REPLACE INTO students VALUES (?,?,?,?)",(101,"Anu","MCA",85))
con.commit()
cursor.execute("INSERT INTO students VALUES(?,?,?,?)",(102,"Sourav","MCA","100"))
con.rollback()
cursor.execute("INSERT INTO students VALUES(?,?,?,?)",(103,"Yusuf","MCA","99"))
cursor.execute("SELECT * FROM students WHERE id=101")
print(cursor.fetchall())
print("Student table and records created successfully")
cursor.execute("DROP TABLE students")
print("Table dropped successfully")
con.commit()
con.close()
