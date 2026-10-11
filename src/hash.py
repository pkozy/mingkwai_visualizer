import subprocess
import json
import os

import scrub
import char_decomp

NUM_CHARS = 4642
PATH = "../files/clean_TBscrub.json"

def get_numlines(fpath):
    if (os.path.exists(fpath)):
        wc = subprocess.run(["wc", "-l", fpath], capture_output=True, text=True).stdout.strip()

        wc = wc.split(".")[0]
        wc.strip()
    else:
        wc = 0
    return int(wc)

def TL_hash(fpath):
    file = open(fpath, 'r')
    elements = json.load(file)

    TLhash = {}
    for el in elements:
        print(str(char_decomp.getTL(el)) + " " + str(char_decomp.getChar(el)))
        #TLhash[char_decomp.getTL(el)] = "hi"

    print(TLhash)
    file.close()


# ensure that we have a scrubbed file
if (get_numlines(PATH) < NUM_CHARS):
    scrub.main()

TL_hash(PATH)


