total_items = 50
number_of_groups = 6

share_per_group = total_items // number_of_groups
left_over_items = total_items % number_of_groups

print("Total items:", total_items)
print("Groups:", number_of_groups)
print("Complete share per group:", share_per_group)
print("Leftover items:", left_over_items)

number = 28
if number % 2 == 0:
    print(number, "is even")
else:
    print(number, "is odd")
