# Check whether an element exists in a list and a tuple.
a=['a','b','c','d','e','f']
b=('12','3','4','5','6','7','8')
n=input("Enter an element to checker if it is present?:")
if n in a:
    print("Yes it exist in list")
else:
    print("It doesn't exist in list")
if n in b:
    print("Yes it exist in tuple")
else:
    print("It doesn't exist in tuple")