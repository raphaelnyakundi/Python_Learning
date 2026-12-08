def welcome():
    print("Welcome to Small Business Calculator")
    print("Let Us calculate Your business Profit")

def calculate_total(sales):
        return sum(sales)

def calculate_average(sales):
    return sum(sales)/len(sales)

def calculate_profit(total_sales, expenses):
     return total_sales-expenses

def display_report(total, average, profit):
     print("------ BUSINESS REPORT ------")
     print("Total sales:", total)
     print("Average sales: " , average)
     print("The profit: ", profit)

welcome()
daily_sales=[]

no_days= int(input("Enter Number of sales days"))

for day in range (1, no_days+1):
    amount = float(input("Enter sales for day " + str(day)+ " :"))
    daily_sales.append(amount)

expenses= float(input("Enter Expenses for the Business: "))

total =calculate_total(daily_sales)
average= calculate_average(daily_sales)
profit= calculate_profit(total, expenses)

display_report(total, average, profit)
