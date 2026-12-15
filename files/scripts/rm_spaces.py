new = ""
fname = input("enter file:")
with open(fname, "r") as file:
    og = file.read() 
    for char in og:
        print(char)
        if char != " ":
            new += char
with open(fname, "w") as file:
    file.write(new)
