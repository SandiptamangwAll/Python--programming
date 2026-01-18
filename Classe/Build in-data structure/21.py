# Find the second largest element in a list and a tuple.
lis=[1,2,3,4,4,5,6,7,8,9,91,92,95,99]
tup = (23,24,25,26,27,28,29,224)
tuplis = list(tup)
lis.remove(max(lis))
tuplis.remove(max(tuplis))
tup = tuple(tuplis)
print("Second highest in list: ",max(lis))
print("Second highest in tuple: ",max(tup))
