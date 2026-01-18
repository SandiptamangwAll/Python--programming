# Determine Season by Month
# Given the following month-to-season mapping:
# Spring = ["March", "April", "May"]
# Summer = ["June", "July", "August"]
# Autumn = ["September", "October", "November"]
# Winter = ["December", "January", "February"]

month=input("Any month of the year: \t").capitalize()
Spring = ["March", "April", "May"]
Summer = ["June", "July", "August"]
Autumn = ["September", "October", "November"]
Winter = ["December", "January", "February"]

if month in Spring:
    print("The month is spring")
elif month in Summer:
    print("The month is summer")
elif month in Autumn:
    print("The month is autumn")
elif month in Winter:
    print("The month is winter")
else:
    print("Enter valid month")