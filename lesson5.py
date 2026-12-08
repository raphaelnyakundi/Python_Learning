number = int(input("Enter a number: "))
for num in range(1,11):
        print(number, "X", num, "=", number*num)

number = int(input(" Enter a Number:"))
num=1
while num <=10:
        print(number, "X", num, "=", number*num)
        num=num+1

total_sales = 0

no_days = int(input("Enter number of days for sales:"))

for day in range(1, no_days + 1):
    sales = float(input("Enter sales for day " + str(day) + ":"))
    total_sales = total_sales + sales

print("Total sales for", no_days, "days is:", total_sales)