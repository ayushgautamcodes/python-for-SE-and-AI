
while True:
    try:
        num = int(input("\nenter any no. for its table: "))
        print("=======table======")
        for i in range(1,11):
            print(f"{num} x {i} = {i*num}")
        print("==================")
    except ValueError:
        print("\ninput must be an integer!")
    
        