'''
Instance Method : These are Methods that works with data of particular object's .
                  it uses self as a parameter .

Class Method : These are Methods that works with class level data rather than that of a particular object .
                it uses @classmethod as a decorator and cls as the first parameter .

Static Method : These are Methods that doesn't work's with neither object data nor class data , its simply a method for a specific task inside a class .
                It uses @staticmethod as a decorator . Dosen't use any first parameter rather than argument's .
'''

class BankAccount:
    bank_name="SBI"

    def __init__(self,accountHolder,accountBalance):
        self.accountHolder=accountHolder
        self.accountBalance=accountBalance

    # Instance Method 
    def display_details(self):
        print(f"Account Holder : {self.accountHolder}")
        print(f"Account Balance : {self.accountBalance}")

    #Class Method 
    @classmethod
    def change_bank_name(cls):
        cls.bank_name="HDFC"
        print(f"New Bank Name :{cls.bank_name}")

    #Static Method
    @staticmethod
    def is_valid_balance(accountBalance):
        if accountBalance>0:
            print("Balance is Greater than zero")
        else:
            print("Balance is less than zero ")

b1=BankAccount("VGK",10000)
b1.display_details()

BankAccount.change_bank_name()
BankAccount.is_valid_balance(0)