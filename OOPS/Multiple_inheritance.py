class Parent_A:
    def display(self):
        print("This is from the Parent_A class.")

class Parent_B:
    def show(self):
        print("This is  from the Parent_B class.")

class Child(Parent_A, Parent_B):
    def visualize(self):
        print("This is from the Child class.")

obj=Child()
obj.display()
obj.show()
obj.visualize()