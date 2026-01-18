# 1. WAP to find the sum of first 'n' natural numbers. take 'n' as input.
num=int(input("Enter any number: \t"))
chr=1
sum=0
while chr < num:
    sum+=chr
    chr +=1
    print(sum)