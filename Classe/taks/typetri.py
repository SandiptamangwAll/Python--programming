# Type of Triangle
# Write a Python program that determines the type of a triangle based on its side lengths (equilateral, isosceles, or scalene).

a=float(input("Enter the measurement: \t"))
b=float(input("Enter the measurement: \t"))
c=float(input("Enter the measurement: \t"))

if a==b==c:
    print("Is equilateral triangle")
elif a==b or a==c or b==c:
    print("Is isoceles triangle")
else:
    print("Is scalene triangle")