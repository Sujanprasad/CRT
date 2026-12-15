# l=[35,18,8,66,45,7]

# t=66

l=list(map(int,input("Enter array values:").split()))
t=int(input("Enter target:"))

def linear_search(nums,t):
    for i in range(len(nums)):
        if nums[i]==t:
            return i

    return -1

result=linear_search(l,t)
if result==-1:
    print("Element not Found")
else:
    print("Element Found")



is_found=False


for i in l:
    if i==t:
        a=l.index(i)
        is_found=True
        break


if is_found:
    print("Elememt found in array at index:",a)
else:
    print("Element %d not  Found in array"%(t))

