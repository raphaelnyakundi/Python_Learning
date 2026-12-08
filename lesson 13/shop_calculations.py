def calculate_total(sales):
    return sum(sales)

def calculate_average(sales):
    return sum(sales)/len(sales)

def calculate_discount(price, discount_percentage):
    discount_amount= price*discount_percentage/100
    return discount_amount
