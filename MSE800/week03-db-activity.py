###
# Author: Jindong Liu (第三周课后作业)
# Date: 2026-12-05 08:36:38
# Description: Establish a connection to your database as we practiced yesterday.
# Create a student table with ID, name, address and age.
# Implement four separate python functions to add, update, delete and search for students.
# Test each function individually to make sure it works correctly.
# Remember to commit your changes after inserting, updating or deleting records.
# Close the database connection when you finish.
# You can approach this exercise in two ways:
# Pass values directly to your Python functions.
# Use input() to collect information from the user and create a simple interactive menu using if/elif conditions and a loop.
import sqlite3

# connect db
conn = sqlite3.connect("yoobee.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS student
(
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    name    TEXT NOT NULL,
    address TEXT,
    age     INTEGER
)""")


# insert
def insert(name, address, age):
    sql_insert = "insert into student (name, address, age) values (?, ?, ?)"
    params_insert = (name, address, age)
    cursor.execute(sql_insert, params_insert)
    if cursor.rowcount != 0:
        print("Inserted successfully")

# update
def update(name, address, age, id):
    sql_update = "update student set name = ? , address = ?, age = ? where id = ?"
    params_update = (name, address, age, id)
    cursor.execute(sql_update, params_update)

# select
def select(id):
    sql_select = " select * from student where id = ? "
    params_select = [id]
    result = cursor.execute(sql_select, params_select)
    list_result = result.fetchall()
    for l in list_result:
        print(l)

# delete
def delete(name, address, age):
    sql_delete = "delete from student where name = ? and address = ? and age = ?"
    params_delete = ("Jesse", "Mission Bay", 35)
    cursor.execute(sql_delete, params_delete)

if __name__ == '__main__':
    # define menu
    menu_type = {
        "1": "insert student",
        "2": "update student ",
        "3": "select student",
        "4": "delete student",
        "5": "end!"
    }
    while True:
        print("Welcome to Yoobe Dateabase!")
        print("1. Insert data")
        print("2. Update data")
        print("3. Select data")
        print("4. Delete data")
        print("5. End!")

        choice_number = int(input("Please enter your choice (number): "))

        if choice_number == 1:
            name = input("Please enter your name: ")
            address = input("Please enter your address: ")
            age = int(input("Please enter your age: "))
            insert(name, address, age)
            conn.commit()

        elif choice_number == 2:
            name = input("Please enter your name: ")
            address = input("Please enter your address: ")
            age = int(input("Please enter your age: "))
            id = int(input("Plese enter your id: "))
            update(name, address, age, id)
            conn.commit()

        elif choice_number == 3:
            id = int(input("Plese enter your id: "))
            select(id)
            conn.commit()
        elif choice_number == 4:
            name = input("Please enter your name: ")
            address = input("Please enter your address: ")
            age = int(input("Please enter your age: "))
            delete(name, address, age)
            conn.commit()
        else:
            print("end!")  # end loop
            break

    conn.close()