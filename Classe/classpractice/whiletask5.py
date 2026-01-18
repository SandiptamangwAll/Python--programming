# 5. Suppose you have a list of marks obtained by ten students as [60,67,45,87,90,78,84,38,13,56]. 
# A) Find the number of students who scored 60 or more than 60, what will be the total sum of marks obtained by only these students? .
# B) is there any student who scored exactly 13 ? (just yes or no question, no need to count the number of students who scored exactly 13)
mark=[60,67,45,87,90,78,84,38,13,56]
sum=0
count=0
i=0
while i<len(mark):
    if mark[i]>=60:
        count+=1
        sum+=mark[i]
    if mark[i] == 13:
        flag=True
    i+=1

print(f"Total student above 60: {count} \n sum: {sum} \n")
if flag:
    print("Yes, 13 is present")