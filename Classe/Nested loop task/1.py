# Print a multiplication table from 1 to 4     
for i in range(1, 5):
    print(f"Table of {i}")
    for j in range(1, 11):
        print(f"{i} x {j} = {i*j}")
    print()