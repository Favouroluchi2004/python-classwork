
# 9️⃣ Bus Fare System
# Ask for age + student (yes/no).
# Age < 10 → Free
# 10–17 → Half price
# 18+ → Full price
# BUT if student → always Half price

age=int(input("How old are you "))
stu=input("Are u a Student (yes/no) ")

if age<=10:
    print("Free bus fare")
elif age>10 and age <18:
    print("half price")
elif age >=18:
    print("full price")
elif stu =="yes":
    print("Half price")
