import char_decomp
import files
from KeyNotFoundException import KeyNotFoundException


# import decomposer
import hanzipy
from hanzipy.dictionary import HanziDictionary
dictionary = HanziDictionary()

errorPath = "../files/missingChars.txt"
tbPath = "../files/TBscrub.json"
tlPath = "../files/TLdict.json" 
brPath = "../files/BRdict.json"


def sortByFrequency(chars):
    def freq(c):
        try:
            return dictionary.get_character_frequency(c)["number"]
        except (KeyError, hanzipy.exceptions.NotAHanziCharacter) as e:
            return 1000000
    
    return "".join(sorted(chars, key=freq))
    

def format(char):
    top_left = char_decomp.findTL(char)
    bottom_right = char_decomp.findBR(char)
    op = "{\"character\":\"" + char + "\", \"top_left\":\"" + top_left.char + "\", \"bottom_right\":\"" + bottom_right.char + "\"},\n"
    return op



def countFailed():
    errFile = open(errorPath, 'w')
    errFile.write("")
    
    failed = ""

    count_skipped = 0
    count_recorded = 0

    for char in char_decomp.MK_CHARS:
        print(f"hi this is char {count_recorded + count_skipped} {char}")
        try:
            char_decomp.findTL(char)
            count_recorded += 1
        except KeyNotFoundException:
            failed += char
            count_skipped += 1

    failed = sortByFrequency(failed)
    errFile.write(failed)

    print("TL skipped: " + str(count_skipped))
    print("TL recorded: " + str(count_recorded))
    # count_skipped = 0
    # count_recorded = 0

    # for char in char_decomp.MK_CHARS:
    #     try:
    #         char_decomp.findBR(char)
    #         count_recorded += 1
    #     except KeyNotFoundException:
    #         #print(char)
    #         count_skipped += 1

    # print("BR skipped: " + str(count_skipped))
    # print("BR recorded: " + str(count_recorded))

    errFile.close()


"""
了以要也對子那發學心長民已全業业將头體或己先及比處入神建必區社马司書強强難張取覺飛飞改收聯斷裝引醫医專費划孩巴留黄錢職狀獨彈錯承預習习福獲龙疑异劉銀买犯鐵敢登歐散畫耳慮銷鍾劇票录彔春予禮聖尋載孫鎮卷祖翻骨弱雄刀虛虚虎貿尤針忍狂猛乃耶赞幣獻勇召猶獎烏鏡弗鳥狗孔翼聚泰孤災奉蛋秦皆壯番鍵貫券肅奏勤戒孟獄猜惑鋼鄧询廷艱祝狠韋聰鋒祥濶叢旨獵戈狼盧虧銅拳彌膚隶銳羽疎疏丑匹忌聊錦豫剝鈴卵狹卿疆塑賈錫銘鍋禧孕盈欽恥翠猴蠢禪獅狄弓聘鈎弦釘巢釣狐祿栽彪祈肆虜鑰禱熙娶鈞穎鑄斃栗弘漿剿妝鉛鈔耽虐狡凳鈕耿鑿刃熬瞥骸頃尬哉蠶聶盞匿髓邵虔凸粟禹虞槳戳鈣顱眷鑲粥鈍弧錐鋸猾狽醬鈾
"""
#print(char_decomp.findTL('脚'))

if __name__ == "__main__":
    countFailed()   
    #print(format("了"))
