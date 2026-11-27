def testFunction(degree_C):
    degree_F = (degree_C * 9/5) + 32
    return degree_F

# print(testFunction(0))
def print_highest_mark(mark):
   print(max(mark))

def heighest_mark(mark):
    return max(mark)    

marks = [100, 80, 70, 60, 50]

print_highest_mark(marks)
max_mark = heighest_mark(marks)
print(max_mark + 5)

# function无. ,method有.
# methods practice....
a = "hello world"
print(a.capitalize())
print(a.upper())
print(a.lower())
print(a.find("world",0,20))
print(a.startswith("hello"))
print(a.endswith("world"))
print(a.split(" "))

b= "afdsgas"
b[0:3]


# --------------------------------------------
# Greet the User by name
# write a python program that asks the user to type their full name (first and last). THe user may type the names in lowercase, uppercase, or ...

# Input
full_name_origin = input("Please enter your full name, first name and last name: ").lower()

split_name = full_name_origin.find(" ")  #print(split_name)
first_name = full_name_origin[0:split_name]
last_name = full_name_origin[split_name+1:]

# Capitalize the first letter and print Hi+...
print("Hi",first_name.capitalize(),last_name.capitalize())
