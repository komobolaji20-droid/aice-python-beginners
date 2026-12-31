amount_in_naira = float(input("Enter the amount in Naira: "))

dollar_rate = 1500.0
pound_rate = 1900.0
euro_rate = 1650.0

amount_in_dollars = amount_in_naira / dollar_rate
amount_in_pounds =  amount_in_naira / pound_rate
amount_in_euros = amount_in_naira / euro_rate

print(f"Amount in Naira: {amount_in_naira:,.2f}")
print(f"Amount in Dollars: {amount_in_dollars:,.2f}")
print(f"Amount in Pounds: {amount_in_pounds:,.2f}")
print(f"Amount in Euros: {amount_in_euros:,.2f}")
