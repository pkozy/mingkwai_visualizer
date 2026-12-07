# import dictionary
from hanzipy.decomposer import HanziDecomposer
decomposer = HanziDecomposer()

# import decomposer
from hanzipy.dictionary import HanziDictionary
dictionary = HanziDictionary()

import files

OUTPUT = "../files/mk_graph_decomps.json"



def getFormattedDecomp(char):
    decomp = decomposer.decompose(char)
    graph = "".join(decomp["graphical"])
    decomp["graphical"] = graph
    decomp_str = str(decomp)
    decomp_str = decomp_str.replace(" ", "")
    return decomp_str.replace("\'", "\"")



char = input("enter char:")
decomp = getFormattedDecomp(char)

tb_op = open(OUTPUT, "ab")
tb_op.seek(-3,2) 
tb_op.truncate()
tb_op.write(b",\n" + getFormattedDecomp(char).encode() + b"\n]")
tb_op.close()



