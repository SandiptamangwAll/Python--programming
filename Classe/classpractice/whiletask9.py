# 9. WAP to check whether a number enter by the user is Armstrong or not.
num = int(input("Enter a number: "))

original = num
sum = 0
order = len(str(num))

temp = num
while temp > 0:
    digit = temp % 10
    sum += digit ** order
    temp //= 10

if sum == original:
    print(f"{original} is an Armstrong number")
else:
    print(f"{original} is not an Armstrong number")