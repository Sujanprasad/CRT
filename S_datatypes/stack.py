# stack=[]

# def push(element):
#     stack.append(element)

# def pop():
#     stack.pop()

# def peek():
#     return stack[-1]

# def size():
#     return len(stack)

# def isfull():
#     pass

# def isempty():
#     return len(stack)==0

# def display():
#     for i in range(len(stack)-1,-1,-1):
#         print(stack[i],end=" ")
#     print()

# print(stack)

# push(10)
# push(20)
# push(30)
# push(40)
# push(50)
# display()
# pop()
# display()
# print(isempty())
# print(peek())
# print(size())

n=int(input("Enter The Size:"))
stack=[0]*n
top=-1


def push(element): 
    global top
    if top == n-1:
        print("Overflow ")
    else:
        top+=1
        stack[top]=element

def pop():
    global top
    if top == -1:
        print("Underflow")
    else:
        print("Removed Element :",stack[top])
        top-=1

def peek():
    global top
    if top == -1:
        print("Undeflow")
    else:
        return stack[top]

def isfull():
    global top
    return top==n-1

def isempty():
    global top
    return top==-1

def size_():
    return top+1

def display():
    for i in range(top,-1,-1):
        print(stack[i],end=" ")
    print()


push(10)
push(20)
display()
print(size_())
print(peek())
print(pop())
print(isempty())
print(isfull(5))
