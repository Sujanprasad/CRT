l=[13,10,45,15,18,7,14]
print(l)
for  i in range(len(l)):
    swapped = False
    for j in range(len(l)-i-1):
         if l[j] > l[j + 1]:
                l[j], l[j + 1] = l[j + 1], l[j]
                swapped = True
    if not swapped:
        break

print(l)