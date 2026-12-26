raw_name = "    aDA oKaFOR   "
raw_email = "    ADA.OKAFOR@EXAMPLE.COM  "
raw_phone = "     0803 123 4567 "

clean_name =raw_name.strip().title()
clean_email = raw_email.strip().lower()
clean_phone = raw_phone.strip().replace(" ","")

print("Student Profile")
print("Name:" + clean_name)
print("Email:" + clean_email)
print("Phone:" + clean_phone)

print("Valid email:", "@" in clean_email)
print("Valid phone:", len(clean_phone) == 11)
