import gameManager
import pygame

Game = gameManager.GameManager()
Game.init()
running = True
while running:
    running = Game.loop()
