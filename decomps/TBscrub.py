import char_decomp
import files
from KeyNotFoundException import KeyNotFoundException

errorPath = "../files/missingChars.txt"
tbPath = "../files/TBscrub.json"
tlPath = "../files/TLdict.json" 
brPath = "../files/BRdict.json"


def format(char):
    top_left = char_decomp.findTL(char)
    bottom_right = char_decomp.findBR(char)
    op = "{\"character\":\"" + char + "\", \"top_left\":\"" + top_left.char + "\", \"bottom_right\":\"" + bottom_right.char + "\"},\n"
    return op


def writeTB():
    errFile = open(errorPath, 'w')
    errFile.write("")
    
    tbFile = open(tbPath, 'w')
    tbFile.write("[\n")

    failed = ""

    count_skipped = 0
    count_recorded = 0

    for char in char_decomp.MK_CHARS:
        print(f"hi this is char {count_recorded + count_skipped} {char}")
        try:
            tbFile.write(format(char))
            count_recorded += 1
        except (KeyNotFoundException, RecursionError) as e:
            failed += char
            count_skipped += 1

    files.endList(tbPath)
    tbFile.close

    errFile.write(failed)
    errFile.close()    


if __name__ == "__main__":
    writeTB()   

