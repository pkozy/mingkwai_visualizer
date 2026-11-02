import scrub_to_treedecomp

MK_FILE = '../../files/mk_dict.txt'

def addChar(char):
    with open(MK_FILE, 'ab') as mkfile:
        mkfile.write(bytes(char, 'utf-8')) # prevent starting newline

    scrub_to_treedecomp.main()

def main():
    addChar(input())

if __name__ == "__main__":
    main()