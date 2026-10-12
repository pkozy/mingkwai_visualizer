import subprocess
import json
import os

import scrubTB
import char_decomp

NUM_CHARS = 3500
PATH = "../files/clean_mkonly_TBscrub.json"

def main():
    # ensure that we have a scrubbed file
    if (get_numlines(PATH) < NUM_CHARS):
        scrubTB.main()

    with open(PATH, "r") as file:
        elements = json.load(file)
    
    TLhash = TL_hash(elements)
    BRhash = BR_hash(elements)


    print(TLhash["亻"])
    print(BRhash["口"])
    print(set(TLhash["亻"]) & set(BRhash["口"]))

def get_numlines(fpath):
    if (os.path.exists(fpath)):
        wc = subprocess.run(["wc", "-l", fpath], capture_output=True, text=True).stdout.strip()

        wc = wc.split(".")[0]
        wc.strip()
    else:
        wc = 0
    return int(wc)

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

if __name__ == "__main__":
    main()

