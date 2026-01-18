# Print only even numbers from a list and a tuple.
a=[8,32,5,1,6,7,2,8,4]
b=(12,5,6,8,21,4,8,7,9,15)
print("Even numbers in list:")
for i in a:
    if i%2 == 0:
        print(i)
print("Even numbers in tuple:")
for i in b:
    if i%2 == 0:
        print(i)
