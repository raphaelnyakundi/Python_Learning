sales=[500, 1200, 2500, 800, 4000, 1500]
new_list=[amount*1.10 for amount in sales]
print(new_list)

new_list2=[amount for amount in sales if amount>=1000]
print(new_list2)

products=["Rice", "Sugar", "Milk", "Cooking Oil", "Bread"]
new_product=[item for item in products if len(item)>=5]
print(new_product)

calculate_discount= lambda sales,discount: sales-(sales * discount/100)

print(calculate_discount(2000,10))