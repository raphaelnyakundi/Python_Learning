product={
    "name":"Rice",
    "price": 250,
    "Quantity":30,
    "Category": "Food"
}
print("Product Name: ",product["name"])
print("Product Price: ", product["price"])
print("Product Quantity: ", product["Quantity"])

product["price"]=280
print(product)

product["Suppliers"]="ABC Suppliers"
print(product)

stock_value=product["price"]*product["Quantity"]
print("The Stock Value is: ", stock_value)

for key, value in product.items():
    print(key, ":", value)

product.pop("Category")

print(product)
