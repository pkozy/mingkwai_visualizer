import json
import files
import char_decomp
from key import Key
from KeyNotFoundException import KeyNotFoundException

IN_FILE = '../files/dictionary.json'
OP_FILE = '../files/mk_tree_decomps.json' 
MK_CHARS_FILE ='../files/mk_dict.txt'
INDECOMPOSABLE = "⺀⺈⺌⺍⺗⺮⺼㔾一丨丶丿乙乚乛亅人亻入八冖凵刁匸厂厶又士夊女孑寸已幺廴廾弋弓心戈手旡毋母氏灬爫牙牛瓦疋矛罓而臼艹衤襾覀訁身辶釒鸟龜龶"
MK_KEYS = "忄木 扌 艹㇔㇒⺮人𠆢亻宀冖雨⻗門田罒目日口弋丨⺌小㇗凵山廾川牛⺊𰀁十七丰龶𰀁土一厂丆又マ乙㇇几丁丅丌厂㇕尸冂囗丶氵丷八冫乂衤亠疒广㇒𰃦ノ㇛㇜厶⺈𠂉亅𠂇力爫㇒千戶𠂋𠂆八人乂丶厶女ノ丨十龶丰廾阝一土口囗凵冂月灬力乚儿心弋寸辰木末小"
RADICAL = "一丨丶丿乙亅二亠人儿入八冂冖冫几凵刀力勹匕匚匸十卜卩厂厶又口囗土士夂夊夕大女子宀寸小尢尸屮山巛工己巾干幺广廴廾弋弓彐彡彳心戈戶手支攴文斗斤方无日曰月木欠止歹殳毋比毛氏气水火爪父爻爿片牙牛犬玄玉瓜瓦甘生用田疋疒癶白皮皿目矛矢石示禸禾穴立竹米糸缶网羊羽老而耒耳聿肉臣自至臼舌舛舟艮色艸虍虫血行衣襾見角言谷豆豕豸貝赤走足身車辛辰辵邑酉釆里金長門阜隶隹雨靑非面革韋韭音頁風飛食首香馬骨高髟鬥鬯鬲鬼魚鳥鹵鹿麥麻黃黍黑黹黽鼎鼓鼠鼻齊齒龍龜龠"
IDC = "⿰⿱⿲⿳⿴⿵⿶⿷⿸⿹⿺⿻x"
bottom_left_enclosures = [
            Key("龰㇏", ["龰", "辶", "㇏"], (4,1)),
            Key("乚", ["乚", "㇂"], (5,6))
            ]

def getPartEnd(decomp):
    if decomp[0] not in IDC:
        return 1
    
    leftEnd = getPartEnd(decomp[1:])
    rightPart = decomp[(1+leftEnd):]

    return 1 + leftEnd + getPartEnd(rightPart)
    


## for idc ⿹⿵. expects starting idc
def double(decomp):
    # index of when right branch begins
    leftEnd = getPartEnd(decomp[1:]) + 1 

    # cut off right branch
    decomp = decomp[:leftEnd]

    return decomp + decomp[1:leftEnd]


def handleTRenlcosure(char, decomp):
    partStart = decomp.index("⿹")
    partEnd = getPartEnd(decomp[partStart:])+1
    part = decomp[partStart:partEnd]
    part = double(part)
    return decomp[:partStart] + part + decomp[partEnd:] 

def handleBLenclosure(char, decomp):
    compStart = decomp.index("⿺")
    compEnd = compStart + getPartEnd(decomp[compStart:])
    comp = decomp[compStart:compEnd]

    if comp[1] in "廴乚辶":
        return decomp[:compStart] + swapBranches(comp)
    else:
        # getting the left branch of comp
        compLeftStart = compStart+1
        compLeftEnd = compLeftStart + getPartEnd(decomp[compLeftStart:])
        compLeft = decomp[compLeftStart:compLeftEnd]
        
        try:
            br = char_decomp.findBR(compLeft)
            if br.coor in [(4,1), (5,6)]: # if BR is in 廴乚辶
                comp = "x" + char_decomp.findTL(compLeft).char[0] + br.char[0]
                return decomp[:compStart] + comp + decomp[compEnd:]
        except Exception:
            print(f"{char} blew up in handleBLenclosure")
        return decomp

