import tkinter as tk

import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
relative_path = os.path.join(current_dir, '../decomps')
key_dir = os.path.abspath(relative_path)
# add to sys.path
if key_dir not in sys.path:
    sys.path.append(key_dir)

from key import getChar
from TBhash import getPossibleChars
from countFailed import sortByFrequency

root = tk.Tk()

WIDTH = 1854
HEIGHT = 1086
AREA = WIDTH*HEIGHT

CENTER = WIDTH //2


BORDER = HEIGHT // 10
KEY_RAD = BORDER //3.5

KEYBOARD_START = HEIGHT //2

FONT_SIZE = int(KEY_RAD)

MAGICEYE_YCOOR = BORDER
MAGICEYE_WIDTH = 4*FONT_SIZE + (FONT_SIZE//2)
MAGICEYE_XCOOR = WIDTH - BORDER //2 - MAGICEYE_WIDTH

MAGICEYE_PADDING = FONT_SIZE // 2

MAGICEYE_HEIGHT = 2*MAGICEYE_WIDTH + 4*MAGICEYE_PADDING


CURSOR = 0

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack(fill = tk.BOTH, expand = True)


numClicked = 0
toFind = [(0,0),(0,0)]

def magicEye(possibleChars):
    canvas.create_rectangle(MAGICEYE_XCOOR, MAGICEYE_YCOOR, 
                            MAGICEYE_XCOOR+MAGICEYE_WIDTH, MAGICEYE_YCOOR+MAGICEYE_HEIGHT)
    charCoors = []

    step_x = (MAGICEYE_WIDTH - 2*MAGICEYE_PADDING)//2
    step_y = (MAGICEYE_HEIGHT - 2*MAGICEYE_PADDING)//4
    
    xcoor = MAGICEYE_XCOOR+ 2*MAGICEYE_PADDING + step_x
    ycoor = MAGICEYE_YCOOR+ 2*MAGICEYE_PADDING

    for i in range(2):
        for j in range(4):
            charCoors.append((xcoor,ycoor))
            canvas.create_text(xcoor - int(MAGICEYE_PADDING * 1.5), ycoor + MAGICEYE_PADDING, text=str(4*i+j+1), font=("TkDefaultFont", FONT_SIZE // 3)) 
            ycoor += step_y
        xcoor -= step_x
        ycoor = MAGICEYE_YCOOR+ 2*MAGICEYE_PADDING
    
    for i in range(len(possibleChars)):
        me_char = canvas.create_text(charCoors[i][0], charCoors[i][1], text=possibleChars[i], font=("TkDefaultFont", FONT_SIZE), tags="ME_char")
        canvas.tag_bind(me_char, "<Button-1>", lambda e, char = possibleChars[i]: on_ME_click(e, char))
        

def on_ME_click(e, i):
    global CURSOR
    step = FONT_SIZE * 1.5

    xcoor = BORDER + CURSOR * step
    ycoor = BORDER

    canvas.create_text(xcoor, ycoor, text=i, tags = "printed_char", font=("TkDefaultFont", FONT_SIZE))

    CURSOR += 1

    global numClicked, toFind

    clicked_keys = [getKey(toFind[0]), getKey(toFind[1])]

    for key in clicked_keys:
        if key != None:
            changeColorButton(key)

    numClicked = 0
    toFind = [(0,0),(0,0)]

    canvas.delete("ME_char")
    

def makeKey(xcoor, ycoor, x, y, char):    
    button = canvas.create_oval(xcoor - KEY_RAD, ycoor - KEY_RAD,
                              xcoor + KEY_RAD, ycoor + KEY_RAD, fill="black", tags = (str(x),str(y), f"key_{x}_{y}"))
    text = canvas.create_text(xcoor, ycoor, text=char, fill="white", font=("TkDefaultFont", FONT_SIZE // 2), tags = (str(x), str(y)))                          
    canvas.tag_bind(button, "<Button-1>", lambda e, i=button: on_key_click(e, i))
    canvas.tag_bind(text, "<Button-1>", lambda e, i=button: on_key_click(e, i))

def on_key_click(event, item):
    global numClicked, toFind
    y = int(canvas.gettags("current")[1])
    if numClicked == 0:        
        if y < 4: # if its a top key
            tl_tofind = (int(canvas.gettags("current")[0]), y)
            toFind[0] = tl_tofind
            changeColorButton(item)
            numClicked += 1
        else:
            print("First select a top key")
    elif numClicked == 1:
        if y > 3: # if its a bottom key
            br_tofind = (int(canvas.gettags("current")[0]), y)
            toFind[1] = br_tofind
            changeColorButton(item)
            numClicked += 1

            printChar(toFind[0],toFind[1])
        else:
            print("Select a bottom key")


def printChar(tl, br):
    possibleChars = getPossibleChars(tl, br)
    possibleChars = sortByFrequency(possibleChars)
    magicEye(possibleChars[0:8])

def changeColorButton(item):
    color = canvas.itemcget(item, "fill")
    if (color == "black"):
        canvas.itemconfig(item, fill="red")
    else:
        canvas.itemconfig(item, fill="black") 

def makeKeyboardLine(ycoor, y, numKeys):
    start = BORDER
    end = WIDTH - BORDER + 1 # inclusive bound

    step = (end-start) // (numKeys-1)
    xcoor = start

    for x in range(1,numKeys+1):
        makeKey(xcoor, ycoor, x, y, getChar(x,y))
        xcoor += step

def makeKeyboard():
    start = KEYBOARD_START+ BORDER
    end = HEIGHT- BORDER + 1 #inclusive bound

    ycoors = range(start, end, (end-start) // 5)
    
    makeKeyboardLine(ycoors[0], 1, 12)
    makeKeyboardLine(ycoors[1], 2, 12)
    makeKeyboardLine(ycoors[2], 3, 12)
    makeKeyboardLine(ycoors[3], 4, 13)
    makeKeyboardLine(ycoors[4], 5, 14)

def resetPressed():
    xcoor = MAGICEYE_XCOOR
    ycoor = MAGICEYE_YCOOR - BORDER//1.5
    width = MAGICEYE_WIDTH
    height = width //2

    x_center = xcoor + (width //2)
    y_center = ycoor + (height //2)

    button = canvas.create_rectangle(xcoor, ycoor, xcoor + width, ycoor+height)
    text = canvas.create_text(x_center , y_center, text="reset", font=("TkDefaultFont", FONT_SIZE))

    canvas.tag_bind(button, "<Button-1>", lambda e, i=button: on_reset_click())
    canvas.tag_bind(text, "<Button-1>", lambda e, i=button: on_reset_click())

    magicEye([])


def on_reset_click():
    global numClicked, toFind

    clicked_keys = [getKey(toFind[0]), getKey(toFind[1])]

    for key in clicked_keys:
        if key != None:
            changeColorButton(key)

    numClicked = 0
    toFind = [(0,0),(0,0)]

    canvas.delete("ME_char")
    canvas.delete("printed_char")

def getKey(key_tag):
    if key_tag != (0,0):
        tag_str = f"key_{key_tag[0]}_{key_tag[1]}"
        return canvas.find_withtag(tag_str)
    return None
    

def on_resize(event):
    global WIDTH, HEIGHT, AREA, CENTER, BORDER, KEY_RAD, KEYBOARD_START, FONT_SIZE, MAGICEYE_YCOOR, MAGICEYE_WIDTH, MAGICEYE_XCOOR, MAGICEYE_PADDING, MAGICEYE_HEIGHT

    if WIDTH == event.width and HEIGHT == event.height:
        return
    else:
        WIDTH = event.width
        HEIGHT = event.height

        AREA = WIDTH*HEIGHT
        CENTER = WIDTH //2

        BORDER = HEIGHT // 10
        KEY_RAD = BORDER //3.5

        KEYBOARD_START = HEIGHT //2

        FONT_SIZE = int(KEY_RAD)

        MAGICEYE_YCOOR = BORDER
        MAGICEYE_WIDTH = 4*FONT_SIZE + (FONT_SIZE//2)
        MAGICEYE_XCOOR = WIDTH - BORDER //2 - MAGICEYE_WIDTH

        MAGICEYE_PADDING = FONT_SIZE // 2

        MAGICEYE_HEIGHT = 2*MAGICEYE_WIDTH + 4*MAGICEYE_PADDING
    
    canvas.delete("all")
    makeKeyboard()
    magicEye([])
    resetPressed()


canvas.bind("<Configure>", on_resize)


root.mainloop()