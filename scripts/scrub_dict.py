import json

OUTPUT = "test" #"../files/mkonly_scrubbed.json"
DICT = "../files/dictionary.json"
MK_CHARS = "../files/mk_dict.txt"

def endList(fpath):   
    opfile = open(fpath, 'ab')
    opfile.seek(-2,2) 
    opfile.truncate()
    opfile.write(b"\n]")
    opfile.close()


with open(MK_CHARS, 'r') as mkfile:
    mk_chars = mkfile.read()

with open(DICT, 'r') as dictfile:
    dict_chars = json.load(dictfile)

with open(OUTPUT, 'w') as opfile:
    opfile.write("[\n")
    for char in dict_chars:
        if char["character"] in mk_chars:
            opfile.write("{\"charcter\":\"" + char["character"] + "\",\"decomposition\":\"" + char["decomposition"] + "\"},\n")

endList(OUTPUT)
