
l=list(map(int,input("Enter array values:").split()))
t=int(input("Enter target:"))

def binary_search( nums, target):
        low=0
        high=len(nums)-1
       
        while low<=high:
            mid=(low+high)//2
            if(nums[mid]==target):
                return mid
            elif(target>nums[mid]):
                low=mid+1
            else:
                high=mid-1
        
        return -1


result=binary_search(l,t)
if result==-1:
    print("Element not Found")
else:
    print("Element Found at index:",result)

def r_search(nums,t,low,high):
    while low<=high:
          mid=(low+high)//2
          if t==nums[mid]:
            return mid
          elif(t>nums[mid]):
            return r_search(nums,t,mid+1,high)
          else:
            return r_search(nums,t,low,mid-1)
    return -1

result=r_search(l,t,low=0,high=len(l)-1)
if result==-1:
    print("Element not Found")
else:
    print("Element Found at index:",result)

    