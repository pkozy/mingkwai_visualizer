import tkinter as tk

root = tk.Tk()

WIDTH = 1280
HEIGHT = 720
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack()

KEY_RAD = 20
BORDER = 100

KEYBOARD_START = 300

def on_click(event, item):
    color = canvas.itemcget(item, "fill")
    if (color == "black"):
        canvas.itemconfig(item, fill="red")
    else:
        canvas.itemconfig(item, fill="black")

for x in range(BORDER, WIDTH - BORDER, (WIDTH - 2 * BORDER) // 12):
    for y in range(BORDER + KEYBOARD_START, HEIGHT - BORDER, (HEIGHT - 2 * BORDER - 300) // 5):
        item = canvas.create_oval(x - KEY_RAD, y - KEY_RAD,
                                  x + KEY_RAD, y + KEY_RAD, fill="black")
        canvas.tag_bind(item, "<Button-1>", lambda e, i=item: on_click(e, i))

root.mainloop()