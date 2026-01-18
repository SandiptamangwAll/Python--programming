# Count frequency of each character in a string
s = input("Enter word: ")
alwords = ""

for y in range(len(s)):
    if s[y] not in alwords:
        count = 0
        for j in range(len(s)):
            if s[y] == s[j]:
                count += 1
        print(f"{s[y]} : {count}")
        alwords += s[y]
