import sqlite3

## connect to the database
connection=sqlite3.connect('student.db')

## create a cursor object
cursor=connection.cursor()

## create a table
table_info="""
create table STUDENT(NAME VARCHARR(25),CLASS VARCHAR(25),
SECTION VARCHAR(25),MARKS INT);
"""
cursor.execute(table_info)

## insert data into the table
cursor.execute("insert into STUDENT values('John Doe','10th','A',85);")
cursor.execute("insert into STUDENT values('Jane Smith','10th','B',90);")
cursor.execute("insert into STUDENT values('Alice Johnson','9th','A',88);")     
cursor.execute("insert into STUDENT values('Bob Brown','9th','B',92);")
cursor.execute("insert into STUDENT values('Charlie Davis','10th','A',78);")


## Display all records
print("The inserted records are:")
data=cursor.execute('''Select * from STUDENT;''')
for row in data:
    print(row)

## commit the changes
connection.commit()
## close the connection
connection.close()