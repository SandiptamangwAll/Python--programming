num = int(input("Enter a number: "))
i=1
a = 0 
b = 1

while i <= num:
    print(a, end=" ")
    temp = a
    a = b 
    b = temp + b
    i +=1
    
