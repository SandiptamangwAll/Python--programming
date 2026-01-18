# 4. WAP to display  and count the numbers of vowels in a string entered by the user
str=input("Enter a string: \t")
i=0
sum=0
vowl='aeiou'
while i<len(str):
    if str[i] in vowl:
        sum+=1
    i+=1
print("Total vowels:", sum)