import sqlite3
con=sqlite3.connect('employee.db')
print('successffuly connected')
# s="create table Employee(id INTEGER PRIMARY KEY, name TEXT NOT NULL, salary INTEGER NOT NULL)"
# con.execute(s)
# print('table created successfully')
con.close()