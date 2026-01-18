
while True :
    passwd = input("Enter a Password: ")
    if len(passwd) >= 8:
        if any(char.isdigit() for char in passwd ) :
            print("Password Sucessful")
            break
    