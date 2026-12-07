import subprocess
import json
import os

import findTB
import char_decomp
import files

from key import getChar

NUM_CHARS = 3000
tbPath = "../files/TBscrub.json"
tlPath = "../files/TLscrub.json"
brPath = "../files/BRscrub.json"

with open(tlPath, 'r') as tlFile:
    TLhash = json.load(tlFile)

with open(brPath, 'r') as brFile:
    BRhash = json.load(brFile)


def genTables():
    # ensure that we have a scrubbed file
    if (files.get_numlines(tbPath) < NUM_CHARS):
        TBscrub.writeTB()

    with open(tbPath, "r") as tbFile:
        elements = json.load(tbFile)
    
    TLhash = TL_hash(elements)
    BRhash = BR_hash(elements)

    tlFile = open(tlPath, 'w') 
    brFile = open(brPath, 'w')

    json.dump(TLhash, tlFile, ensure_ascii=False)
    json.dump(BRhash, brFile, ensure_ascii=False)

    tlFile.close()
    brFile.close()

def getPossibleChars(tl_xy, br_xy):
    print(f"TL char at {tl_xy} is {getChar(tl_xy[0], tl_xy[1])}")
    print(f"BR char at {br_xy} is {getChar(br_xy[0], br_xy[1])}")

    return intersect(TLhash[getChar(tl_xy[0], tl_xy[1])], BRhash[getChar(br_xy[0], br_xy[1])])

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
    #genTables()
    

