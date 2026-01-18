# Write a program where the inner loop stops when j == 2.
for i in range(5):
    for j in range(5):
        if j == 2:
            break 
        print(i,j)
    