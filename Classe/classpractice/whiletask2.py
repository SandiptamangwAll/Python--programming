# 2. WAP to take a number 'n' as input, find and display the factorial of 'n'.
fa=int(input("Enter any number: \t"))
fact=1
i=1
while i<=fa:
    fact*=i
    i+=1
print("Factorial=", fact)