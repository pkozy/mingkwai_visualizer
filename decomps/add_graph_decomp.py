import json
from hanzipy.decomposer import HanziDecomposer

decomposer = HanziDecomposer()
OUTPUT = "../files/mk_graph_decomps.json"

def get_decomp(char):
    decomp = decomposer.decompose(char)
    decomp["graphical"] = "".join(decomp["graphical"])
    return decomp

def dumps_compact(entry):
    return json.dumps(entry, ensure_ascii=False, separators=(",", ":"))

char = input("enter char:")

with open(OUTPUT, "r", encoding="utf-8") as f:
    data = json.load(f)

data.append(get_decomp(char))

with open(OUTPUT, "w", encoding="utf-8") as f:
    f.write("[\n" + ",\n".join(dumps_compact(d) for d in data) + "\n]")