import json

""""
customer ={
    "name":"Raphael",
    "location":"Kakamega",
    "product": "Sugar",
    "quantity": 10,
    "price":200
           }
customer_json=json.dumps(customer, indent=4)
print(customer_json)

with open("customer_oders.json", "w") as file:
    json.dump(customer,file,indent=4)

print("File successfully Saved")

with open("customer_oders.json", "r") as file:
    read_customer=json.load(file)

print("The follwing is read from file",read_customer)

new_customer_json= '''
    {
    "name":"Nyakundi",
    "location":"Nairobi",
    "product": "Rice",
    "quantity": 5,
    "price": 120
    }
    '''
print(json.loads(new_customer_json))


customer= {
    "name":"Raphael NYakundi",
    "location":"Kisii County",
    "product":"Oil",
    "quantity":2,
    "price":250
    }
with open("customer_info.json", "w") as file:
    json.dump(customer, file, indent=4)
"""

with open("customer_info.json", "r") as file:
    customer= json.load(file)

total_order=customer["quantity"]*customer["price"]
print("Customer Name:", customer["name"])
print("Location:", customer["location"])
print("Product:", customer["product"])
print("Quantity:", customer["quantity"])
print("Price:", customer["price"])
print("Total Cost Order:", total_order)