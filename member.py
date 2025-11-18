# members = ("Favor", "Blessing", "Joy")
# password = abc123
# If name in members AND password correct → Access granted
# If name in members but password wrong → Password incorrect
# Else → Not registered

members=("favour","blessing","joy")
password="abc123"

name=input("what is your name ")
passw=input("what is your password ")

if name in members and passw ==password:
    print("ACCESS GRANTED")
else:
    print("ACCESS DENIED")