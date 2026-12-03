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
脚鼎盈戳奰腳覊乛建鵟鈞鋼銷鈔釒釣銅入鈎鍵釵錫鎮鎢鈍鏡欽鉀銳錦銹鍋鑽鎂鈴鈣鐲鑰釧載錢鑄全銀鉅錄鎔錐鎳鍊鋸釘鑼糴錳釦針鐵鋅鋪鍾錯鈕鋒鈉鐘汆銘鈿銲銓鑲鉛鈾錨釗鑑鋁獲凸肢貫股鶻腹肪脆肱胸腿臢骨骰胞腰脫腸髓臉肥膠肌肺腋腌膜腴腕膨胱廻膈骸胰膀臘骯腮剮皿膊腺臆體豚膿胎肝膩脯脛肘肚臊腦肛胖臟咼胆腑腫膝膽胭胚脾腔腥脹膳脂膻髒膾臚膛脈翠民那丑尋習已忍彌改刀粥敢強巽弱刃己强引戮艮召巳司弧鬻羽忌翌弓翯翼刁弔邵疆翟張弼卲愍巴彊憨彈弛羿弭异勠㠯卍翣ㄧ弘帚翜劭弦翳髮鬆鬈鬍蠶ㄭ灊髯鬅歐鷗毆熙髲髢甌髴鬘髽鬢髭髳髡髹鬚鬣髦鬃肆長醫匽慝郾髫匹匿髻區鬋鬐鬟匾要職耶聚栗票ㄎ聆耳耿聯聽聒粟爾取娶聊恥聖賈聰覃聘剽飄耽聶番孟瓢璽疋顳覈覆ㄞ鄹亟乃預胥蛋戣丞了登承孩及鼐子戤孑甬疎孤癸勇凳發烝孔疏孺飛孖楘※黻鴇獒螯聱熬贅鰲敖恿予豫鄧孓孫刴朶孜孕卺栽哉專鏊疑眞欵虜先慮肄戲皆虐虧獻韋膚鸕虔比虎處顱頃虞穎肅覷𣶏彪贊匕斷劇盧隶旨虛酇聿盡毖劃書韜虖壑畫熲坒犇甡澁對難懟鄞弗堇業鄴鑿芈羋散勤也歎叢覲黹黄黼艴費ㄈ艱|ㄨ¥以收勦ㄐ狀爿妝獎劵乜$乚敝臧蹩斃幣ㄆ將裝漿牀壯槳醬奘牆或戒曳戎瞥戔戈盞划惑戉彧鳥覺卯ㄟ卵ㄝㄋㄚㄛㄅㄔㄉㄙㄜㄊㆭㄢㄡ貿孵ㄑㄖㄕㄣㄗㄤㄒㄥㄘ卿學留嚳卬ㄌㄇ斲劉ㄍㄏㄓㄩ翻禹鄱廷蜑奉春泰尞尤奏秦拳豢眷尬蠢券飬卷鷯龙雄剝祭彝录匁鴝攵雊彖彙然敻彘蠡曶询災§邕巢剿雝甾畿猜犯必邲獨狽猾獵犭狼梟狗狡鳧烏狎狠猗獅猥狄狂猶島狹獪猴狐躭猛獄裊皛驫ゑ-岀¤祇禱禍祺祝祈祉祿祜福祠祀神祚祥祖視祁禮社禪禧朔X玆尥汎漑槊塑羶心濶慂滙濬澣
夃习毌冎翏敃殹镸兓巸氶飞业叀雐鬳肀虚兟豦㕡丵丩龹戕厷彔彑肰讠礻屰欮疌叚马丱菐㢟肋朁戜録惢巤誊孨歰买䙴耴赞㡭勈医纟头𦋹㇁㇋㇆㇅㇖龴㇎㇎㇋㇆㇆㇆㇆𠁼㇁𠂎⺶𠈌㇌㇃㇌㇌㇏㇏㇏巜㇌㇌㇌㇃㇌㇠㇠㇏幷㇌㇏㇌㇉㇏㇏幷㇠㇌㇌㇌㇃㇃㇃㇃㇠㇏㇏㇏㇌歮㇃㇏𦥑㇠㇃㇌㇏㇏䖵㇌㇌㇏㇌㇏㇃㇌㇃㇃
"""
#print(char_decomp.findTL('脚'))

if __name__ == "__main__":
    countFailed()   
    #print(format("鼎"))
