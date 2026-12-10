from abc import ABC,abstractmethod

class Order(ABC):
    @abstractmethod
    def check_stock(self):
        pass

    def payment_confirmation(self):
        print("Payment confirmed.")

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

    
order=Order()
order.place_order()