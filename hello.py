#returning function with parameter
def greet(name):
    mess = f"hello,{name}"
    return mess
message = greet("alex")
print(message)

#with parameter 
def add(a,b):
    c=a+b
    return c
result=add(6,9)
print(result)

res1=add(66,3)
print(res1)

#without parameter
def function():
    print("1st function")
function()

