# 9. Temperature Converter
# Write a Python program that converts temperature between Celsius and Fahrenheit based on user choice.
# (Prompt: “Enter 1 to convert Celsius to Fahrenheit, Enter 2 for Fahrenheit to Celsius.”)

heat=float(input("Enter the Celsius for 1: \nEnter the Fahrenheit for 2: \n choose 1 or 2: \t"))
if heat==1:
    C=float(input("Enter the celsius \t"))
    F=(9/5*C)+32
    print(F)
elif heat==2:
    F=float(input("Enter the fahrenheit \t"))
    C=(5/9*F)-32
    print(C)
else:
    print("Invalid !!")