import pygame
pygame.init()
current_screen = "StartScreen"
game_state = "None"
current_game = None
colours = {
    -1: (127,127,127),
    1: (255,0,0),
    2: (192,63,0),
    3: (255,255,0),
    4: (0,255,0),
    5: (0,255,255),
    6: (0,0,255),
    7: (255,0,255),
    8: (255,192,192)
}
row = 12
col = 4
allow_duplicates = False