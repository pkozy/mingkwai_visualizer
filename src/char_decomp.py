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

MK_CHARS_FILE ='../files/mk_dict.txt'

with open(MK_CHARS_FILE, 'r') as mkfile:
    MK_CHARS = mkfile.read()

def format(element, elements):
    char = getChar(element)
    decomp = getDecomp(element)
    top_left = findTL(decomp, elements)
    bottom_right = findBR(decomp, elements)
    op = "{\"character\":\"" + char + "\", \"top_left\":\"" + top_left + "\", \"bottom_right\":\"" + bottom_right + "\"},\n"
    return op

def getChar(element):
    return element["character"]

def findTL(decomp, elements):
    left_most = getLeftMost(decomp)
    if (left_most == "？"):
        return left_most
    if (MK_TOP_KEYS.find(left_most) != -1 or INDECOMPOSABLE.find(left_most) != -1):
        return left_most
    next_decomp = findDecomp(left_most, elements)
    if next_decomp == None:
        return left_most
    return findTL(findDecomp(left_most, elements), elements)

def findBR(decomp, elements):
    right_most = getRightMost(decomp)
    if (right_most == "？"):
        return right_most
    if (MK_BOTTOM_KEYS.find(right_most) != -1 or INDECOMPOSABLE.find(right_most) != -1):
        return right_most
    next_decomp = findDecomp(right_most, elements)
    if next_decomp == None:
        return right_most
    return findBR(findDecomp(right_most, elements), elements)


## EXPECTS TBSCRUB ELEMENT
def getTL(TBelement):
    return TBelement["top_left"]

## EXPECTS TBSCRUB ELEMENT
def getBR(TBelement):
    return TBelement["bottom_right"]

def getLeftMost(decomp):
    i = 0
    curr = decomp[i]
    while(curr != None and IDC.find(curr) != -1): #while valid and while its a IDC
        i+=1
        curr = decomp[i]
    return curr

def getRightMost(decomp):
    if (decomp != None):
        return decomp[-1]
    return None

def getDecomp(element):
    return element["decomposition"]

def findDecomp(char, elements):
    for el in elements:
        if (el["character"] == char):
            return el["decomposition"]
    print("invalid char: " + char)
    return None
