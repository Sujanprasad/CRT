a={10,20,30,40}
print(a)
a={10,10,20,20,30,30}
print(a)
print(a)
#print(a[0]) #throws error
a={10,20.123,"DONGA"}
print(a)
print(a)

#Methods
a={10,20,30,40,50,90}
a.add(60)
print(a)
a.update([70,80])
print(a)
a.remove(70)
print(a)
a.discard(60)
print(a)
a.pop()
print(a)
print(sorted(a))

#mathematical operations
a={10,20,30,40}
b={30,40,50,60}
print(sorted(a.union(b)))           #union
print(a.intersection(b))            #intersection
print(a.difference(b))              #a-b
print(b.difference(a))              #b-a
print(a.symmetric_difference(b))    #a^b
print(sorted(a|b))                  #union
print(a&b)                          #intersection
print(a-b)                          #a-b
print(b-a)                          #b-a
print(a^b)                          #a^b

a={10,20,30}
b={10,20,30,40,50,60}
c={40,50,60}
print(a.issubset(b))
print(b.issuperset(a))
print(a.isdisjoint(c))              #NO common elements


a={i for i in range(1,11) if i%2==0 }
print(a)

l1=[10,20,30,40]
l2=[20,60,80,40,90]

print(sorted(set(l1).intersection(set(l2))))

