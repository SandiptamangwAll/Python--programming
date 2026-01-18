# Reverse a number (e.g., 12345 → 54321) using a while loop.
n=int(input("Enter a number"))
rev=0
while n>0:
    d=n%10
    rev=rev*10+d
    n//=10
print(rev)