# 1. WAP to find the sum of first 'n' natural numbers. take 'n' as input.
n=int(input("Enter the number: \t"))
sum=0
for i in range(1,n+1):
    sum+=i

print(sum)