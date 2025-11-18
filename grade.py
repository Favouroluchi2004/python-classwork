# 3️⃣ Student Grade Analyzer
# Ask for 4 scores.
# Calculate average and assign grade:
# A = 70–100
# B = 60–69
# C = 50–59
# F = below 50
# Also print highest and lowest.

maths=int(input("what is your score in Maths "))
Eng=int(input("what is your score in Eng "))
bio=int(input("what is your score in Biology "))
chem=int(input("what is your score in Chemistry "))
average=(maths+Eng+bio+chem)/4
print(average)
if average >=70:
    print("Student passed with an A ")
elif average >=60 and average < 70:
    print("Student passed with an B ")
elif average >=50 and average < 60:
    print("Student passed with a C ")
else:
    print("Student failed with F ")
