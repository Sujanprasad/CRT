class A:
    def display(self):
        print("Class A")

class B(A):
    def show(self):
        print("Class B")

class C(A):
    def visualize(self):
        print("Class C")

class D(B,C):
    def showcase(self):
        print("Class D")

obj=D()
obj.display()
obj.show()
obj.visualize() 
obj.showcase()