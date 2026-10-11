import json
import files
import char_decomp

IN_FILE = '../files/dictionary.json'
OP_FILE = '../files/scrubbed.json'

with open(IN_FILE, 'r') as infile:
    elements = json.load(infile)

    with open(OP_FILE, 'w') as opfile:
        opfile.write('[\n')
        for el in elements:
            opfile.write("{\"character\":\"" + char_decomp.getChar(el) + "\", \"decomposition\":\"" + char_decomp.getDecomp(el) + "\"},\n")

    files.endList(OP_FILE)