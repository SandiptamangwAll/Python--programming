# Maximum of Three Numbers
# Write a Python program to find the maximum of three different numbers.

num1=int(input("Enter any number: \t"))
num2=int(input("Enter any number: \t"))
num3=int(input("Enter any number: \t"))

if num1>num2 and num1>num3:
    print(num1, " is maximum")
elif num2>num3 and num2>num1:
    print(f"{num2} is maximum")
else:
    print("num3 is maximum")