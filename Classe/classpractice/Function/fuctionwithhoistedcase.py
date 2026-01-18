def add(a,b):
    print(a+b)

def sub(a,b):
    print(a-b)

def mult(a,b):
    print(a*b)

def div(a,b):
    print(a/b)
def main():
    if user==1:
        add(a,b)
    elif user==2:
        sub(a,b)
    elif user==3:
        mult(a,b)
    elif user==4:
        div(a,b)
    else:
        print("Error!!")
user=int(input("Enter the operator:"))
a=int(input("Enter First number:"))
b=int(input("Enter Second number:"))
main()  

# def add(num1,num2=3):
#     print(num2)

# a=3
# b=4
# add(num2=b,num1=a)