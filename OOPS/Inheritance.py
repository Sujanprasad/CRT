class User:
    def __init__(self,name,mail_id,):
        self.name=name
        self.mail_id=mail_id

    def login(self):
        print("---------------------------")
        print("Name:",self.name)
        print("Mail ID:",self.mail_id)
        print("---------------------------")
        print(f"User {self.name} has logged in successfully.")

    def logout(self):
        print("---------------------------")
        print(f"User {self.name} has logged out successfully.")

class Admin(User):
    def show_admin_details(self):
        print("---------------------------")
        print("Admin Name:",self.name)
        print("Admin Mail ID:",self.mail_id)

    def manage_users(self):
        print("---------------------------")
        print("Admin is managing users.")

    def remove_products(self):
        print("---------------------------")
        print("Admin has removed products from the system.")

class Seller(User):

    def show_seller_details(self):
        print("---------------------------")
        print("Seller Name:",self.name)
        print("Seller Mail ID:",self.mail_id)

    def manage_products(self):
        print("---------------------------")
        print("Seller is managing products.")

    def add_product(self, product_name):
        print("---------------------------")
        print(f"Seller has added a new product: {product_name}")

class Customer(User):
    
    def show_customer_details(self):
        print("---------------------------")
        print("Customer Name:",self.name)
        print("Customer Mail ID:",self.mail_id)

    def place_order(self ):
        print("---------------------------")
        print(f"Customer has placed Order successfully.")

    def view_order(self):
        print("---------------------------")
        print(f"Customer is viewing their order details.")

admin=Admin("John Doe","john.doe@example.com")
admin.login()
admin.show_admin_details()
admin.manage_users()
admin.logout()

seller=Seller("Jane Smith","jane.smith@example.com")
seller.login()
seller.show_seller_details()
seller.manage_products()
seller.add_product("New Product")
seller.logout()

customer=Customer("Alice Johnson","alice.johnson@example.com")
customer.login()
customer.show_customer_details()
customer.place_order()
customer.view_order()
customer.logout()

    
        