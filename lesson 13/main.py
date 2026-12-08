import shop_calculations

sales=[500, 600, 700]

total = shop_calculations.calculate_total(sales)
average= shop_calculations.calculate_average(sales)
discount_amount= shop_calculations.calculate_discount(price= int(input("Enter The price of the product: ")), discount_percentage= int(input("Enter The Discount: ")))

# Displaying the Report 

print("\n --- SHOP CALCULATIONS---")

print(f"Product Price: {sales}")
print(f"Totals sales: {total}")
print(f"Average sale: {average}")
print(f"Discount Amount: {discount_amount}")