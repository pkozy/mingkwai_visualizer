import char_decomp
import files
from KeyNotFoundException import KeyNotFoundException


# import decomposer
import hanzipy
from hanzipy.dictionary import HanziDictionary
dictionary = HanziDictionary()

errorPath = "../files/missingChars.txt"
tbPath = "../files/TBscrub.json"
tlPath = "../files/TLdict.json" 
brPath = "../files/BRdict.json"


def freq(c):
        try:
            return dictionary.get_character_frequency(c)["number"]
        except (KeyError, hanzipy.exceptions.NotAHanziCharacter) as e:
            return 1000000

def sortByFrequency(chars):
    return "".join(sorted(chars, key=freq))
    

def format(char):
    top_left = char_decomp.findTL(char)
    bottom_right = char_decomp.findBR(char)
    op = "{\"character\":\"" + char + "\", \"top_left\":\"" + top_left.char + "\", \"bottom_right\":\"" + bottom_right.char + "\"},\n"
    return op



def countFailed():
    errFile = open(errorPath, 'w')
    errFile.write("")
    
    failed = ""

    count_skipped = 0
    count_recorded = 0

    # for char in char_decomp.MK_CHARS:
    #     #print(f"hi this is char {count_recorded + count_skipped} {char}")
    #     try:
    #         char_decomp.findTL(char)
    #         count_recorded += 1
    #     except KeyNotFoundException:
    #         failed += char
    #         count_skipped += 1

    # failed = sortByFrequency(failed)
    # errFile.write(failed)
    # errFile.write(str(freq(failed[0])))

    # print("TL skipped: " + str(count_skipped))
    # print("TL recorded: " + str(count_recorded))
    

    count_skipped = 0
    count_recorded = 0

    for char in char_decomp.MK_CHARS:
        print(f"hi this is char {count_recorded + count_skipped} {char}")
        try:
            char_decomp.findBR(char)
            count_recorded += 1
        except (KeyNotFoundException, RecursionError) as e:
            failed += char
            count_skipped += 1

    failed = sortByFrequency(failed)
    errFile.write(str(freq(failed[0])))
    errFile.write(failed)


    print("BR skipped: " + str(count_skipped))
    print("BR recorded: " + str(count_recorded))

    errFile.close()


if __name__ == "__main__":
    countFailed()   
