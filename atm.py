print("welcome")
c=int(input("create your four digit pin:"))
while True:
    p=int(input("enter your four digit pin:"))
    if p==c:
        print("access granted")
        break
    else:
         print("access denained")
         print("please enter the correct password")
a=int(input("enter the amount:"))
if a>10000:
    print("enter the amount less than 10000")
else:
    print("amount credited")