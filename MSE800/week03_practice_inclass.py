###
# Author: Jindong Liu
# Date: 2026-12-05 08:36:38
# Description: 
###

# infile = open("mean_temprature.txt", "r")

# mean_temps = []
# for line in infile:
#     data = line.split()
#     mean_temp = float(data[3])
#     print(mean_temp)
#     mean_temps.append(mean_temp)
# print(max(mean_temps))
# infile.close()

# # csv
# with open("MSE800/christchurch_sunshine.csv", "w") as file:
#     line = file.readline()


# function 
#
# def process_data(line):
#     fields = line.strip().split(",")
#     date = fields[1]
#
# # writtelines examples
# # write all strings on a line
# lines = ["First line", "Second line", "Third line"]
# with open("without_newlines.txt", "w", encoding="utf-8") as file:
#     file.writelines(lines)
#
# # Example 2: Write each string on its own line.
# lines = ["First line\n", "Second line\n", "Third line\n"]
# with open("with_newlines.txt", "w", encoding="utf-8") as file:
#     file.writelines(lines)
#
# # reading the csv to io stream
# with open("christchurch_sunshine.csv", encoding="utf-8") as file:
#     line = file.readline()
#     while line and line.strip():
#         line = file.readline()
#     file.readline()  # Skip the section heading.
#     file.readline()  # Skip the column header.
#     for line in file:
#         if not line.strip():
#             break
#         fields = line.strip().split(",")
#         date = fields[1]
#         print(int(date[4:6]), int(date[6:8]), float(fields[3]))
#
#
#
# # sunshine to a csv
# # with open("sunshine_output.csv", "w", encoding="utf-8") as output:
# #     output.write("month,day,sunshine_hours\n")
#
# #     with open("christchurch_sunshine.csv", "r", encoding="utf-8") as input_file:
# #         lines = input_file.readlines()
#
# #     for line in lines[1:]:
# #         if line.strip() == "":
# #             break
# #         fields = line.strip().split(",")
# #         date = fields[1]
# #         month = int(date[4:6])
# #         day = int(date[6:8])
# #         sunshine = float(fields[3])
# #         output.write(f"{month},{day},{sunshine:.3f}\n")
#
# # Python loop
# with open("demo_file.txt", "r", encoding="utf-8") as file:
#     lines = file.readlines()
#     for line in lines[:5]:
#         print(line.strip())
#     # fair count
#     fair_count = 0
#     for line in lines:
#         if "fairy" in line.lower():
#             fair_count += 1
#
#     print(f"Number of fair days: {fair_count}")
#
#     # output
#     with open("summary.txt", "w", encoding="utf-8") as fileCount:
#         fileCount.write(f"Number of fair days: {fair_count}\n")
#
#     #  check
#     with open("summary.txt", "r", encoding="utf-8") as countFileinput:
#         line = countFileinput.readline()
#         print(line[0:-1])
#         # lines = countFileinput.readlines()
#         # for line in lines:
#         #     print(line[0:-1])
#
# group_a = {"Ana", "Ben"}
# group_b = {"Ben", "Chen"}
# print(group_a.intersection(group_b))
#
# import math
#
# print(math.pi)
# # help(math)
#
# import circle
# help(circle)
# circle_area = circle.circle_area(2)
#
# # mysql connection
import mysql.connector
# mydb = mysql.connector.connect(host="localhost",
#                         user="root",
#                         password="admin",
#                         database="yoobee")

# mycursor = mydb.cursor()
# mycursor.execute("SELECT * FROM user")
# result = mycursor.fetchall()
# print("print sql result!--------------")
# print(result)

# namespaces
import math

pi = 3  # A 'global' variable
print("Global pi =", pi)


def myfunc():
    pi = 4  # A local variable
    print("Pi in myfunc =", pi)


myfunc()
print("Global pi =", pi)
print("Math pi = ", math.pi)

x = 10


def blah():
    global x
    print(f"IN blah, x= ", x)
    x = 20


print(x)
blah()
print(x)


def our_max(first, *rest):
    biggest = first
    for value in rest:
        if value > biggest:
            if value > biggest:
                biggest = value
    return biggest


print(our_max(1, 2, 322, 42, 52))


def foo(x=40):
    print(x)


def foo2(x, y=10, *Z):
    print(x, y, Z)


# foo2()

def kwarg(**kwargs):
    print(kwargs)

def kwarg_demo(**kwargs):
        print(kwargs)

kwarg_demo(name="Fred", age=20)

# connect db
import sqlite3
conn = sqlite3.connect("example.db")
cursor = conn.cursor()
cursor.execute("""  
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL
    )
""")
cursor.execute("PRAGMA table_info(users)")
existing_columns = {column[1] for column in cursor.fetchall()}
if "address" not in existing_columns:
    cursor.execute("ALTER TABLE users ADD COLUMN address TEXT")
if "email" not in existing_columns:
    cursor.execute("ALTER TABLE users ADD COLUMN email TEXT")
if "phone" not in existing_columns:
    cursor.execute("ALTER TABLE users ADD COLUMN phone TEXT")
cursor.execute("CREATE UNIQUE INDEX IF NOT EXISTS users_email_unique ON users (email)")

users = [
    ("Mia Chen", "Albany, Auckland", "mia@example.com", "0211234567"),
    ("Noah Patel", "Takapuna, Auckland", "noah@example.com", "0212345678"),
    ("Ava Wilson", "Glenfield, Auckland", "ava@example.com", "0213456789"),
    ("Leo Martin", "Browns Bay, Auckland", "leo@example.com", "0214567890"),
]

cursor.executemany("""
    INSERT INTO users (name, address, email, phone)
    VALUES (?, ?, ?, ?)
    ON CONFLICT(email) DO NOTHING
""", users)

# cursor.execute("SELECT name, email, phone FROM users ORDER BY id")
# cursor.execute("SELECT * FROM users where name='Noah Patel'")
cursor.execute("SELECT * FROM users order by name desc")
for row in cursor.fetchall():
    print(row)

cursor.execute("""
    create table if not exists orders(
    id integer primary key,
    user_id integer not null references users(id),
    total_cents integer not null
)""")

cursor.execute("""
    insert into orders (user_id, total_cents)
               select id,2450 from users
               where email = ?
               """)
# cursor.execute("delete FROM users where id =2 ")

conn.commit()
conn.close()

