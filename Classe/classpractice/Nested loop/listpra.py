name=['Sandip','Yunik','Sochan','Anil','Princy','Pratik','Sunny','Athena','Prakriti']
a=[12,54,78,14,5,789,745,35,41,75,145,417,123]

print(name,a)
print(name,a[1])
print(name,a[2:4])
print(name,a[::-2])
print(list(i for i in name),list(i for i in a))
name.sort(), a.sort()
print(name,a)
print(len(name),len(a))
name[0]="Sastri"
name[1]="Kastri"
print(name)