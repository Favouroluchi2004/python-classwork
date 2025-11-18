# 7️⃣ Two-Number Comparison
# Ask for two numbers.
# Print:
# – Which is larger
# – If they are equal
# – If their sum is even or odd

num1=int(input("what is your number "))
num2=int(input("what is the next number "))

maximum=max(num1,num2)
sumation=num1+num2
print(f"the maximum number is {maximum}")
if num1 ==num2:
    print("They are Equal")
if sumation % 2==0:
    print(sumation)
    print("the number is a EVEN")
if sumation %2==1:
    print(sumation)
    print(" the number is ODD")