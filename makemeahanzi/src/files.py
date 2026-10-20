import os
import subprocess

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