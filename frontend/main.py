import pygame

# pygame setup
pygame.init()
screen = pygame.display.set_mode((1280, 720))

running = True

KEY_RAD = 20
BORDER = 100

left_bound = BORDER
right_bound = screen.get_width() - BORDER
top_bound = BORDER
bottom_bound = screen.get_height() - BORDER

keyboard_start = top_bound + 300

def drawKey(x, y, r):
    pygame.draw.circle(screen, "black", pygame.Vector2(x, y), r)

screen.fill("white")

for i in range(left_bound, right_bound, int((right_bound-left_bound) / 12)):
    for j in range(keyboard_start, bottom_bound, int((bottom_bound-keyboard_start) / 5)):
        drawKey(i, j, KEY_RAD)

pygame.display.flip()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()


