# Grade Calculator
# Write a Python program that calculates the grade based on a given percentage.
# (Example: 80–100 → A, 60–80 → B, and so on. Take percentage as input from the user.)

mark=int(input("Given mark: \t"))
if mark>=40 and mark<60:
    print("C")
elif mark>=60 and mark<80:
    print("B")
elif mark>=80 and mark<=100:
    print("A")
else:
    print("F")