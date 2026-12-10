class Student:
    def __init__(self,name,rno,dept):
        self.name=name
        self.rno=rno
        self.dept=dept

    def show(self):
        print("---------------------------")
        print("Name:",self.name)
        print("Register no:",self.rno)
        print("Department:",self.dept)

obj1=Student("Narendra",706,"CSIT")
obj2=Student("Sujan",707,"CSE")
obj3=Student("Abhi",502,"MECH")
print("------------------------")
print("----Student Details----")
obj1.show()
obj2.show()
obj3.show()