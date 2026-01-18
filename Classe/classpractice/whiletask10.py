# 10. WAP to take a sentence as input , display the longest word of that sentence.
sentence = input("Enter a sentence: ")
words = sentence.split()       

i = 0
longest = ""

while i < len(words):
    if len(words[i]) > len(longest):
        longest = words[i]
    i += 1

print("Longest word:", longest)