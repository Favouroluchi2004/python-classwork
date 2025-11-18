# 🔟 Electricity Bill Calculator
# Ask units used.
# 0–100 → ₦25/unit
# 101–200 → ₦35/unit
# 201+ → ₦45/unit
# Calculate and print bill.

units=int(input("What is your units "))

if units >=0 and units <=100:
    val=units*25
    print(f"You are to pay ${val} for your electricity bill")
elif units>=101 and units <=200:
    val=units*35
    print(f"You are to pay ${val} for your electricity bill")
else:
    val=units*45
    print(f"You are to pay ${val} for your electricity bill")
