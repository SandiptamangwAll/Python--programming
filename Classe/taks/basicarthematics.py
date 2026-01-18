num1=int(input("Enter first number: \t"))
num2=int(input("Enter second number: \t"))
sum=num1+num2
if num1>num2:
    sub=num1-num2
else:
    sub=num2-num1
mult=num1*num2
divi=num1/num2
print(f"""
      sum of two numbers is {sum}
      substraction of two numbers is {sub}
      multiplication of two number is {mult}
      division of two numbers is {divi}
      """)