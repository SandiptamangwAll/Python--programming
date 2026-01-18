# 6. WAP to find the sum of all the digits of a number enter by the user (23189 ==> 2+3+1+8+9 ==> 23)
# question: let a=[15,17,19,30,7]. find the maximum number of that list without using built in function of list.
num=input("Enter any number: \t")
sum=0
for i in num:
    sum=sum+int(i)
print(sum)

a=[15,17,19,30,7]
max=a[0]
for ma in a:
    if ma>max:
        max=ma
print(max)
