sent="this is a para graph"
words=sent.split()
longest=""
for i in words:
    if len(i)>len(longest):
        longest=i
print(longest)