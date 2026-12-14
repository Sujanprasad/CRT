l=[1,2,3,4,5]
print(l)
l[0]=10
print(l)
l=[10,12.67,"DONGA",[1,2,3]]
print(l)
print(l[1:3]) #slicing l[start:stop:step]
print(l[:])
print(l[::-1])
print(l[-3:-1])
print(l[3][::-1])
print(l[-3:-1:-1])
print(l[-3:-1:1])
print(l[3:-1:1])
print(l[3:-1:-1])

#methods
l=[10,20,30,40,50]
l.append(60)
print(l)
l.append([70,80])
print(l)
l.append('ab')
print(l)
l.extend("ab")
print(l)
l.extend([10,20,30])
print(l)
l.insert(0,123)
print(l)
l.insert(3,[123,456,789])
print(l)
l.insert(-1,100)
print(l)

l.remove(100)
print(l)
l.remove(10)
print(l)
l.pop()
print(l)
l.pop(1)
print(l)
print(l.count(10))
l.reverse()
print(l)
print(l.index(123))
print(l)
l.clear()
print(l)

l=[45,63,47,86,9,25,]
l.sort()
print(l)
l.sort(reverse=True)
print(l)

l=[45,63,47,86,9,25,]

x=sorted(l)
print(l)
print(x)

a=[10,20,30]
b=a             #Shallow copy
b.append(40)
print(a)
print(b)
a=[10,20,30]
b=a.copy()      #Deep copy
b.append(40)
print(a)
print(b)

# Built-in functions min(),max(),sum()
# a=list(map(int,input().split()))
# print(a)
# print("Sum:",sum(a))
# print("Max:",max(a))
# print("Min:",min(a))

# n=int(input())
# a=[]
# for i in range(n):
#     a.append(int(input()))
# print(a)

# for i in a:
#     print(i,end=" ")
# print()
# for i in range(len(a)):
#     print(a[i],end=" ")

l=[[1,2,3],[4,5,6],[7,8,9]]
print(l[2][1])
for i in l:
    for j in i:
        print(j, end=" ")
    print()

for i in range(len(l)):
    for j in l[i]:
        print(j,end=" ")
    print()

for i in range(len(l)):
    for j in range(len(l[i])):
        print(l[i][j],end=" ")
    print()


l1=[23,54,6,23,64,86,23]
l1.sort(reverse=True)
print(l1)
print(l1[1])
