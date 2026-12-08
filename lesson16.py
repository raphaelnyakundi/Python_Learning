def business_report(business_name, *sales, expenses=1200, **details):
    total_sales=sum(sales)
    profit = total_sales-expenses

    print("\n=== BUSINESS REPORT==")
    print("Business Name:", business_name)
    print("Sales:", sales)
    print(" Total sales:", total_sales)
    print("Expenses:", expenses)
    print("Profit:", profit)
    print("Additional Details:")
    for key, value in details.items():
        print(key, ":", value)
business_report("High Class", 1000,2000,3000,4000, expenses=1000, location="Nairobi", name="Raphael", product="Rice", quantity=40)