#Simple Calculator
num1=float(input("Enter your first number: \t"))
num2=float(input("Enter your second number: \t"))

def add(a,b):
    return a+b

def substract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b == 0:  
        return "Error: Cannot be divided by zero"
    return a/b

print("Simple calculator")
print("Choose option: +, -, *, /")

op=input("Enter operation: \t") 
if op =="+":
    print("Result:", add(num1, num2))
elif op =="-":
    print("Result:", substract(num1, num2))
elif op =="*":
    print("Result:", multiply(num1, num2))
elif op =="/":
    print("Result:", divide(num1, num2))
else:
    print("Invalid operation")