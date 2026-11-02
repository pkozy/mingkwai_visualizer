import os
import subprocess
import json

def endList(fpath):   
    opfile = open(fpath, 'ab')
    opfile.seek(-2,2) 
    opfile.truncate()
    opfile.write(b"\n]")
    opfile.close()

def get_numlines(fpath):
    if (os.path.exists(fpath)):
        wc = subprocess.run(["wc", "-l", fpath], capture_output=True, text=True).stdout.strip()

        wc = wc.split(".")[0]
        wc.strip()
    else:
        wc = 0
    return int(wc)

def loadFile(fname):
    with open(fname, 'r') as file:
        return file.read()

def loadTreeDecomp(fname):
    with open(fname, 'r') as treefile:
        return {el["character"]: el["decomposition"] for el in json.load(treefile)}

def loadGraphDecomp(fname):
    with open(fname, 'r') as graphfile:
        data = json.load(graphfile)
        GRAPHICAL_DECOMPS = {el["character"] : el["graphical"] for el in data}

def loadOnceDecomp(fname):
    with open(fname, 'r') as graphfile: 
        data = json.load(graphfile)
        ONCE_DECOMPS = {el["character"] : el["once"] for el in data}