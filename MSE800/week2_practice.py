# --------------------------------------------
# Greet the User by name
# write a python program that asks the user to type their full name (first and last). THe user may type the names in lowercase, uppercase, or ...

def greet_user():
    full_name_origin = input("Please enter your full name, first name and last name: ").lower()
    
    split_name = full_name_origin.find(" ")  #print(split_name)
    first_name = full_name_origin[0:split_name]
    last_name = full_name_origin[split_name+1:]

    # Capitalize the first letter and print Hi+...
    print("Hi", first_name.capitalize(), last_name.capitalize())

greet_user()
