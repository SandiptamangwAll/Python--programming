def add():
    a=5
    b=6
    print(a+b)
add()

def sub():
    a=5
    b=2
    print(a-b)
sub()

def mult():
    a=10
    b=10
    print(a*b)
mult()

def div():
    a=50
    b=5
    print(a/b)
div()

user=int(input("Enter any number:"))
if user==1:
    add()
elif user==2:
    sub()
elif user==3:
    mult()
elif user==4:
    div()
else:
    print("Error!!")