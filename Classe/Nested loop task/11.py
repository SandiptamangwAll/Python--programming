# Sort the list     
# arr = [3, 1, 4, 2] 
# ans==[1,2,3,4]
arr = [3, 1, 4, 2] 

for i in range(len(arr)):
    for j in range(len(arr)):
        if arr[i] < arr[j]:
            arr[i], arr[j] = arr[j],arr[i]
print(arr)