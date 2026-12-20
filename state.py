import pygame
pygame.init()
current_screen = "StartScreen"
game_state = "None"
current_game = None
colours = {
    -1: "#D3D3D3",
    1: "#FF0000",
    2: "#FFA500",
    3: "#FFFF00",
    4: "#00FF00",
    5: "#87CEEB",
    6: "#0000FF",
    7: "#8F00FF",
    8: "#FFC0CB"
}
row = 12
col = 4
allow_duplicates = False