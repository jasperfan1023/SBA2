import pygame
from functions import *
import screens
import state
pygame.init()
screen = pygame.display.set_mode((500,500),pygame.RESIZABLE)
Screens = screens.Screens()
canva = Screens.get_screen()
clock = pygame.time.Clock()
running = True

while running:
    canva = Screens.get_screen()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_pos = mouse_pos_cal(canva.get_size(),screen.get_size(),pygame.mouse.get_pos())
            canva.onClick(mouse_pos)
            print(pygame.mouse.get_pos(),mouse_pos)
    screen.fill("#FFFFFF")
    canva.loop()
    size,pos = resizing(canva.get_size(),screen.get_size())
    screen.blit(pygame.transform.smoothscale(canva,size),pos)
    pygame.display.flip()
    dt = clock.tick(60)