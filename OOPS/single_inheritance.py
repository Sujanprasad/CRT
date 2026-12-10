class User:
    def login(self):
        print("Login Suceessful")

class Customer(User):
    def shop(self):
        print("Customer is shopping")

obj=Customer()
obj.login()
obj.shop()