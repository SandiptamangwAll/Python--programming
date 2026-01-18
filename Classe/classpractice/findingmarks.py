# 5. Suppose you have a list of marks obtained by ten students as [60,67,45,87,90,78,84,38,13,56]. 
# A) Find the number of students who scored 60 or more than 60, what will be the total sum of marks obtained by only these students? . 
# B) is there any student who scored exactly 13 ? (just yes or no question, no need to count the number of students who scored exactly 13)
marks=[60,67,45,87,90,78,84,38,13,56]
count=0
sum=0
is13=False
for i in marks:
    
    if i>=60:
        count+=1
        sum=sum+i
    elif i==13:
            is13=True
    print(sum)
print(count)
if is13:
    print("Yes")
else:
    print("No")