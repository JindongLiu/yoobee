print("THIS CODE IS ABOUT DATA TYPE")

list1 = [10,20,30,40,50]
print(list1)

# Slicing
print(list1[:2])
print(list1[2:])
print(list1[1:4])

# list functions
print(len(list1))
print(max(list1))
print(min(list1))
print(sum(list1))

strings = ["Hello","World","Python"]
print(strings)
print(''.join(strings))
print('-'.join(strings))
print('\r'.join(strings))
print('\\'.join(strings))
print('\\\\'.join(strings))


print(strings.append("java"),strings)
print(strings[2])
print(strings.index("java"))
print(strings.reverse(),strings)

print(strings.sort(),strings)
print(strings.insert(0,"FirstInsert"),strings)

print(strings)

color_turple = ("purple","turquoise","blue")
print(color_turple)

# Dictionary
my_dict = {"name":"Bob","age":20,"gender":"male","name":"Bob2"}
print(my_dict)
print(my_dict["name"])
print("\n")
if "age" in my_dict:
    print("age is in the dictionary")
print("\n")
my_dict["new_key"] = "new_value"
print(my_dict)

# my_dict.pop("new_key")
# print(my_dict)
del my_dict["new_key"]
print(my_dict)

# my_dict.clear()
# print(my_dict)

print(my_dict.get("name"))
print(my_dict.get("name22","Key not found!!!"))

print("\n")
print(my_dict.keys())
print(my_dict.values())
print(my_dict.items())  
print(str(my_dict.items()))

 #
 Software Bug Tracking System 

Requirements 

# Ask the user to enter the project name, bug ID, and bug description . 
# 1. User input
# Ask for the bug severity score (1–5). 
# Ask for the estimated hours required to fix the bug. 
# Ask for the developer's hourly rate. 
# Ask whether the bug is reproducible (yes or no). 
project_name = input("Enter project name: ")
bug_id = input("Enter bug ID: ")
bug_description = input("Enter bug description: ")
severity = int(input("Enter bug severity (1-5): "))
fixing_hours = float(input("Enter estimated fixing hours: "))
hourly_rate = float(input("Enter developer's hourly rate: "))
reproducible = input("Is the bug reproducible (yes/no)? ")

# Calculate the estimated fixing cost. 
fixing_hours = float(input("Enter estimated fixing hours: "))
hourly_rate = float(input("Enter developer's hourly rate: "))

cost = fixing_hours * hourly_rate

print(f"the fixing cost: ${cost:.2f}")

# Calculate testing time as 25% of the fixing hours.
testing_hours = fixing_hours * 0.25
print(f"Testing time: {testing_hours} hours") 

# Calculate the total estimated development time and cost, including testing. 
total_hours = fixing_hours + testing_hours
total_cost = total_hours * hourly_rate

print(f"Total development time: {total_hours} hours")
print(f"Total estimated cost: ${total_cost:.2f}")

# 9.Use comparison operators to determine whether: 使用对比操作
# The bug is critical (severity ≥ 4). 
# Fixing the bug requires more than 8 hours. 
# Total estimated cost exceeds $1,000. 
# The bug requires urgent attention (critical and reproducible). 
# Use comparison operators

is_critical = severity >= 4
is_long_fix = fixing_hours > 8
is_expensive = total_cost > 1000
is_urgent = is_critical and reproducible == "yes"
print(f"Critical bug: {is_critical}")
print(f"Fixing requires more than 8 hours: {is_long_fix}")
print(f"Total cost exceeds $1000: {is_expensive}")
print(f"Requires urgent attention: {is_urgent}")

# Display a formatted bug report using f-strings. 
# Display a formatted bug report using f-strings
print(f"Project Name: {project_name}")
print(f"Bug ID: {bug_id}")
print(f"Bug Description: {bug_description}")
print(f"Severity Score: {severity}")
print(f"Reproducible: {reproducible}")

print(f"Fixing Hours: {fixing_hours}")
print(f"Hourly Rate: ${hourly_rate:.2f}")
print(f"Fixing Cost: ${fixing_cost:.2f}")
print(f"Testing Hours: {testing_hours}")
print(f"Total Development Time: {total_hours} hours")
print(f"Total Estimated Cost: ${total_cost:.2f}")

print(f"Critical Bug: {is_critical}")
print(f"Fixing Hours Over 8: {is_long_fix}")
print(f"Cost Over $1000: {is_expensive}")
print(f"Requires Urgent Attention: {is_urgent}")