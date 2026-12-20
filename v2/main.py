import gameManager
import pygame
pygame.init()
Game = gameManager.GameManager()
while True:
    Game.loop()
