#With Abstraction
from abc import ABC,abstractmethod

class Order(ABC):
    @abstractmethod
    def check_stock(self):
        pass
    @abstractmethod
    def payment_confirmation(self):
       pass

    def update_inventary(self):
        print("Updating inventory...")

    def generate_invoice(self):
        print("Generating invoice...")

    def place_order(self):
        self.check_stock()
        self.payment_confirmation()
        self.update_inventary()
        self.generate_invoice()
        print("Order placed successfully!")


class PlaceOrder(Order):
    def check_stock(self):
        print("Checking stock availability...")

    def payment_confirmation(self):
        print("Confirming payment...")

order=PlaceOrder()
order.place_order()