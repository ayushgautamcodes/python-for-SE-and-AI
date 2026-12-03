def divide_numbers(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except TypeError:
        print("Error: Both inputs must be numbers.")
    else:
        print(f"Success! Result is {result}")
    finally:
        print("Execution complete.\n")
while True:
    a = (input("enter the 1st no.:"))
    b = (input("enter the 2nd no.:"))

    ans = divide_numbers(a,b)
    print("ans: ", divide_numbers(a,b))