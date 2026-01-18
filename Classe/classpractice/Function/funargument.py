
def add(*arwgs):
    print(arwgs[3])

add(1,2,3,4,5,6,7,8)

# Qwarwgs
def add(**kwarwgs):
    print(kwarwgs["a"])

add(a=2,b=3,d=4)