# 2️⃣ Login System (3 Attempts)
# Username = Promise
# Password = 12345
# User has only 3 tries.
# If wrong 3 times → print "Account locked".
# If correct → "Welcome back".


username=input("what is your user_name ")
password=input("what is your password ")

count=0
if username == "promise" and password== str(12345):
    print("welcome promise")
else:
    for i in range(3):
        print()
        username=input("what is your user_name ")
        password=input("what is your password ")
        count=count+1
        if count==3:
            print("Account locked")
