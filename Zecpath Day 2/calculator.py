def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        return "Cannot divide by zero"


print(add(10,5))
print(subtract(10,5))
print(multiply(10,5))
print(divide(10,5))