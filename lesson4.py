birth_year=int(input("Enter Year of Birth:"))
age=2026-birth_year
if age >= 18:
    print("Your age is:", age)
    print("You are eligible to Vote")
else:
    print("Your age is:", age)
    print("You are not eligible to Vote")

mark=int(input("Enter your Marks Score:"))

if mark >101:
    print("Marks cannot be more than 100%")
elif mark >= 80:
    print("Your Grade is A")
elif mark >= 70:
    print("Your Grade is B")
elif mark >=60:
    print("Your grade is C")
elif mark >=50:
    print("Your Grade is D")
elif mark < 0:
    print("Marks cannot be less than 0")
else:
    print("Your Grade is F")

income = float(input("Enter income for the Business:"))
expenses = float(input("Enter Expenses for your Business:"))
profit=income - expenses
if profit > 0:
    print("Your business made a profit of :", profit)
elif profit < 0:
    print("Your business made a loss of:", abs (profit))
else:
    print("Your business stayed the same without Loss or Profit")