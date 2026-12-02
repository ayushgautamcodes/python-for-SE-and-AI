records = {}


while True:

    
    while True:
        n = int(input("enter the no. of subjects: "))
        if n>0:
            break
        print("make atleast 1 subject")

    student = input("\nEnter the student name: ")

    stud_tot_marks = 0
    stud_obt_marks = 0

    for i in range(n):
        sub_name = input("enter the subject name: ")
        while True:
            tot_marks = int(input("enter the total marks: "))
            if tot_marks > 0:
                break
            print("Total marks must be greater than 0.")
        while True:
            obt_marks = int(input("enter the obtained marks: "))
            if 0<= obt_marks<=tot_marks:
                break
            print(f"Obtained marks must be between 0 and {tot_marks}.")
        stud_tot_marks += tot_marks
        stud_obt_marks += obt_marks
        records[sub_name] = {"total marks": tot_marks, "Obtained marks": obt_marks}

    percentage = (stud_obt_marks/stud_tot_marks) * 100

    if percentage > 90 :
        grade =("outstanding")
    elif percentage > 80:
        grade =("exellent")
    elif percentage > 60:
        grade =("good")
    elif percentage == 40:
        grade =("just pass")
    else:
        grade =("fail")

    print(f"\n ==== result : {student} ==== ")
    for subject, marks in records:
        


    choice = input("\ndo u want to calculate again? (y/n)")
    if choice != "y":
        break