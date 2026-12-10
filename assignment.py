import sqlite3

con=sqlite3.connect("movie.db")
cursor=con.cursor()
print("Database connected successfully")
cursor.execute("""CREATE TABLE IF NOT EXISTS movies(booking_id INTEGER PRIMARY KEY, 
customer_name TEXT, 
movie_name TEXT, 
seats INTEGER,
ticket_price REAL)""")

data=[
    (101,"Arun","Avatar",2,250.0),
    (102,"Meera","Inception",3,200.0),
    (103,"Rahul","Interstellar",1,300.0),
    (104,"Sreejith","Avatar",4,250.0),
    (105,"John","Inception",2,200.0)
]

cursor.executemany("INSERT INTO movies VALUES (?,?,?,?,?)",data)
cursor.execute("SELECT * FROM movies")
print(cursor.fetchall())
cursor.execute("SELECT * FROM movies WHERE booking_id=101")
print("Details:",cursor.fetchone())
cursor.execute("UPDATE movies SET seats=5 WHERE booking_id=102")
cursor.execute("SELECT * FROM movies")
print(cursor.fetchall())
cursor.execute("DELETE FROM movies WHERE booking_id=105")
cursor.execute("SELECT * FROM movies")
print(cursor.fetchall())
movie_query=input("Enter movie name to search:").strip()
cursor.execute("SELECT * FROM movies WHERE movie_name=?",(movie_query,))
matches=cursor.fetchall()
if matches:
    for row in matches:
        print(row)
else:
    print(f"No bookings made for {movie_query}")


cursor.execute("SELECT customer_name,movie_name,seats*ticket_price as total_amount FROM movies")
for customer,movie,total in cursor.fetchall():
    print(f"Customer: {customer}|Movie:{movie}|Total Amount: Rs. {total}")
con.close()