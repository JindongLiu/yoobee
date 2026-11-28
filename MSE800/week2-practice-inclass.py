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