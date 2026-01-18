cred={"Sunny": "LostFromLight", "Nephis": "ChangingStar"}
name=input("Enter user")
if name in cred:
    password=input("Enter password")
    if cred[name] == password:
        print("Successfully entered")
    else: 
        print("Invalid")
else:
    print("Access Denied")