# 7. WAP to check whether a number enter by the user is Prime or Not
n=int(input("Enter any number: \t"))

flag=0
ch=2
while ch<n:
    if n%ch==0:
        flag=1
        break
    ch+=1
if flag==0:
    print("prime number")
else:
    print("Not a prime number")
