# Create a nested tuple and access inner elements.
tup =((0,1,2,3,4,5,6,7,8,9),(10,11,12,13,14,15,16,17,18,19,20))
for i in range(2):
    for j in range(10):
        print(tup[i][j],end=" ")
    print()