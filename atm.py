# 4️⃣ ATM Withdrawal Simulation
# Start balance = 5000
# Ask for amount.
# If amount > balance → “Insufficient funds”
# If amount <= 0 → “Invalid amount”
# Else subtract and show new balance.
balance=5000
withdraw=int(input("how much do you want to withdraw "))
if withdraw > balance:
    print(f"Insuffcent balance , current balance is {balance}")
elif withdraw <=0:
    print("Invalid Amount")
elif withdraw:
    balance=balance-withdraw
    print(f"withdrawal succeful, current balance ${balance}")