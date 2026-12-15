import pygame
pygame.init()
screen = pygame.display.set_mode((480,720),pygame.SCALED | pygame.RESIZABLE)
canva = pygame.Surface((100,100))
canva.fill((0,0,255))
clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        #if event.type == pygame.MOUSE
    screen.fill((255,255,255))
    screen.blit(canva,(0,0))
    pygame.display.flip()
    clock.tick(60)