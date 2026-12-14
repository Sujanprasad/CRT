t=(10, "hello", 3.14)
a=(10,20,30,10)
print(a)
print(t)

# a[0]=40       #throws error cause tuple is imutable
# print(a)

print(t[0])
print(t[2])
# print(t[3]) #IndexError: tuple index out of range
print(t[:4])   # dosn't throw error

a=(40)
print(a,type(a))
a=(50,)
print(a,type(a))
a=10,20,30
print(a,type(a))

#methods
a=(10,20,30,10)

print(len(a))
print(sum(a))
print(max(a))
print(min(a))
print(a.count(10))
print(a.index(20))

a=(10,20,[1,2])
a[2].append(3)
print(a)

a=list(a)
print(a,type(a))
a=tuple(a)
print(a,type(a))