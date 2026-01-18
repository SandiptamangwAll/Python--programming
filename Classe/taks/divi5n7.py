# 10. Divisibility by 5 and 7
# Write a Python program that checks whether a number is divisible by 5 and 7 using if-else statements.
num=int(input("Enter any number: \t"))
if num%5==0 and num%7==0:
    print(f"the {num} is divisible by both")
elif num%5==0:
    print(f"the {num} is divisible by 5 but not by 7")
elif num%7==0:
    print(f"the {num} is divisible by 7 but not by 5")