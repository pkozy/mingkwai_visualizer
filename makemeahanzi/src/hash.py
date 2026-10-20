import subprocess
import json
import os

import scrubTB
import char_decomp
import files

NUM_CHARS = 3500
PATH = "../files/clean_mkonly_TBscrub.json"

def main():
    # ensure that we have a scrubbed file
    if (files.get_numlines(PATH) < NUM_CHARS):
        scrubTB.main()

    with open(PATH, "r") as file:
        elements = json.load(file)
    
    TLhash = TL_hash(elements)
    BRhash = BR_hash(elements)

    TL = TLhash["亻"] 
    BR = BRhash["口"] 

    print(intersect(TL, BR))



def addEntry(table, key, new_data):
    if key in table:
        data = table[key]
        data += new_data
        table[key] = data
    else:
        table[key] = new_data

def TL_hash(elements):
    TLhash = {}
    for el in elements:
        addEntry(TLhash, char_decomp.getTL(el), char_decomp.getChar(el))
    return TLhash

def BR_hash(elements):
    BRhash = {}
    for el in elements:
        addEntry(BRhash, char_decomp.getBR(el), char_decomp.getChar(el))
    return BRhash

def intersect(str1, str2):
    op = ""
    for c in str1:
        if (str2.find(c) != -1): # if its in str2
            op += c
    return op

if __name__ == "__main__":
    main()

