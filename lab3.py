file = open("example.txt","w")

file.write("hello world")
file.close()

file = open("example.txt","a")
file.write("add text")
file.close()

# file = open("example.txt","r")
# cont = file.read()
# print(cont)
# file.close()

# with file = open("example.txt","r") 
# cont = file.read()
# print(cont)


# import json

# users = {
#     "name" : "uday" , 
#     "age ": 12
# }

# with open("users.json" , "w") as file : 
#     json.dump(users,)


