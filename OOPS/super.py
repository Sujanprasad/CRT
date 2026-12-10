class User:
    def __init__(self,name,rollno):
        self.name=name
        self.rollno=rollno  

class Student(User):
    def __init__(self, name, rollno,marks):
        super().__init__(name, rollno)
        self.marks=marks

    def display(self):
        print("---------------------------")
        print("Student Name:",self.name)
        print("Student Roll No:",self.rollno)
        print("Student Marks:",self.marks)

obj=Student("John", 101, 95)
obj.display()