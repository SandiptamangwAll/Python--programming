# Check if a number is a palindrome using a while loop.
n = int(input("Enter the number of terms: "))

n1 = 0
n2 = 1
count = 0

if n <= 0:
    print("Please enter a positive integer")
elif n == 1:
    print("Fibonacci series up to", n, "term:")
    print(n1)
else:
    print("Fibonacci series up to", n, "terms:")
    while count < n:
        print(n1, end=" ")
        nth = n1 + n2
        n1 = n2
        n2 = nth
        count += 1      