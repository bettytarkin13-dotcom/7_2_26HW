while True:
  last_name=input("Enter your last name(UPPERCASE): ")
  if last_name.isupper():
    break
  print("last name must be UPPERCASE")

while True:
    first_name=input("Enter your first name(lowercase): ")
    if first_name.islower():
        break
    print("first name must be lowercase")

while True:
    country_name=input("Enter your country name(max 3 letters): ")
    if country_name.isalpha() and len(country_name)<=3:
        break
    print("country name must be only letters and at most 3 letters")
City_address=input("Enter your City address: ")

while True:
    zip_code=input("Enter your zip code(at lest 4 digits):")
    if zip_code.isdigit() and len(zip_code)>=4:
        break
    print("zip_code must be only digits and at most 4 digits")

print("--------------------I.D------------------------------------")

print(f"for:{last_name},{first_name}")
print(f"country:{country_name}")
print(f"City_address:{City_address}")
print(f"zip_code:{zip_code}")

print("--------------------I.D------------------------------------")


