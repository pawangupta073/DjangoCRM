import mysql.connector  # corrected module name

# connect to MySQL
dataBase = mysql.connector.connect(
    host='localhost',
    user='root',
    passwd='test123'
)

# prepare a cursor object
cursorObject = dataBase.cursor()

# create a database
cursorObject.execute("CREATE DATABASE elderco")

print("All Done!")
