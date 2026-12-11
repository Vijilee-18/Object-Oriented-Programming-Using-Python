'''
__init__() is a Constructor that is called automatically when an object is created . 
It is Used to Initialize object attributes and can accept parameter.
self : This Parameter Holds the Object that has been Created .
'''

class Student:
    def __init__(self):
        print(f"Student Obejct : {self} has been Created ")

s1=Student()
s2=Student()

class BankAccount:
    def __init__(self,accountHolderName,accountNumber,initialBalance):
        self.accountHolderName=accountHolderName
        self.accountNumber=accountNumber
        self.initialBalance=initialBalance

    def display_account(self):
        print(f"Account Holder : {self.accountHolderName}")
        print(f"Account Number : {self.accountNumber}")
        print(f"Balance : {self.initialBalance}")

user1=BankAccount("Arun",1001,5000)
user2=BankAccount("Rahul",1002,10000)

user1.display_account()
user2.display_account()