import math

monthly_sales = [4500000.5 , 5203000.75, 610250.25]

total_sales = sum(monthly_sales)
highest_month = max(monthly_sales)
average_sales = total_sales / len(monthly_sales)
rounded_up_average = math.ceil(average_sales)
square_root_total = math.sqrt(total_sales)

print("Financial Report")
print(f"Total sales: {total_sales:,.2f}")
print(f"Highest month : {highest_month:,.2f}")
print(f"Average sales: {average_sales:,.2f}")
print(f"Average rounded up : {rounded_up_average:,}")
print(f"Square root of total: {square_root_total:.2f}")
