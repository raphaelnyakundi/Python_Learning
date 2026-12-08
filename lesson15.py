class product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def calculate_stock_value(self):
        return self.price*self.quantity

rice=product("Rice", 120, 25)
rice_stock_value= rice.calculate_stock_value()

sugar=product("Sugar", 150, 50)
sugar_stock_value= sugar.calculate_stock_value()

milk=product("Milk", 80, 50)
milk_stock_value= milk.calculate_stock_value()

print("--- SHOP INVENTORY---")

print(f"\nProduct: {rice.name}")
print(f"Price: {rice.price}")
print(f"Quantity: {rice.quantity}")
print(f"Stock Value {rice_stock_value}")

print(f"\nProduct: {sugar.name}")
print(f"Price: {sugar.price}")
print(f"Quantity: {sugar.quantity}")
print(f"Stock Value {sugar_stock_value}")

print(f"\nProduct: {milk.name}")
print(f"Price: {milk.price}")
print(f"Quantity: {milk.quantity}")
print(f"Stock Value {milk_stock_value}")
