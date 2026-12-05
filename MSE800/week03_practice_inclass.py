###
# Author: Jindong Liu
# Date: 2026-12-05 08:36:38
# Description: 
###

infile = open("mean_temprature.txt", "r")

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

def process_data(line):
    fields = line.strip().split(",")
    date = fields[1]

# writtelines examples
# write all strings on a line
lines = ["First line", "Second line", "Third line"]
with open("without_newlines.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)

# Example 2: Write each string on its own line.
lines = ["First line\n", "Second line\n", "Third line\n"]
with open("with_newlines.txt", "w", encoding="utf-8") as file:
    file.writelines(lines)

# reading the csv to io stream 
with open("christchurch_sunshine.csv", encoding="utf-8") as file:
    line = file.readline()
    while line and line.strip():
        line = file.readline()
    file.readline()  # Skip the section heading.
    file.readline()  # Skip the column header.
    for line in file:
        if not line.strip():
            break
        fields = line.strip().split(",")
        date = fields[1]
        print(int(date[4:6]), int(date[6:8]), float(fields[3]))



# sunshine to a csv
# with open("sunshine_output.csv", "w", encoding="utf-8") as output:
#     output.write("month,day,sunshine_hours\n")

#     with open("christchurch_sunshine.csv", "r", encoding="utf-8") as input_file:
#         lines = input_file.readlines()

#     for line in lines[1:]:
#         if line.strip() == "":
#             break
#         fields = line.strip().split(",")
#         date = fields[1]
#         month = int(date[4:6])
#         day = int(date[6:8])
#         sunshine = float(fields[3])
#         output.write(f"{month},{day},{sunshine:.3f}\n")

# Python loop
with open("demo_file.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()
    for line in lines[:5]:
        print(line.strip())
    # fair count
    fair_count = 0
    for line in lines:
        if "fairy" in line.lower():
            fair_count += 1

    print(f"Number of fair days: {fair_count}")

    # output
    with open("summary.txt", "w", encoding="utf-8") as fileCount:
        fileCount.write(f"Number of fair days: {fair_count}\n")

    #  check
    with open("summary.txt", "r", encoding="utf-8") as countFileinput:
        line = countFileinput.readline()
        print(line[0:-1])
        # lines = countFileinput.readlines()
        # for line in lines:
        #     print(line[0:-1])

group_a = {"Ana", "Ben"}
group_b = {"Ben", "Chen"}
print(group_a.intersection(group_b))

import math

print(math.pi)
# help(math)

import circle
help(circle)
circle_area = circle.circle_area(2)

# mysql connection
import mysql.connector
mydb = mysql.connector.connect(host="localhost", 
                        user="root", 
                        password="admin", 
                        database="yoobee")

mycursor = mydb.cursor()
mycursor.execute("SELECT * FROM user")
result = mycursor.fetchall()
print("print sql result!--------------")
print(result)
