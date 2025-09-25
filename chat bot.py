dt={1:"hello",
    2:"I am fine"
      "What about you",
    3:"nice",
    4:"busy",
    5:"good bye"}
user=input("(hi,how are you,iam fine,busy/free,thankyou,exit)enter your choice=")
while True:
    if user.lower() in ['hi']:
        print(dt[1])
    elif user.lower() in ['how are you']:
        print(dt[2])
    elif user.lower() in ['i am fine']:
        print(dt[3])
    elif user.lower() in ['busy/free']:
        print(dt[4])
    elif user.lower() in ['thankyou']:
        print(dt[5])
    elif user.lower() in ["exit","bye"]:
        print("thank you")
        break
    else:
        print("I not able to understand yor choice")
        