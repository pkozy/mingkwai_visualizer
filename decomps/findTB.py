import char_decomp
from KeyNotFoundException import KeyNotFoundException

def format(char):
    top_left = char_decomp.findTL(char)
    bottom_right = char_decomp.findBR(char)
    op = "{\"character\":\"" + char + "\", \"top_left\":\"" + top_left.char + "\", \"bottom_right\":\"" + bottom_right.char + "\"},\n"
    return op

char = input("enter char: ")

print("TL ", end='')
print(char_decomp.findTL(char))


print("BR ", end='')
try:
    print(char_decomp.findBR(char))
except KeyNotFoundException:
    print("error!")
