class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LinkedList:
    def __init__(self):
        self.head=None

    def display(self):
        temp=self.head
        while temp is not None:
            print(temp.data,end=" ")
            temp=temp.next
    def insert_at_start(self):
        new_node=Node(40)
        new_node.next=self.head
        self.head=new_node

    def insert_at_end(self,data):
        new_node=Node(data)
        if self.head is None:
            self.head=new_node
            return
        temp=self.head
        while temp.next is not None:
            temp=temp.next
        temp.next=new_node

    def delete_at_start(self):
        if self.head is None:
            print("Linked list is empty")
            return
        print("Deleted element:",self.head.data)
        self.head=self.head.next

            
    def delete_at_end(self):
        if self.head is None:
            print("Linked list is empty")
            return
        if self.head.next is None:
            print("Removed element:",self.head.next.data)
            self.head=None
            return
        temp=self.head
        while temp.next.next is not None:
            temp=temp.next
        print("Removed element:",temp.next.data)
        temp.next=None

    def count_elements(self):
        temp=self.head
        count=0
        while temp is not None:
            count+=1
            temp=temp.next
        return count

    def update(self,old_value,new_value):
        temp=self.head
        while temp is not None:
            if temp.data==old_value:
                temp.data=new_value
                print("Updated Successfully")
                return
            temp=temp.next
l1=LinkedList()
l1.head=Node(10)
second=Node(20)
third=Node(30)
l1.head.next=second
second.next=third
l1.display()
print()
l1.insert_at_start()
l1.display()
print()
l1.insert_at_end(50)
l1.display()
print()
l1.delete_at_start()
l1.display()
l1.delete_at_end()
l1.display()
print()
print(l1.count_elements())
l1.update(20,25)
l1.display()