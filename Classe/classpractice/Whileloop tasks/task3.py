# Ask the user to enter a number repeatedly until they enter 0, then stop.
# while True:
#     number = int(input("Enter a number (0 to stop): "))
#     if number == 0:
#         print("Goodbye!")
#         break
#     print(f"You entered: {number}")

n=int(input("Enter any number:"))
while n!=0:
    n=int(input("Enter a number again:"))
print("Stop")