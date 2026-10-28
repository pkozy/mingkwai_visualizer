import json
from key import KEYS

MK_TOP_KEYS =   """
                忄木 扌 艹㇔㇒ ⺮ 人𠆢 亻 宀冖 雨⻗ 門田罒 目日 口
                弋丨⺌小 ㇗凵山 廾川 牛⺊𰀁 十七丰龶𰀁 土 一厂丆 又マ乙㇇几 丁丅丌 厂 ㇕ 尸 冂囗
                丶氵 丷八冫乂 衤 亠 疒 广 ㇒𰃦ノ ㇛㇜厶 ⺈𠂉 亅𠂇力 爫㇒千 戶𠂋𠂆  
                """

                # 2-10
MK_BOTTOM_KEYS ="""
                八 人 乂 丶 厶女ノ 丨 十龶丰廾 阝 一 土 口 囗 凵
                冂 月 灬 力刀 乚 儿 心 弋 寸 辰 木末 小 
                足艮
                """

INDECOMPOSABLE = "⺀⺈⺌⺍⺗⺮⺼㔾一丨丶丿乙乚乛亅人亻入八冖凵刁匸厂厶又士夊女孑寸已幺廴廾弋弓心戈手旡毋母氏灬爫牙牛瓦疋矛罓而臼艹衤襾覀訁身辶釒鸟龜龶"

IDC = "⿰⿱⿲⿳⿴⿵⿶⿷⿸⿹⿺⿻"

MK_CHARS_FILE ='../../../files/mk_dict.txt'
GRAPHICAL_DECOMP_FILE = '../../../files/mk_decomp.json'
TREE_DECOMP_FILE = '../../../files/mkonly_scrubbed.json'

with open(MK_CHARS_FILE, 'r') as mkfile:
    MK_CHARS = mkfile.read()
with open(GRAPHICAL_DECOMP_FILE, 'r') as graphfile:
    data = json.load(graphfile)
    GRAPHICAL_DECOMPS = {el["character"] : el["graphical"] for el in data}
    ONCE_DECOMPS = {el["character"] : el["once"] for el in data}
with open(TREE_DECOMP_FILE, 'r') as treefile:
    TREE_DECOMPS = {el["character"]: el["decomposition"] for el in json.load(treefile)}

def format(element, elements):
    char = getChar(element)
    tree_decomp = gettree_decomp(element)
    top_left = findTL(tree_decomp, elements)
    bottom_right = findBR(tree_decomp, elements)
    op = "{\"character\":\"" + char + "\", \"top_left\":\"" + top_left + "\", \"bottom_right\":\"" + bottom_right + "\"},\n"
    return op

def getChar(element):
    return element["character"]

def findTL(char):
    direction = "l"

    ## check if the char matches any of the current keys
    key = matchKey(char, direction)
    if key == None: ## if its NOT a key
        tree_decomp = findTreeDecomp(char)

        # SINGLE QUESTION MARK #
        if (tree_decomp == "？"):
            key = handleTreeQuestion(char)

        # NOT SINGLE Q MARK, GET LEFTMOST #
        else:
            leftmost = getLeftMost(tree_decomp)

            # LEFTMOST IS ? #
            if leftmost == "？":
                candidate = char
                decomp_once = findOnceDecomp(candidate)

                while (decomp_once[0] != candidate):
                    impossible = cleanTreeDecomp(tree_decomp, leftmost)
                    clean_decomp_once = cleanDecompToList(decomp_once, impossible)
                    if (len(clean_decomp) > 0):
                        candidate = clean_decomp_once[0]
                        candidateKey = matchKey(candidate, direction)
                        if candidateKey != None:
                            return candidateKey
                        else:
                            decomp_once = findOnceDecomp(candidate)
                    else:
                        raise Exception(f"this shouldn't happen! in findTL, the leftmost of {char} is ? but clean_decomp_once ({clean_decomp_once}) is empty!!")
                    
                # we've recursed down here after finding all the possible decomps. it can't be broken further, so check graphical
                graph_decomp = findGraphicalDecomp(candidate)
                key = matchKey(graph_decomp, direction)
                if key == None:
                    raise Exception(f"this shouldn't happen! in findTL, we've gone as far as we can in treedecomps to {candidate}, but the graph_decomp={graph_decomp} didn't match any keys!!")
            else:
                key = findTL(left)

    return key

def findBR(tree_decomp, elements):
    return None

def cleanDecompToList(decomp, charsToRemove=""):
    clean = []
    for c in decomp:
        if c not in IDC and c not in charsToRemove and c != "Noglyphavailable":
            clean.append(c)
    return clean

def handleTreeQuestion(char, direction):
    graph_decomp = findGraphicalDecomp(char)
    partKey = matchKey(part, direction)
    if partKey != None:
        return partKey
    raise Exception("this shouldn't happen! handleTreeQuestion({char}) has not matched any keys!")



def getLeftMost(tree_decomp):
    i = 0
    curr = tree_decomp[i]
    while(curr != None and IDC.find(curr) != -1): #while valid and while its a IDC
        i+=1
        curr = tree_decomp[i]
    return curr

def getRightMost(tree_decomp):
    if (tree_decomp != None):
        return tree_decomp[-1]
    return None

def gettree_decomp(element):
    return element["decomposition"]

def findTreeDecomp(char):
    decomp = TREE_DECOMPS.get(char)
    if decomp == None:
        print("invalid char: " + char)
    return decomp

def findGraphicalDecomp(char):
    decomp = GRAPHICAL_DECOMPS.get(char)
    if decomp == None:
        print("invalid char: " + char)
    return decomp

def findOnceDecomp(char):
    decomp = ONCE_DECOMPS.get(char)
    if decomp == None:
        print("invalid char: " + char)
    return decomp

# checks if any of the keys decomps match the char
# returns key if it does, otherwise null
def matchKey(char, direction):
    for key in KEYS:
        for decomp in key.decomp:
            parts = getLettersFrom(char, len(decomp), direction)
            if (decomp in parts):
                return key
    return None


# returns a list of chars in the string of the designated size
# eg: getLettersFrom("12345", 2, "r") => ["45", "34". "23", "12"]
def getLettersFrom(string, size, direction):
    if direction not in ("l", "r"):
        raise ValueError('direction must be "l" or "r"')

    if size <= 0 or size > len(string):
        return []

    parts = [string[i:i + size] for i in range(len(string) - size + 1)]

    if direction == "r":
        parts.reverse()

    return parts


print(findTL("話"))

"""
METHOD:
to get leftmost/rightmost
    - if its in keys, return that key
        - aka its in the decomp list
    - else, get the tree_decomp
        - if the decomp is a single ?
            - get graphical decomp
                - if one of the keys matches part of the graphical decomp, return that key
                    - check the graphical decomp starting from the LEFT for TL, RIGHT for BR
                - else, error
        - get leftmost/rightmost
            - if leftmost/rightmost is ?
                - save the other chars as impossible
                - get decomp_once of character. throw out the impossible and noglyphavailable, then take leftmost/rightmost, say candidate.
                - if the candidate is a key
                    - return that key
                - else, repeat until decomp_once is the same as og.
                - get graphical decomp
                    - if one of the keys matches part of the graphical decomp, return that key
                        - check the graphical decomp starting from the LEFT for TL, RIGHT for BR
                    - else, error
            - else, run again with leftmost/rightmost
"""

## EXPECTS TBSCRUB ELEMENT
def getTL(TBelement):
    return TBelement["top_left"]

## EXPECTS TBSCRUB ELEMENT
def getBR(TBelement):
    return TBelement["bottom_right"]