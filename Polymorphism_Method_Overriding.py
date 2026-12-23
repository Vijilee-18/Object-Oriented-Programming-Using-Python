'''
Method Overriding happens when a child class provide its own implementation of a method that is already defined in its parent class .
'''

#Payment Processing System 

'''
Problem Description : 
When a customer purchases a product, they can choose different payment methods:
- Credit Card
- UPI
- Net Banking
Every payment method has a common operation: process_payment().

However, the way each payment method processes a transaction is different.

This is where Method Overriding becomes useful.
'''

#Parent Class
class Payment:

    payment_status="Pending"

    def __init__(self,amount,transaction_id):
        self.amount=amount
        self.transaction_id=transaction_id

    def display_payment_details(self):
        print(f"Amount : {self.amount}")
        print(f"Transaction ID : {self.transaction_id}")

    def process_payment(self):
        print("Processing generic payment...")

#Child Class 1 
class CreditCardPayment(Payment):
    def __init__(self,amount,transaction_id,card_holder,card_number):
        super().__init__(amount,transaction_id)
        self.card_holder=card_holder
        self.card_number=card_number

    def display_payment_details(self):
        super().display_payment_details()
        print(f"Card Holder Name : {self.card_holder}")
        print(f"Card Number : {self.card_number[-4:]}")

    def process_payment(self):
        print("Credit Card Payment is being processed")
        print(f"Card Holder Name : {self.card_holder}")
        print(f"Payment Amount : {self.amount}")
        print("Transaction Completed ...")
        self.payment_status="Successful"

#Child class 2
class UPIPayment(Payment):
    def __init__(self,amount,transaction_id,upi_id):
        super().__init__(amount,transaction_id)
        self.upi_id=upi_id

    def process_payment(self):
        print("UPI Payment is being Processed .")
        print(f"UPI ID : {self.upi_id}")
        print(f"Payment Amount : {self.amount}")
        print("Transaction Completed...")
        self.payment_status="Successful"

#Child Class 3
class NetBankingPayment(Payment):
    def __init__(self,amount,transaction_id,bank_name,account_holder):
        super().__init__(amount,transaction_id)
        self.bank_name=bank_name
        self.account_holder=account_holder

    def process_payment(self):
        print("Net banking payment is being processed .")
        print(f"Bank Name : {self.bank_name}")
        print(f"Account Holder :{self.account_holder}")
        print("Transaction Completed...")
        self.payment_status="Successful"

payment_amount=float(input("Enter the Payement Amount :"))
transaction_id=input("Enter the Transaction ID :")

if payment_amount>0 and transaction_id:
    credit = CreditCardPayment(payment_amount, transaction_id, "Alex", "XXXX1234")
    upi = UPIPayment(payment_amount, transaction_id, "alex@upi")
    bank = NetBankingPayment(payment_amount, transaction_id, "SBI", "John")
    payment_method=[credit,upi,bank]
    for payment_method_obj in payment_method:
        payment_method_obj.process_payment()
else:
    print("Error Occured !!! Payement Amount Should be Greater than Zero and Transaction_ID Shouldn't be null .")