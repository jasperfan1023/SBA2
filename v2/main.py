import gameManager
import pygame
pygame.init()
Game = gameManager.GameManager()
running = True
while running:
    running = Game.loop()
