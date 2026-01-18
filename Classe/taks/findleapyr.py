# Leap Year Checker
# Write a Python program that checks whether a given year (e.g., 2003, 2004) is a leap year.
 
year=int(input("Enter the year: \t"))
if year%400==0 and year%100==0:
    print("The year is leap year")
elif year%4 == 0:
    print("The year is leap year")
else:
    print("The year is not leap year") 