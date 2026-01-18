str=input("Enter string")
def length(a):
    count = 0
    vowelslist=[]
    for i in range(len(a)):
        if a[i] in "aeiou":
            count += 1
            vowelslist.append(a[i])
    return vowelslist

print(length(str))

# def add(a):
#     sum=[]
#     for i in a:
#         if i in "aeiou":
#             sum.append(i)
#     return sum

# print(add("this is a function"))