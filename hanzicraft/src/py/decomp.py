# import dictionary
from hanzipy.decomposer import HanziDecomposer
decomposer = HanziDecomposer()

# import decomposer
from hanzipy.dictionary import HanziDictionary
dictionary = HanziDictionary()

import files

INPUT = "../../../files/mk_dict.txt"
OUTPUT = "../../../files/mk_decomp.json"

def getFormattedDecomp(char):
    decomp = decomposer.decompose(char)
    graph = "".join(decomp["graphical"])
    decomp["graphical"] = graph
    decomp_str = str(decomp)
    return decomp_str.replace("\'", "\"")

mk_chars = ""
with open(INPUT, "r") as mk_file:
    mk_chars = mk_file.read()

tb_op = open(OUTPUT, "w")
tb_op.write("[\n")

for char in mk_chars:
    tb_op.write(getFormattedDecomp(char) + ",\n")

tb_op.close()
files.endList(OUTPUT)
