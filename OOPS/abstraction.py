#Without Abstraction
class Order:
    def __check_stock(self):
        print("Checking stock availability...")

    def __payment_confirmation(self):
        print("Payment confirmed.")

    def __update_inventory(self):
        print("Updating inventory...")

    def __generate_invoice(self):
        print("Generating invoice...")

    def place_order(self):
        self.__check_stock()
        self.__payment_confirmation()
        self.__update_inventory()
        self.__generate_invoice()
        print("Order placed successfully!")

order=Order()
order.place_order()