import tkinter as tk

import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
relative_path = os.path.join(current_dir, '../hanzicraft/src')
key_dir = os.path.abspath(relative_path)
# add to sys.path
if key_dir not in sys.path:
    sys.path.append(key_dir)

from key import getChar
from TBhash import getPossibleChars

root = tk.Tk()

WIDTH = 1854
HEIGHT = 1086
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack(fill = tk.BOTH, expand = True)

BORDER = HEIGHT // 10
KEY_RAD = BORDER //3.5

KEYBOARD_START = HEIGHT //2

def makeKey(xcoor, ycoor, x, y, char):
    print(f"xcoor: {xcoor}, ycoor: {ycoor}")
    
    button = canvas.create_oval(xcoor - KEY_RAD, ycoor - KEY_RAD,
                              xcoor + KEY_RAD, ycoor + KEY_RAD, fill="black", tags = (x,y))
    text = canvas.create_text(xcoor, ycoor, text=char, fill="white", tags = (x, y))                          
    canvas.tag_bind(button, "<Button-1>", lambda e, i=button: on_click(e, i))

def on_click(event, item):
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
        makeKey(xcoor, ycoor, x, y, getChar(x,y).char)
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

def on_resize(event):
    global WIDTH, HEIGHT
    if WIDTH == event.width and HEIGHT == event.height:
        return
    else:
        WIDTH = event.width
        HEIGHT = event.height
    
    canvas.delete("all")
    makeKeyboard()


canvas.bind("<Configure>", on_resize)
makeKeyboard()

root.mainloop()