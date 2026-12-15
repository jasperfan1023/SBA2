import pygame
from functions import *
import screens
pygame.init()
screen = pygame.display.set_mode((500,500),pygame.RESIZABLE)
canva = screens.Screen()
clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((255,255,255))
    size,pos = resizing(canva.get_size(),screen.get_size())
    screen.blit(pygame.transform.scale(canva,size),pos)
    pygame.display.flip()
    clock.tick(60)