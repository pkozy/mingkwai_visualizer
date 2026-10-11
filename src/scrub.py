import json
import files
import char_decomp

IN_FILE = '../files/dictionary.json'
OP_FILE = '../files/mkonly_scrubbed.json' #'../files/scrubbed.json'
MK_CHARS_FILE ='../files/mk_dict.txt'
INDECOMPOSABLE = "⺀⺈⺌⺍⺗⺮⺼㔾一丨丶丿乙乚乛亅人亻入八冖凵刁匸厂厶又士夊女孑寸已幺廴廾弋弓心戈手旡毋母氏灬爫牙牛瓦疋矛罓而臼艹衤襾覀訁身辶釒鸟龜龶"

with open(MK_CHARS_FILE, 'r') as mkfile:
    MK_CHARS = mkfile.read()

with open(IN_FILE, 'r') as infile:
    elements = json.load(infile)

    with open(OP_FILE, 'w') as opfile:
        opfile.write('[\n')
        for el in elements:
            char = char_decomp.getChar(el)
            if (MK_CHARS.find(char) != -1 or INDECOMPOSABLE.find(char) != -1): #if its in MK OR indecomposable, its needed
                opfile.write("{\"character\":\"" + char_decomp.getChar(el) + "\", \"decomposition\":\"" + char_decomp.getDecomp(el) + "\"},\n")
    files.endList(OP_FILE)