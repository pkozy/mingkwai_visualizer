from key import KEYS

import add_tree_decomp
import files
import decompose_graphically
from KeyNotFoundException import KeyNotFoundException


## CONSTANTS ##

IDC = "⿰⿱⿲⿳⿴⿵⿶⿷⿸⿹⿺⿻x"

MK_CHARS_FILE ='../files/mk_dict.txt'
GRAPHICAL_DECOMP_FILE = '../files/mk_graph_decomps.json'
TREE_DECOMP_FILE = '../files/mk_tree_decomps.json'

MK_CHARS = files.loadFile(MK_CHARS_FILE)
GRAPHICAL_DECOMPS = files.loadGraphDecomp(GRAPHICAL_DECOMP_FILE)
ONCE_DECOMPS = files.loadOnceDecomp(GRAPHICAL_DECOMP_FILE)
TREE_DECOMPS = files.loadTreeDecomp(TREE_DECOMP_FILE)

## Technical ##

def findTL(char):
    return findExtreme("l", char)

def findBR(char):
    return findExtreme("r", char)

def findExtreme(direction, char):
    #print(f"hello decomping {char}")
    key = matchKey(char, direction)
    if key != None:
        return key

    tree_decomp = findTreeDecomp(char)
    
    if tree_decomp == None:
        #print("tree decomp None")
        if char not in MK_CHARS: 
        # the error SHOULD come from the fact that its not an MKchar. if that isnt it, something weird is up
            print(f"hi wtf {char}")
            #commenting this out bc i think we have everything we need in mk_dict
            #updateTreeDecomps(char) 
        else:
            tree_decomp = findGraphicalDecomp(char)
        #raise Exception("invalid char: " + char)

    #print(tree_decomp)
    # SINGLE QUESTION MARK #
    if tree_decomp == "？":
        #print("tree decomp single ?")
        return handleSingleQuestion(char, direction)

    # NOT SINGLE Q MARK, GET EXTREME #
    if direction == "l":
        extreme = getLeftMost(tree_decomp)
    else: # direction is r
        extreme = getRightMost(tree_decomp)

    #print(f"ok extreme is {extreme}")
    # EXTREME IS ? #
    if extreme == "？":
        return handleQuestionAtExtreme(char, tree_decomp, extreme, direction)

    return findExtreme(direction, extreme)

"""
To handle a tree decomposition that is a single question mark: 
1) get graphical decomp
2 ) if one of the keys matches part of the graphical decomp, return that key. else, error
"""
def handleSingleQuestion(char, direction):
    graph_decomp = findGraphicalDecomp(char)
    for graph_decomp_part in graph_decomp:
        partKey = matchKey(graph_decomp_part, direction)
        if partKey != None:
            return partKey
    raise KeyNotFoundException(f"this shouldn't happen! handleSingleQuestion({char}) has not matched any keys!")

"""
To handle question marks at the extremes
- save the other chars as impossible
    - get decomp_once of character. throw out the impossible and noglyphavailable, then take leftmost/rightmost, say candidate.
    - if the candidate is a key
        - return that key
    - else, repeat until decomp_once is the same as og.
    - get graphical decomp
        - if one of the keys matches part of the graphical decomp, return that key
            - check the graphical decomp starting from the LEFT for TL, RIGHT for BR
        - else, error
"""
def handleQuestionAtExtreme(candidate, tree_decomp, extreme, direction):
    #print(f"hi there {candidate}")
    decomp_once = findOnceDecomp(candidate)

    if direction == "l":
        extremeIndex = 0
    else: extremeIndex = -1

    while decomp_once[extremeIndex] != candidate:
        impossible = cleanDecompToList(tree_decomp, extreme)
        #print(f"impossible:{impossible}")
        clean_decomp_once = cleanDecompToList(decomp_once, impossible)
        #print(f"clean_decomp_once: {clean_decomp_once}")

        if not clean_decomp_once: ## if empty
            """ just try matching graphs to one of the keys """
            old_candidate = candidate
            if direction == "l":
                candidate = findGraphicalDecomp(old_candidate)[0]
            else:
                candidate = findGraphicalDecomp(old_candidate)[-1]
            if not candidate:
                #print("hello?")
                raise KeyNotFoundException(f"this shouldn't happen! in findTL (handleQuestionAtExtreme), the extreme of {old_candidate} is ? but clean_decomp_once ({clean_decomp_once}) is empty AND couldn't find graphical decomp ({findGraphicalDecomp(old_candidate)})!!")
            elif candidate == old_candidate:
                raise KeyNotFoundException(f"this shouldn't happen! in findTL (handleQuestionAtExtreme), the extreme of {old_candidate} is ? but clean_decomp_once ({clean_decomp_once}) is empty AND couldn't find graphical decomp ({findGraphicalDecomp(old_candidate)}) is the same as the candidate!!")

        else:
            candidate = clean_decomp_once[extremeIndex]
        candidate_key = matchKey(candidate, direction)
        if candidate_key != None:
            return candidate_key
        decomp_once = findOnceDecomp(candidate)

    # can't be broken further, so check graphical
    graph_decomp = findGraphicalDecomp(candidate)
    key = matchKey(graph_decomp, direction)
    if key is None:
        raise KeyNotFoundException(f"this shouldn't happen! in findExtreme (handleQuestionAtExtreme), we've gone as far as we can in treedecomps to {candidate}, but the graph_decomp={graph_decomp} didn't match any keys!!")
    return key

def cleanDecompToList(decomp, charsToRemove=""):
    clean = []
    for c in decomp:
        if c not in IDC and c not in charsToRemove and c != "Noglyphavailable":
            clean.append(c)
    return clean


## Technical Helpers ##

# checks if any of the keys decomps match the char
# returns key if it does, otherwise null
def matchKey(char, direction):
    for key in KEYS:
        if isValidForDirection(key, direction):
            for decomp in key.decomp:
                parts = getLettersFrom(char, len(decomp), direction)
                if (decomp in parts):
                    return key
    return None

def isValidForDirection(key, direction):
    if direction == "l":
        return key.isTop()
    else:
        return key.isBottom()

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

def findTreeDecomp(char):
    return TREE_DECOMPS.get(char)

def updateTreeDecomps(char):
    print(f"adding {char} to mk_dict and mk_tree_decomp.") 
    add_tree_decomp.addChar(char)
    TREE_DECOMPS = files.loadTreeDecomp(TREE_DECOMP_FILE)

def findGraphicalDecomp(char):
    decomp = GRAPHICAL_DECOMPS.get(char)
    if decomp == None:
        raise KeyNotFoundException("invalid char: " + char)
    return decomp

def findOnceDecomp(char):
    decomp = ONCE_DECOMPS.get(char)
    if decomp == None:
        raise KeyNotFoundException("invalid char: " + char)
    return decomp

## GENERIC GETTERS ##

def getChar(element):
    return element["character"]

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



## EXPECTS TBSCRUB ELEMENT
def getTL(TBelement):
    return TBelement["top_left"]

## EXPECTS TBSCRUB ELEMENT
def getBR(TBelement):
    return TBelement["bottom_right"]




