# A small store wants to calculate total sales from this dataset:
# [
#   {"item": "Pen", "price": 20, "quantity": 3},
#   {"item": "Book", "price": 200, "quantity": 2},
#   {"item": "Bag", "price": 800, "quantity": 1}
# ]

# Write a short function to calculate the total revenue.
def calculate_total_revenue(sales_data):
    total_revenue = 0
    for sale in sales_data:
        total_revenue += sale["price"] * sale["quantity"]
    return total_revenue
sales_data = [
    {"item": "Pen", "price": 20, "quantity": 3},
    {"item": "Book", "price": 200, "quantity": 2},
    {"item": "Bag", "price": 800, "quantity": 1}
]
total_revenue = calculate_total_revenue(sales_data)
print("Total Revenue:", total_revenue)