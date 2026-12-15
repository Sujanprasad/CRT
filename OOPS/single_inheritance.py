class User:
    def login(self):
        print("Login Successful")

class Customer(User):
    def shop(self):
        print("Customer is shopping")

obj=Customer()
obj.login()
obj.shop()