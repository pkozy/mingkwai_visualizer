import json
import os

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
IDC = "⿰⿱⿲⿳⿴⿵⿶⿷⿸⿹⿺⿻"

def format(element, elements):
    char = getChar(element)
    decomp = getDecomp(element)
    top_left = getTL(decomp, elements)
    bottom_right = getBR(decomp, elements)
    op = "{\"character\":\"" + char + "\", \"top_left\":\"" + top_left + "\", \"bottom_right\":\"" + bottom_right + "\"},\n"
    return op

def getChar(element):
    return element["character"]

def getTL(decomp, elements):
    right_most = getRightMost(decomp)
    if (right_most == "？"):
        return right_most
    if (MK_BOTTOM_KEYS.find(right_most) != -1):
        return right_most
    return getBR(findDecomp(right_most, elements), elements)

def getBR(decomp, elements):
    right_most = getRightMost(decomp)
    if (right_most == "？"):
        return right_most
    if (MK_BOTTOM_KEYS.find(right_most) != -1):
        return right_most
    return getBR(findDecomp(right_most, elements), elements)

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
        

with open('files/scrubbed.json', 'r') as source:
    elements = json.load(source)

opfile = open('files/TBscrub.json', 'w')

opfile.write("[\n")
for el in elements:
    opfile.write(format(el, elements))
opfile.write("{}]")
opfile.close()



