inp = input("Enter number: ")

ch = 0

while ch < len(inp):
     large = int(inp[0])
     if large < int(inp[ch]):
        large = int(inp[ch])
     ch += 1
print("largest digit : ", large)