# 6️⃣ Phone Network Checker
# Ask for number.
# If starts with 070/080 → MTN
# 081 → Airtel
# 090 → Glo
# Else → Unknown network

number=input("what is your phone_number ")
if len(number) > 11:
    print("Number is wrong")
elif  len(number) <11:
    print("Number is not complete")
if number.startswith("070") or number.startswith("080"):
    print("This is an MTN")
elif number.startswith("081"):
    print("this is an Airtel number")
elif number.startswith("090"):
    print("This is a GLO number")