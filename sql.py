import sqlite3
##connect to sqllite
connection=sqlite3.connect("student.db")

## create cursor object to insert record,create table,retrive
cursor=connection.cursor()

##create the table
table_info="""
Create table STUDENT(NAME VARCHAR(25),CLASS VARCHAR(25),SECTION VARCHAR(25),MARKS INT);
"""

cursor.execute(table_info)

## insert some more records

students = [
    ("Aarav", "10", "A", 85),
    ("Diya", "10", "B", 78),
    ("Vivaan", "9", "A", 92),
    ("Ananya", "8", "C", 74),
    ("Krishna", "10", "A", 88),
    ("Meera", "9", "B", 81),
    ("Arjun", "8", "A", 69),
    ("Sneha", "10", "C", 95),
    ("Rohan", "9", "C", 73),
    ("Ishita", "8", "B", 84),
    ("Kabir", "10", "B", 77),
    ("Priya", "9", "A", 91),
    ("Rahul", "8", "C", 66),
    ("Neha", "10", "A", 89),
    ("Aditya", "9", "B", 72),
    ("Pooja", "8", "A", 87),
    ("Karan", "10", "C", 79),
    ("Simran", "9", "A", 93),
    ("Manish", "8", "B", 70),
    ("Tanya", "10", "B", 82)
]

cursor.executemany(
    "INSERT INTO STUDENT (NAME, CLASS, SECTION, MARKS) VALUES (?, ?, ?, ?)",
    students
)

# commit changes
connection.commit()

# display records
data = cursor.execute("SELECT * FROM STUDENT")

for row in data:
    print(row)

# close connection
connection.close()