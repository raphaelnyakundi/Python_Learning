
sales = [1200, 1500, 1800, 2000, 1000]
print(sales)

print("The First item is: ",sales [0])                  # Accessing the first Amount
print("The Third Item is: ", sales [2])               # Accessing the third Amount
print("The Total is:", sum(sales))                      # Calculating Total Amount
print("The average is : ", sum(sales) / len(sales))     # Calculating Average
print("The number of items is:", len(sales))            # Counting items in the list
sales.append(2500)
sales.remove(1500)
print(sales)


#Application of Lists in sales
sales=[]
no_days=int(input("Enter Number of Days:"))

for day in range (1, no_days +1):
    amount = float(input("Enter Sales amount for Day "+ str(day)+": "))
    sales.append(amount)

total=sum(sales)
average=total/len(sales)

print(total)
print(average)
print(max(sales))
print(min(sales))