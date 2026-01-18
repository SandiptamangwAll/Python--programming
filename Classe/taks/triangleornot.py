a=int(input("Enter the length of 1st side of triangle: \t"))
b=int(input("Enter the length of 2st side of triangle: \t"))
c=int(input("Enter the length of 3st side of triangle: \t"))
if a+b>c and a+c>b and b+c>a:
    print("It is a triangle!")
    if a==b==c:
        print("It is an equilateral trianlge.")
    elif a==b or b==c or a==c:
        print("It is a isosceles triangle.")
    else:
        print("It is a scalene triangle.")
else:
    print("It can't form a triangle.")