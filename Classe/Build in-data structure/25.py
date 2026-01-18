# Create a list and tuple of squares from 1 to n
n = int(input("Enter number: "))
a=0
lis=[]
for i in range(1,n+1):
    a = i*i
    lis.append(a)
print(lis)
tup = tuple(lis)
print(tup)