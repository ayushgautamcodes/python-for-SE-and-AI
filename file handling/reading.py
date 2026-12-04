with open("notes.txt","w",encoding="utf-8") as f:
    f.write("day 3: learned exception handling\n")
with open("notes.txt","a",encoding="utf-8") as f:
    f.write("day 3: learned file I/O")

with open("notes.txt","r",encoding="utf-8") as f:
    full_text = f.read()

with open("notes.txt","r",encoding="utf-8")as f:
    for line in f:
        print(line.strip())