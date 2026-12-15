class Product:
    delivary_charge=50

    def __init__(self,name,price):
        self.name=name
        self.price=price

    @classmethod
    def update_delivary_charge(cls,new_price):
        cls.delivary_charge=new_price

    def display(self):
        print(self.name,self.price,self.delivary_charge)

    @staticmethod
    def calculate_discount(price,discount):
        price-=price *(discount/100)
        return price

obj=Product("Laptop",80000)
obj1=Product("Mobile",20000)
obj.display()   
obj1.display() 
Product.update_delivary_charge(100)
print("After Updating Delivary Charges:")
obj.display()
obj1.display()
print("Discount:",Product.calculate_discount(10000,10))