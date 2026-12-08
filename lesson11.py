
# Collect business information
business_name = input("Enter Business Name: ")
days = int(input("Enter Number of Days for Sales: "))

# Save business name
with open("business_sales.txt", "a") as file:
    file.write(f"\nBusiness: {business_name}\n")

# Collect and save daily sales
for day in range(1, days + 1):
    sales = float(input("Enter sales for day " + str(day) + ": "))

    with open("business_sales.txt", "a") as file:
        file.write(f"Day {day} sales: KSh {sales}\n")

# Read all saved records
with open("business_sales.txt", "r") as file:
    records = file.read()

# Display sales records
print("\n----- BUSINESS SALES RECORDS -----")
print(records)
