fname = input("Enter file name: ")

with open(fname, "r") as f:
    chars = f.read()

seen = set()
unique = []
for char in chars:
    if char not in seen:
        seen.add(char)
        unique.append(char)

with open(fname, "w") as f:
    f.write("".join(unique))
