import os
import mysql.connector

db_host = os.environ.get('DB_HOST', 'localhost')
db_username = os.environ.get('DB_USERNAME', 'root')
db_password = os.environ.get('DB_PASSWORD', 'root')
db_name = os.environ.get('DB_NAME', 'mydatabase')

print("Connecting with the database")
cnx = mysql.connector.connect(user=db_username, password=db_password, host=db_host)
cursor = cnx.cursor()

print("Creating Database")
# Create database
cursor.execute("CREATE DATABASE {}".format(db_name))
cnx.commit()

# Create table
cursor.execute("Use {}".format(db_name))

print("Creating table in database")
create_table = ''' CREATE TABLE users (
    name TEXT,
    email TEXT
)'''

cursor.execute(create_table)

# Add user to the database
print("Adding data into table")
add_user = "INSERT INTO users " \
           "(name, email) " \
           "VALUES (%s, %s)"
user_data = ('Pathan', 'srk@example.com')

cursor.execute(add_user, user_data)
cnx.commit()
cursor.close()
cnx.close()