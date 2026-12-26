messy_name = "    oMoBoLaJi kEhInDe    "
messy_city = "     ASABA, nigeria      "


clean_name = messy_name.strip().title()
clean_city = messy_city.strip().title().replace("Nigeria", "Delta State, Nigeria")
clean_email = "  KOMOBOLAJI20@GMAIL.COM  ".strip().lower()

print("Original name : " + messy_name)
print("Cleaned city : " + messy_city)

print("Original city :" + messy_city)
print("Cleaned city : " + clean_name)

print("Cleaned email : " + clean_email)
