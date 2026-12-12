'''
Instance Variable : Instance Variables are Variable that belong to Individual Objects .Each Object can have different values .
Class Variable : Class Variables are Variables defined directly inside a class but outside its method . 
                 They Represent informations shared by objects of that class.
'''

class Car:
    brand="Toyota" #Class Variable

    def __init__(self,model,price,year):
        self.model=model #Instance Variables 
        self.price=price
        self.year=year

    def display_details(self):
        print(f"Brand :{self.brand}")
        print(f"Model : {self.model}")
        print(f"Price :{self.price}")
        print(f"Year : {self.year}")


carA=Car(2017,250000,2022)
carA.display_details()
    