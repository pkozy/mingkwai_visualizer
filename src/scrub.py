import json
import char_decomp

def main():
    OP_FILE = '../files/TBscrub.json'
    IN_FILE = '../files/scrubbed.json'

    with open(IN_FILE, 'r') as source:
        elements = json.load(source)

    opfile = open(OP_FILE, 'w')

    opfile.write("[\n")
    for el in elements:
        opfile.write(char_decomp.format(el, elements))
    opfile.close()

    ## remove comma
    opfile = open(OP_FILE, 'ab')
    opfile.seek(-2,2) 
    opfile.truncate()
    opfile.write(b"\n]")
    opfile.close()

if __name__ == "__main__":
    main()
