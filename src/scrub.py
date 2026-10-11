import json
import files
import char_decomp

IN_FILE = '../files/dictionary.json'
OP_FILE = 'scrubbed_temp' #'../files/scrubbed.json'
MK_CHARS_FILE ='../files/mk_dict.txt'

with open(MK_CHARS_FILE, 'r') as mkfile:
    MK_CHARS = mkfile.read()

with open(IN_FILE, 'r') as infile:
    elements = json.load(infile)

    with open(OP_FILE, 'w') as opfile:
        opfile.write('[\n')
        for el in elements:
            char = char_decomp.getChar(el)
            opfile.write("{\"character\":\"" + char_decomp.getChar(el) + "\", \"decomposition\":\"" + char_decomp.getDecomp(el) + "\"},\n")

    files.endList(OP_FILE)