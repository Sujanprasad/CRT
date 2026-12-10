def pow(b,p):
    if b==0:
        return 0
    if p==0:
        return 1
    else:
        return b*pow(b,p-1)

n= int(input("Enter n value:"))
p=int(input("enter p value:"))
print(pow(n,p))