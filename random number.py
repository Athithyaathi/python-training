import random
s=random.randint(1,20)
for I in range(1,4):
    I=int(input("enter any number:"))
    if s>I:
        print("low")
    elif s==I:
        print("equal")
        break
    else:
        print("high")
     