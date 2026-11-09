import char_decomp
import files

errorPath = "../../files/missingChars.txt"
tbPath = "../../files/TBscrub.json"
tlPath = "../../files/TLdict.json" 
brPath = "../../files/BRdict.json"


def format(char):
    top_left = char_decomp.findTL(char)
    bottom_right = char_decomp.findBR(char)
    op = "{\"character\":\"" + char + "\", \"top_left\":\"" + top_left.char + "\", \"bottom_right\":\"" + bottom_right.char + "\"},\n"
    return op


def writeTB():
    tbFile = open(tbPath, 'w')
    errFile = open(errorPath, 'w')

    tbFile.write("[\n")

    for char in char_decomp.MK_CHARS:
        try:
            op = format(char)
            tbFile.write(op)
        except (char_decomp.KeyNotFoundException, RecursionError):
            errFile.write(char)
    
    tbFile.close()
    files.endList(tbPath)

    errFile.close()


def countFailed():
    count_skipped = 0
    count_recorded = 0

    print("TL skipped: " + str(count_skipped))
    print("TL recorded: " + str(count_recorded))

    for char in char_decomp.MK_CHARS:
        try:
            char_decomp.findTL(char)
            count_recorded += 1
        except char_decomp.KeyNotFoundException:
            print(char)
            count_skipped += 1

    count_skipped = 0
    count_recorded = 0

    for char in char_decomp.MK_CHARS:
        try:
            char_decomp.findBR(char)
            count_recorded += 1
        except char_decomp.KeyNotFoundException:
            print(char)
            count_skipped += 1

    print("BR skipped: " + str(count_skipped))
    print("BR recorded: " + str(count_recorded))


"""
脚
鼎
盈
戳
奰
腳
"""
#print(char_decomp.findTL('脚'))

if __name__ == "__main__":
    writeTB()