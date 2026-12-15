class Payment:
    def pay(self,name):
        self.name=name
        print(self.name)
    def pay(self,name,rno=101):
        print(name,rno)

obj=Payment()
obj.pay("John") 
obj.pay("Ram",102)