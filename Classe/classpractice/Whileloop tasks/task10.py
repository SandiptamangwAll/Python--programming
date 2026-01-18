
inp = int(input("Enter a number: "))

temp = inp
reverse = 0
while temp != 0:
    reverse = reverse * 10 + temp % 10
    temp //= 10
    
if inp == reverse:
    print("Number iS palindrome")
else:
    print("Number is not palindrome")