countries =" Nigeria,Ghana,Kenya,Rwanda,Egypt"
date_text = "26/12/2026"

country_list = countries.split(",")
date_parts = date_text.split("/")

print(country_list)
print(country_list[0])
print(country_list[4])

print(date_parts)
print("Day:" + date_parts[0])
print("Month:" + date_parts[1])
print("Year: " + date_parts[2]) 

print("-".join(date_parts))
print(", ".join(country_list))
