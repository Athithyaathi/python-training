def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b==0:
       return "error"
    else:
       return a/b
    
    
while True:
       a=int(input("enter the first value:"))
       b=int(input("enter the second value:"))
       c=input("enter your choice(+,/,-,*)=")
       if (c == '+'):
          print("addition:",a+b)
       elif (c == '-'):
          print("subtraction:",a-b)
       elif (c == '*'):
          print("multiplication:",a*b)
       elif (c == '/'):
          if b!=0: 
             print("division:",a/b)
          else:   
             print("enter value other than 0")
       else:
          print("Invalid choise")
       f=input("enter the choice(con/end):")
       if (f == 'con'):
           continue
       else:
           break
add(a,b)
sub(a,b)
mul(a,b)
div(a,b)



