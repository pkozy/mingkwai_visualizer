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
GRAPHICAL_DECOMP = '../../../files/mk_decomp.json'

with open(MK_CHARS_FILE, 'r') as mkfile:
    MK_CHARS = mkfile.read()

def format(element, elements):
    char = getChar(element)
    tree_decomp = gettree_decomp(element)
    top_left = findTL(tree_decomp, elements)
    bottom_right = findBR(tree_decomp, elements)
    op = "{\"character\":\"" + char + "\", \"top_left\":\"" + top_left + "\", \"bottom_right\":\"" + bottom_right + "\"},\n"
    return op

def getChar(element):
    return element["character"]

def findTL(tree_decomp, elements):
    left_most = getLeftMost(tree_decomp)
    if (left_most == "？"):
        return left_most
    if (MK_TOP_KEYS.find(left_most) != -1 or INDECOMPOSABLE.find(left_most) != -1):
        return left_most
    next_tree_decomp = findTreeDecomp(left_most, elements)
    if next_tree_decomp == None:
        return left_most
    return findTL(findTreeDecomp(left_most, elements), elements)

def findBR(tree_decomp, elements):
    right_most = getRightMost(tree_decomp)
    if (right_most == "？"):
        return right_most
    if (MK_BOTTOM_KEYS.find(right_most) != -1 or INDECOMPOSABLE.find(right_most) != -1):
        return right_most
    next_tree_decomp = findTreeDecomp(right_most, elements)
    if next_tree_decomp == None:
        return right_most
    return findBR(findTreeDecomp(right_most, elements), elements)


## EXPECTS TBSCRUB ELEMENT
def getTL(TBelement):
    return TBelement["top_left"]

## EXPECTS TBSCRUB ELEMENT
def getBR(TBelement):
    return TBelement["bottom_right"]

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

def findTreeDecomp(char, elements):
    for el in elements:
        if (el["character"] == char):
            return el["decomposition"]
    print("invalid char: " + char)
    return None

# checks if any of the keys decomps match the str
# returns key if it does, otherwise null
def matchKey(char, direction):
    for key in KEYS:
        for decomp in key.decomp:
            parts = getLettersFrom(char, len(decomp), direction)
            if (matchDecomp(decomp, parts)):
                return key
    return None

def matchDecomp(decomp, parts):
    return decomp in parts

# returns a list of chars in the string of the designated size
# ie: getLettersFrom("12345", 2, "r") => ["45", "34". "23", "12"]
def getLettersFrom(string, size, direction):
    if direction not in ("l", "r"):
        raise ValueError('direction must be "l" or "r"')

    if size <= 0 or size > len(string):
        return []

    parts = [string[i:i + size] for i in range(len(string) - size + 1)]

    if direction == "r":
        parts.reverse()

    return parts


"""
METHOD:
get the left most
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