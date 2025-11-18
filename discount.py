# 8️⃣ Shopping Discount Program
# Ask for price + quantity.
# If total ≥ 20000 → 10% discount
# Else → no discount
# Print full breakdown.

price=int(input("what is the price "))
quant=int(input("how many do you want to purchase "))
total=price+quant

if total >= 20000:
    val=0.1 * total
    print()
    print(f"You have a discount of {10}% and the remainig balance is ${val}")
else:
    print("No discount")