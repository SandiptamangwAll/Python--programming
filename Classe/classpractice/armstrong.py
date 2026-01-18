a=int(input("Enter any number: \t"))
size=len(str(a))
sum=0
for i in str(a):
    sum=sum+int(i)**size

if a==sum:
    print("arm")
else:
    print("not arm") 