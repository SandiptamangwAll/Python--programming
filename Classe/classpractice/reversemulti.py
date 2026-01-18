# 3. WAP to display multiplication of a number in reverse order (i.e. 5*10=50 first and 5*1 =5 in last)
multi=int(input("Enter any number: \t"))
for i in range(10,0,-1):
    print(f'{multi} x {i} = {multi*i}')