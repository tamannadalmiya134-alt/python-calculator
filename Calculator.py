num1=float(input("enter the first number : "))
num2=float(input("enter the second  number : "))

add=num1+num2
sub=num1-num2
multiply=num1*num2


operation=input("enter the (+,-,*,/): ")
if operation=="+":
    print("addition",add)
elif operation=="-":
    print("subtration",sub)
elif operation=="*":
    print("mutliplty",multiply)
elif operation=="/":
    if num2==0:
        print("cannot divide by zero")
    else:   
      divison=num1/num2
      print("divison",divison)
else :
    print("invalid operation")    



