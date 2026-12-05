# print("THIS CODE IS ABOUT DATA TYPE")

# list1 = [10,20,30,40,50]
# print(list1)

# # Slicing
# print(list1[:2])
# print(list1[2:])
# print(list1[1:4])

# # list functions
# print(len(list1))
# print(max(list1))
# print(min(list1))
# print(sum(list1))

# strings = ["Hello","World","Python"]
# print(strings)
# print(''.join(strings))
# print('-'.join(strings))
# print('\r'.join(strings))
# print('\\'.join(strings))
# print('\\\\'.join(strings))


# print(strings.append("java"),strings)
# print(strings[2])
# print(strings.index("java"))
# print(strings.reverse(),strings)

# print(strings.sort(),strings)
# print(strings.insert(0,"FirstInsert"),strings)

# print(strings)

# color_turple = ("purple","turquoise","blue")
# print(color_turple)

# # Dictionary
# my_dict = {"name":"Bob","age":20,"gender":"male","name":"Bob2"}
# print(my_dict)
# print(my_dict["name"])
# print("\n")
# if "age" in my_dict:
#     print("age is in the dictionary")
# print("\n")
# my_dict["new_key"] = "new_value"
# print(my_dict)

# # my_dict.pop("new_key")
# # print(my_dict)
# del my_dict["new_key"]
# print(my_dict)

# # my_dict.clear()
# # print(my_dict)

# print(my_dict.get("name"))
# print(my_dict.get("name22","Key not found!!!"))

# print("\n")
# print(my_dict.keys())
# print(my_dict.values())
# print(my_dict.items())  
# print(str(my_dict.items()))


data = open("C:\\Users\\13309\\Desktop\\cover letter -JindongLiu.txt")
for line in data:
    print(line[0:-1])
data.close()

# lines = data.readlines()
# for line in lines:
#     print(line[0:-1])

# print(data.read())

print("---")
data = open("C:\\Users\\13309\\Desktop\\cover letter -JindongLiu.txt")
print(data)
data.close()