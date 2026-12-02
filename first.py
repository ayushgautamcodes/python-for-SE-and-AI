while True:
    age = int (input("enter ur age: "))
    if age>110 or age<0:
        print("invalid age")
    elif age >= 18:
        print("eligible")
    else:
        print("not eligible")