new = ""
with open("mk_dict_cleanog.txt", "r") as file:
    og = file.read() 
    for char in og:
        if (new.find(char) == -1):
            new += char
with open("mk_dict.txt", "w") as file:
    file.write(new)
    
