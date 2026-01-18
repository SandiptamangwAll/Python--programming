string = input("Enter a string: \t")
reverse_string = ""
for char in string:
    reverse_string = char + reverse_string

if string == reverse_string:
    print("It is a palindrome")
else:
     print("It is not a palindrome")
