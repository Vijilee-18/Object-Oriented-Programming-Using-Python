'''
Method Overloading is a type of polymorphism where there is  multiple method with same name but different parameter within the same class.
But Python Doesn't Support this behaviour directly , in order to achieve this behaviour python uses two methods :
1)Using default arguments 
2)using *args
'''

'''
E Commerce Billing System
Problem Description :
Different customers purchase products in different ways:
- Some purchase a single product.
- Some purchase multiple products.
- Some purchase products with additional delivery charges.
- Some use discount coupons.

Implement a flexible billing system using method overloading.
'''


class BillingSystem:

    def calculate_bill(self, *prices, delivery=0, discount=0):

        if not prices:
            raise ValueError("At least one product is required")

        if any(price < 0 for price in prices):
            raise ValueError("Product prices cannot be negative")

        if delivery < 0:
            raise ValueError("Delivery charge cannot be negative")

        if not 0 <= discount <= 100:
            raise ValueError("Discount must be between 0 and 100")

        subtotal = sum(prices)

        total = subtotal + delivery

        discountAmount = total * (discount / 100)

        finalBill = total - discountAmount

        return finalBill


obj = BillingSystem()

choice = True

while choice:

    print("\n----- E-Commerce Billing System -----")

    print("1. Products without Delivery and Discount")
    print("2. Products with Delivery Charge")
    print("3. Products with Delivery and Discount")
    print("4. Exit")

    option = int(input("Choose an Option: "))

    match option:

        case 1:

            count = int(input("Enter the Count of Products: "))

            prices = []

            for i in range(count):
                price = float(input(f"Enter Price of Product {i+1}: "))
                prices.append(price)

            total = obj.calculate_bill(*prices)

            print(f"Final Bill: {total:.2f}")


        case 2:

            count = int(input("Enter the Count of Products: "))

            prices = []

            for i in range(count):
                price = float(input(f"Enter Price of Product {i+1}: "))
                prices.append(price)

            delivery = float(input("Enter Delivery Charge: "))

            total = obj.calculate_bill(*prices, delivery=delivery)

            print(f"Final Bill: {total:.2f}")


        case 3:

            count = int(input("Enter the Count of Products: "))

            prices = []

            for i in range(count):
                price = float(input(f"Enter Price of Product {i+1}: "))
                prices.append(price)

            delivery = float(input("Enter Delivery Charge: "))

            discount = float(input("Enter Discount Percentage: "))

            total = obj.calculate_bill(
                *prices,
                delivery=delivery,
                discount=discount
            )

            print(f"Final Bill: {total:.2f}")


        case 4:

            print("Thank you for shopping!")

            choice = False


        case _:

            print("Invalid Option!")