# if the left branch of ⿵ is not an enclosure key, double it
def handleUpperEnclosure(char, decomp):
    compStart = decomp.index("⿵")
    compEnd = compStart + getPartEnd(decomp[compStart:])
    comp = decomp[compStart:compEnd]

    if comp[1] not in "門鬥几冂":
        # getting the left branch of comp
        compLeftStart = compStart+1
        compLeftEnd = compLeftStart + getPartEnd(decomp[compLeftStart:])
        compLeft = decomp[compLeftStart:compLeftEnd]
        
        try:
            tl = char_decomp.findTL(compLeft)
            if tl.coor not in [(1,10), (2,8), (2,12)]: # if TL isnt in 門鬥几冂
                comp = double(comp)
                return decomp[:compStart] + comp + decomp[compEnd:]
        except Exception:
            print(f"{char} blew up in handleUpperEnclosure")
    
    return decomp

def fixMiscChar(char, decomp):
    if char == "臧":
        printing = True 

    if char == "然": decomp = "⿰⺈犬灬"
    if char == "全": decomp = "⿱𠆢玉"
    if char == "犭": decomp = "⿻？？"
    if char == "敢": decomp = "⿰⿱丅耳攵"
    if char == "耳": decomp = "⿻丌二"
    if char == "哉": decomp = "⿹⿱十戈口"
    if char == "栽": decomp = "⿹⿱十戈木"
    if char == "畿": decomp = "⿹⿱幺戈田"
    if char == "玉": decomp = "⿻王王"
    if char == "尤": decomp = "⿻尢尢"
    if char == "年": decomp = "⿻⿻㇒干？"
    if char == "真": decomp = "⿱十八"
    if char == "几": decomp = "x儿儿"
    if char == "平": decomp = "x干干"
    if char == "干": decomp = "⿱一丨"
    if char == "才": decomp = "⿻一亅"
    if char == "命": decomp = "⿱𠆢㇆"
    if char == "金": decomp = "⿱人x一一"
    if char == "斗": decomp = "x⺀丨"
    if char == "華": decomp = "⿱艹x十十"
    if char == "乎": decomp = "x㇒亅"
    if char == "聿": decomp = "⿱肀十"
    if char == "州": decomp = "⿻㇒川"
    if char == "升": decomp = "⿻㇒丨"
    if char == "匀": decomp = "x勹勹"
    if char == "為": decomp = "⿱爫灬"
    if char == "爪": decomp = "x⺁㇂"
    if char == "罔": decomp = "⿵冂⿱一亡"
    if char == "贏": decomp = "⿱吂⿲月貝几"
    if char == "兆": decomp = "⿻儿儿"
    if char == "弱": decomp = "⿰⿹弓弓⿹弓弓"
    if char == "廌": decomp = "⿸鹿灬"
    if char == "子": decomp = "⿻了了"
    if char == "气": decomp = "⿱𠂉㇂"
    if char == "月": decomp = "⿵冂月"

    if "⿹" in decomp and "灬" not in decomp:
        decomp = handleTRenlcosure(char, decomp)

    if "⿺" in decomp:
        decomp = handleBLenclosure(char, decomp)

    if "⿵" in decomp:
        decomp = handleUpperEnclosure(char, decomp)
                
    return decomp

def main():
    with open(MK_CHARS_FILE, 'r') as mkfile:
        MK_CHARS = mkfile.read()


    print(f"羣 in mkchars: {"羣" in MK_CHARS}")
    with open(IN_FILE, 'r') as infile:
        elements = json.load(infile)
        ## incorrect decomps ##
    

    with open(OP_FILE, 'w') as opfile:
        opfile.write('[\n')
        for el in elements:
            char = el["character"]
            if (char in MK_CHARS or char in INDECOMPOSABLE or char in MK_KEYS or char in RADICAL): #if its in MK OR indecomposable OR an MK key OR a radical, its needed
                ## misc checks
                decomp = el["decomposition"]
                decomp = decomp.replace("⺼", "月")

                decomp = fixMiscChar(char, decomp)

                opfile.write("{\"character\":\"" + char + "\", \"decomposition\":\"" + decomp + "\"},\n")

        ## missing chars ##
        opfile.write("{\"character\":\"" + "吅" + "\", \"decomposition\":\"" + "⿰口口" + "\"},\n")
        opfile.write("{\"character\":\"" + "㗊" + "\", \"decomposition\":\"" + "⿱吅吅" + "\"},\n")
    files.endList(OP_FILE)


def swapBranches(decomp):
    if len(decomp) <= 1:
        print(f"ERROR! cannot swap the branches of {decomp}")
        return
    
    leftPartEnd = getPartEnd(decomp[1]) + 1
    leftPart = decomp[1:leftPartEnd]

    rightPartEnd = leftPartEnd + getPartEnd(decomp[leftPartEnd:])
    rightPart = decomp[leftPartEnd:rightPartEnd]

    return decomp[0] + rightPart + leftPart

if __name__ == "__main__":
    main()
    #print(fixMiscChar("匙", "⿺是匕"))  
    

