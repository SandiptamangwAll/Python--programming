# Replace the last element of a tuple.
b=(1,2,3,1,1,4,5,5,7,1,5,6,5)
l=list(b)
l[-1]= 10
new_tuple = tuple(l)
print("New tuple:", new_tuple)