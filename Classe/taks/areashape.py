# Area of Shapes
# Write a Python program that calculates the area of a shape based on user input.
# (Supported shapes: “circle”, “rectangle”. If the input is invalid, display “Invalid choice.”
choose=input("C for circle R for rectriangle: \t").upper()
if choose=="C":
    radius=float(input("Enter the radius"))
    area=3.14*radius
    print(area)
elif choose=="R":
    length=int(input("Enter length" ))
    breadth=int(input("Enter breadth"))
    area=length*breadth
    print(area)
else:
    print("Ivalid choice!!")