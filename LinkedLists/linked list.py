class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def display(self):
        temp = self.head
        while temp is not None:
            print(temp.data, end="->")
            temp = temp.next
        print("None")
    def insert_beginning(self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
    def insert_end(self,data):
        new_node = Node(data)
        
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        temp.next = new_node
    def insert_position(self,data,pos):
        new_node = Node(data)
        if pos<1:
            print("Invalid Position")
            return
        if pos==1:
            self.insert_beginning(data)
            return
        temp = self.head
        for i in range(pos-2):
            if temp is None:
                print("Invalid Position")
                return
        new_node.next = temp.next
        temp.next = new_node
    def delete_beginning(self):
        if self.head is None:
            print("Linked list is empty")
            return
        deleted = self.head.data
        self.head = self.head.next
        print("Deleted element:", deleted)
    def delete_end(self):
        if self.head is None:
            print("Linked list is empty")
            return
        if self.head.next is None:
            print("Deleted element:", self.head.data)
            self.head = None
            return

        temp = self.head
        while temp.next.next is not None:
            temp = temp.next
        print("Deleted element:", temp.next.data)
        temp.next = None
    def delete_position(self, pos):
        if pos < 1 or self.head is None:
            print("Invalid position or empty list")
            return
        if pos == 1:
            self.delete_beginning()
            return
        temp = self.head
        for i in range(pos - 2):
            if temp is None:
                print("Invalid position")
                return
            temp = temp.next
        if temp is None or temp.next is None:
            print("Invalid position")
            return
        print("Deleted element:", temp.next.data)
        temp.next = temp.next.next
    def search(self, key):
        temp = self.head
        pos = 1
        while temp is not None:
            if temp.data == key:
                print("Element found at position:", pos)
                return
            temp = temp.next
            pos += 1
        print("Element not found")
    def count_nodes(self):
        temp = self.head
        count = 0
        while temp is not None:
            count += 1
            temp = temp.next
        return count
    def update(self, old_value, new_value):
        temp = self.head
        while temp is not None:
            if temp.data == old_value:
                temp.data = new_value
                print("Updated successfully")
                return
            temp = temp.next
        print("Element not found")
    def reverse(self):
        prev = None
        curr = self.head
        while curr is not None:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        self.head = prev

        

l1 = LinkedList()

l1.head = Node(10)
second = Node(20)
third = Node(30)

l1.head.next = second
second.next = third

print(l1.head.data)
print(l1.head.next.data)
print(l1.head.next.next.data)

l1.display()
l1.insert_beginning(40)
l1.insert_beginning(50)
l1.insert_beginning(60)

l1.display()
l1.insert_end(70)
l1.insert_end(80)
l1.insert_end(90)
l1.display()

l1.insert_position(100,3)
l1.insert_position(101,1)
l1.display()

l1.delete_beginning()
l1.display()

l1.delete_end()
l1.display()

l1.delete_position(3)
l1.display()

l1.search(20)
l1.search(50)

print(l1.count_nodes())

l1.update(60,65)
l1.display()

l1.reverse()
l1.display()