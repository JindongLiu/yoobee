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

# formatting
name = "Isabel"
height = 3.1415926
template = "Name: {0}, height :{1:.2f}"
result = template.format(name, height)
print(result)
print("-------------\n")


print(type("C111"[1:]))

# Temperature Converter
#c_or_f_temperate = input("Enter temperature in Celsius or Fahrenheit(start with C or F): ")

# def convert_temperature(c_or_f_temperate)
# print("-------------Convertion Result:-------------")
# if c_or_f_temperate.startswith("F"):
  
#   c_temperature = (int(c_or_f_temperate[1:] )- 32) * 5/9
#   print(f"{c_or_f_temperate} Degrees Fahrenheit is converted to {c_temperature:.2f} Degrees Celsius.")

# elif c_or_f_temperate.startswith("C"):
  
#   f_temperaure = (int(c_or_f_temperate[1:])  * 9/5) + 32
#   print(f"{c_or_f_temperate} Degrees Celsius is converted to {f_temperaure:.2f} Degrees Fahrenheit.")

# else:
   
#    print("Invalid input. Please enter a valid temperature starting with C or F prefix.")

# list1 = [1, 2, 3, 4, 5]
# print(type(list1[0:3]))

## 
strings = ["Hello", "World", "Python", "Programming"]
print("".join(strings))  # Output: Hello World Python Programming
print(" ".join(strings))  # Output: Hello World Python Programming
print("-".join(strings))  # Output: Hello-World-Python-Programming
print(",".join(strings))  # Output: Hello,World,Python,Programming
print("\n",strings)
print(".".join(strings[0:2]))  # Output: HelloWorld

## list methods practice
List1 = [1,2,3,4,5]
List2 = [6.7,8]

List1.append(9)
lsat_item = List1.pop(5)
print(lsat_item)
index =List1.index(3)
count = List1.count(2)
print(f"index of 3 is {index}, count of 2 is {count}")
print(List1)

## Dictionary methods practice
dict1 = {"name": "Alice", "age": 25, "city": "New York"}
print(dict1.get("name"))
print(dict1.get("na1me", "Unknown"))
# dict1.clear()
keys = dict1.keys()
print(keys,type(keys))   
items = dict1.items()
print(items)
values = dic1.values()
