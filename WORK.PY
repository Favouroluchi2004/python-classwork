import time



LOGIN SYSTEM



user_name = "promise"
password = "12345"



attempt = 0
locktime = 30

while True: 
    if attempt >= 3:
        print(f"you have exceeded your trial limit")
        time.sleep(locktime)
        attempt= 0
        print("\n you can tyr again now")
    
    username = input(f"what is your username")
    pass_word = input(f"what is your password")

    if username == user_name and pass_word == password:
        print("welcome")
        break
    else:
        attempt +=1
        remaining= 3 - attempt
        print(f"incorrect. {remaining} attempt(s)left.\n") 

    #student grade anlyzer
    grades+={
        'A': (70-100),
        'B': (60-69),
        'C': (50-59),
        'D': (0-50),
    }
    firstscore=input("whats your score")
    secondscore=input("whats your score")
    thirdscore=input("whats your score")
    fourthscore=input("whats your score")
