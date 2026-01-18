# 6. WAP to find the sum of all the digits of a number enter by the user (23189 ==> 2+3+1+8+9 ==> 23)
# question: let a=[15,17,19,30,7]. find the maximum number of that list without using built in function of list.
n=input("Enter a any number: \t")
ch=0
sum=0
while ch<len(n):
    sum=sum+int(n[ch])
    ch+=1
print("sum=", sum)

a = [15, 17, 19, 30, 7]

i = 0
max_num = a[0]

while i < len(a):
    if a[i] > max_num:
        max_num = a[i]
    i += 1

print("Maximum number:", max_num)