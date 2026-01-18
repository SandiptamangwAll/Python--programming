# cred={"user1":"password","user2":"password1"}
# username=input("Enter the username:")
# if username in cred.keys():
#     password=input("Enter the pasword:")
#     if password==cred[username]:
#         print("Welcome to Softwarica College")
#     else:
#         print("Invalid user id")
# else:
#     print("Access Denied")

cred={}
while True:
    print("""
          Enter the number you want to do:
          1: Register
          2: Login
          3: Exit
          """)
    selection=int(input("Enter the number from above option: "))
    if selection==1:
        username=input("Enter the username: ")
        password=input("Enter the password: ")
        cred[username]=password
        print("User registered")
    elif selection==2:
        user=input("Enter the username: ")
        if username in cred.keys():
            password=input("Enter the password: ")
            if password==cred[username]:
                print("""Welcome to Softwarica College:
                      happy access
                      """)
                break
            else:
                print("Invalid password")
        else:
            print("User not found")
    elif selection==3:
        print("Logging out from the system!!")
        break
    else:
        print("Invalid selection")