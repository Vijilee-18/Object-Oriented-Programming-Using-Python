'''
self : self refers to the current object of a class .
'''

class Mobile:
    def __init__(self,Brand,Model,Price):
        self.Brand=Brand
        self.Model=Model
        self.Price=Price

    def display_details(self):
        print(f"Mobile Brand : {self.Brand}")
        print(f"Model : {self.Model}")
        print(f"Price : {self.Price}")

    def apply_discount(self,discountPrice):
        self.Price=self.Price-discountPrice
        print(f"After Discount the price is : {self.Price}")

mobile1=Mobile("Samsung","Galaxy S24" ,50000)
mobile1.display_details()
mobile1.apply_discount(5000)
