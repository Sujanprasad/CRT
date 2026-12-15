a=36
b=bin(a)
print(bin(a)[2:])
print(hex(a)[2:])
print(int(b,2))
a=20
b=45
print(a&b)
print(a|b)
print(a^b)
print(a<<3)
print(a>>3)

# n= int(input())
# if n&1:
#     print("Odd")
# else:
#     print("Even")

# Bit Masking
n=5                 # set
n=n|(1<<1)
print(n)

n=n&~(1<<2)         # clear
print(n)

n=5
n=n^(1<<0)          # Toggle
print(n)
n=n^(1<<2)
print(n)

n=n^(1<<3)
print(n)

n=5
for i in range(len(bin(n)[2:])):
    if (n&(1<<i)):
        print(i+1,"th, have permision")