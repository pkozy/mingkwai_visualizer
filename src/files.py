
def endList(fpath):   
    opfile = open(fpath, 'ab')
    opfile.seek(-2,2) 
    opfile.truncate()
    opfile.write(b"\n]")
    opfile.close()
