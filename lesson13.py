import random
import datetime

# customer details
name= input("Enter Customer Name:")
new_name=name.strip().title()
product= input("Enter Product Name: ")
new_product= product.capitalize()
price= int(input("Enter The price of the product: "))
discount=random.randint(5,20)
discount_amount=discount*price/100
final_discount= price-discount_amount
today=datetime.date.today()

#Displaying Receipt Details
print("\n ----CUSTOMER RECEIPT----")
print(f"\n Customer: {new_name}")
print(f"Product: {new_product}")
print(f"Price: {price}")
print(f"Discount: {discount} %")
print(f"Discount Amount: {discount_amount}")
print(f"Final Price: {final_discount}\n")
print(f"Date: {today}")