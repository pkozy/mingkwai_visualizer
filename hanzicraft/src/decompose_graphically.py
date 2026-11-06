import json

from key import Key

INPUT = "../../files/mk_decomp.json"

TOP_IN = "../../files/topkeys.txt"
BOTTOM_IN = "../../files/bottomkeys.txt"


# import dictionary
from hanzipy.decomposer import HanziDecomposer
decomposer = HanziDecomposer()

# import decomposer
from hanzipy.dictionary import HanziDictionary
dictionary = HanziDictionary()

def decompose(char):
    return decomposer.decompose(char)

def decompGraph(char):
    return decompose(char)["graphical"]

if __name__ == "__main__":
    print(decompose(input()))


