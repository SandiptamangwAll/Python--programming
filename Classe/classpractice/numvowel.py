# 4. WAP to display  and count the numbers of vowels in a string entered by the user
vow=input("Enter any string: \t")
count=0
for i in vow:
    if i in "aeiou":
        count+=1

print(count)    