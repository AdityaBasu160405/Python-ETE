import mysql.connector

con=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Spider-Man",
    database="college"
)
if con.is_connected():
    print("Connected to MySQL successfully")
con.close()