#list
"""
marks = [99,98,96,95,90,'A','A1']  

print(marks)
print(marks[2])
"""

#slicing
"""
print(marks[3:])
print(marks[-3:])
"""

#tuple
"""
marks = (99,98,96,95,90,'A','A1')
print(marks)
print(marks[2])
print(type(marks))
"""

#set
"""
marks = {99,98,96,95,90,90,'A','A1'}
print(len(marks))
for score in marks:
    print(score)
"""
#dictionary
"""
marks = {"math":99,"physics":98,"chem":97}
print(marks)
marks["physics"] = 91
print(marks["physics"])
marks["english"] = 90
print(marks["english"])

for key in marks:
    print(key,'=',marks[key])
"""
while True:
    roll_no = [101,105,102,101,108,105,103]
    uniq_no = set(roll_no)
    print(uniq_no) 
    records = [
        (101, "Alice", 50000),
        (102, "Bob", 65000),
        (103, "Charlie", 45000),
        (105, "Christ", 55000),
        (108, "bob", 75000)

    ]

    s_id = int(input("search for id: "))
    found = False
    for det in records:
        if(det[0]==s_id):
            print("ID:",det[0],";","Name:",det[1],";","salary:",det[2])
            found = True
            break
    if not found:
        print("not found")
