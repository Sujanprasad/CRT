l = [13, 10, 45, 15, 18, 7, 14]
print(l)

for i in range(len(l) - 1):
    min = i
    for j in range(i + 1, len(l)):
        if l[j] < l[min]:
            min = j

    l[i], l[min] = l[min], l[i]

print(l)
