# Create a nested list and print all elements.
a=[[1,3], [2,4], [5, 7], [4, 6], [8, 10]]
for i in a:
    for j in i:
        print(j, end=" ")