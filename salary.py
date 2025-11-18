# #salary calculator
# user = input("how muchi is your salary")
# tax = 15/100
# bonus = input('how such is the bonus')
# net = int(user) + int(bonus)
# rate = tax * net
# gross = net - rate
# # print(f"your net is {net} \n rate is {rate} \n tax is {tax} \n while gross profit is {gross}")

# 1️⃣ Salary Calculator
# Ask the user for basic salary, bonus, and tax rate.
# Calculate:
# net = (salary + bonus) - (tax * (salary + bonus))
# Print Gross, Tax, Net.

salary=input("what is your saalry ")
bonus=input("what is your bonus ")
tax_rate=input("what is your tax_rate ")
f_salary=int(salary)
f_bonus=int(bonus)
f_tax_rate=float(tax_rate)

net=(f_salary+f_bonus)-(f_tax_rate*(f_salary+f_bonus))
gross=f_salary + f_bonus
tax=f_tax_rate
print(f"The net of the user is ${net }  and his gross profit is ${gross} and his tax_rate is {f_tax_rate}%")