import json
import files
import char_decomp
import scrub

def main():
    OP_FILE = '../files/mkonly_TBscrub.json'
    IN_FILE = '../files/mkonly_scrubbed.json'

    ## make sure we have a scrubbed
    if (files.get_numlines(IN_FILE) < 3500):
        scrub.main()

    with open(IN_FILE, 'r') as source:
        elements = json.load(source)

    opfile = open(OP_FILE, 'w')

    #print(char_decomp.format(elements[0], elements))
    
    opfile.write("[\n")
    for el in elements:
        #print(el)
        opfile.write(char_decomp.format(el, elements))
    opfile.close()  

    files.endList(OP_FILE)
    
if __name__ == "__main__":
    main()
