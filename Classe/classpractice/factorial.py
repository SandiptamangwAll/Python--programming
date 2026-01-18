# 2. WAP to take a number 'n' as input, find and display the factorial of 'n'.
fa=int(input("Enther the number: \t"))
fact=1
for i in range(1,fa+1):
    fact=fact*i
print(fact)