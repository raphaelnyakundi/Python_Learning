try:
    total_sales= float(input("Enter Total sales: "))
    days = int(input("Enter number of days: "))

    average_sales=total_sales/days

    #displaying the Report
    print("\n ---- BUSINESS REPORT----")
    print(f"Total sales is: {total_sales}")
    print(f"Number of days are: {days}\n")
    print(f"Average daily sales is: {average_sales}")

except ValueError:
    print("Invalid Entry, enter numbers only")

except ZeroDivisionError:
    print("Number of days cannot be Zero")

finally:
    print("Sales Calculator Ended!")