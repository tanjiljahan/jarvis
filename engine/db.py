import csv
from os import name
import sqlite3

con = sqlite3.connect("jarvis.db")
cursor = con.cursor() 

# query = "CREATE TABLE IF NOT EXISTS sys_command(id integer primary key,name VARCHAR(100), path VARCHAR(1000))"
# cursor.execute(query)

# query = "INSERT INTO sys_command VALUES (null,'access', 'C:\\Program Files\\Microsoft Office\\root\\Office16\\MSACCESS.EXE')"
# cursor.execute(query)
# con.commit()


# query = "CREATE TABLE IF NOT EXISTS web_command(id integer primary key,name VARCHAR(100), url VARCHAR(1000))"
# cursor.execute(query)

# query = "INSERT INTO web_command VALUES (null,'instagram', 'https://www.instagram.com/')"
# cursor.execute(query)
# con.commit()

#testing module
# app_name = "android studio"
# cursor.execute('SELECT path FROM sys_command WHERE name IN (?)', (app_name,))
# results = cursor.fetchall()
# print(results)

# Create a table with the desired columns
# cursor.execute('''CREATE TABLE IF NOT EXISTS contacts (id integer primary key, name VARCHAR(200), mobile_no VARCHAR(255), email VARCHAR(255) NULL)''')
# desired_columns_indices = [0,30]
# # Read data from CSV and insert into SQLite table for the desired columns
# with open('contacts.csv', 'r', encoding='utf-8') as csvfile:
#      csvreader = csv.reader(csvfile)
#      for row in csvreader:
#          selected_data = [row[i] for i in desired_columns_indices]
#          cursor.execute(''' INSERT INTO contacts (id, 'name', 'mobile_no') VALUES (null, ?, ?);''', tuple(selected_data))

# con.commit()
# con.close()