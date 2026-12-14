d={ 
    "name":"sujan",
    "rollno":707,
    "marks":90.9
}
print(d)
print(d["name"])
print(d.get("name"))
print(d.get("age","abhi"))

d["age"]=19
d["marks"]=100
print(d)

#methods
print(d.keys())
print(d.values())
print(d.items())

for k,v in d.items():
    print(k,":",v)

for i in d:
    print(i)

for i in d.values():
    print(i)

# Nested dictionaries
a={
    101:{"name":"sujan","roll":707,"marks":90},
    102:{"name":"Donga","roll":703,"marks":99},
    103:{"name":"Nimma","roll":706,"marks":95}
}

print(a[101]["name"])
print(a[102]["roll"])
print(a[103]["marks"])

print(a[102])
a[102]["age"]=25
print(a[102])
print(a[102]["age"])

for k,v in a.items():
    print(k,v)

s={1:"one",2:"two",3:"three"}
print(list(s))
print(list(s.keys()))
print(list(s.values()))
print((list(s.items())))

l1=[1,2,3,4,5,]
l2=[1,4,9,16,25,36,49]

d=dict(zip(l1,l2))
print(d)