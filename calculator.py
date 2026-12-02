while True:
    operator = input("enter the operator: ")
    a = float(input("enter the first number: "))
    b = float(input("enter the second number: "))

    if(operator=='+'):
        print("sum: ",a+b)
    elif(operator=='-'):
        print("subtraction: ",a-b)
    elif(operator=='/'):
        print("division: ",a/b)
    elif(operator=='%'):
            print("remainder: ",a%b)
    elif(operator=='*'):
        print("multiplication: ",a*b)
    elif(operator=='**'):
            print("square: ",a**b)
    else:
        print("invalid oprator!")