class Product:
    def __init__(self, name, price,rating):
        self.name = name
        self.price = price
        self.rating = rating

    def display(self):
        
        print("Product Name:",self.name)
        print("Product Price:",self.price)
        print("Product Rating:",self.rating)
        print()
obj1=Product("Shoe",1000,4.5)
obj2=Product("Fashion",1500,3.7)
obj3=Product("Laptop",80000,4.2)

obj1.display()
obj2.display()
obj3.display()