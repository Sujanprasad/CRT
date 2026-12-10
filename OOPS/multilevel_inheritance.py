class GrandParent:
    def display(self):
        print("This is the GrandParent class.")

class Parent(GrandParent):
    def show(self):
        print("This is the Parent class.")

class Child(Parent):
    def visualize(self):
        print("This is the Child class.")

obj=Child()
obj.display()
obj.show()
obj.visualize()