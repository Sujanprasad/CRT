class Product:
    def __init__(self,price):
        self.__price=price

    def set_price(self,price):
        if price>0:
            self.__price=price
        else:
            print("Invalid Price")

    def get_price(self):
        return self.__price

obj=Product(50000)
print(obj.get_price())
obj.set_price(60000)
print(obj.get_price())
obj.set_price(-1000)
print(obj.get_price())