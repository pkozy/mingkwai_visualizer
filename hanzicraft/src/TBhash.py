import subprocess
import json
import os

import TBscrub
import char_decomp
import files

NUM_CHARS = 3000
tbPath = "../../files/TBscrub.json"
tlPath = "../../files/TLscrub.json"
brPath = "../../files/BRscrub.json"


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


def getPossibleChars(TLkey, BRkey):
    with open(tlPath, 'r') as tlFile:
        TLhash = json.load(tlFile)

    with open(brPath, 'r') as brFile:
        BRhash = json.load(brFile)
    
    return intersect(TLhash[TLkey], BRhash[BRkey])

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
    genTables()

