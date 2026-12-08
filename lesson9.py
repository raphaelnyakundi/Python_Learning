shop_categories=("food", "clothing", "furniture", "electronics")
print(shop_categories)

print(shop_categories[0])
print(shop_categories[1])
print(shop_categories[-1])

print(len(shop_categories))

products ={"Rice", "Sugar", "Milk", "Bread", "Sugar", "Milk"}

products.add("Cooking Oil")

products.remove("Bread")

print(products)

new_products={"Milk", "Bread", "Egg", "Soap"}

print(products.union(new_products))

print(products.intersection(new_products))

for product in (products):
    print(product)