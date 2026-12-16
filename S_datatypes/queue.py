q = [0] * 5
r = -1
f = -1


def enqueue(e):
    global f, r
    if r == 4:
        print("Overflow")
    elif f == -1:
        f = 0
        r = 0
        q[r] = e
    else:
        r = r + 1
        q[r] = e


def dequeue():
    global f, r
    if f == -1 and r == -1:
        print("Underflow")
    else:
        removed = q[f]
        if f == r:
            f = -1
            r = -1
        else:
            f = f + 1
        return removed


def peek():
    if f == -1:
        print("Queue is empty")
    else:
        return q[f]


def size_():
    if f == -1 and r == -1:
        return 0
    return r - f + 1


def isfull():
    return r == 4


def isempty():
    return f == -1 and r == -1


def display():
    if f == -1:
        print("Queue is empty")
    else:
        for i in range(f, r + 1):
            print(q[i])


enqueue(10)
enqueue(20)
enqueue(30)
display()
dequeue()
display()