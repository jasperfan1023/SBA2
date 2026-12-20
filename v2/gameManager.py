import game
import screens
import pygame
from calculations import *
class GameManager:
    def __init__(self):
        self.game = None
        self.settings = {
            "row": 12,
            "col": 4,
            "allow_duplicates": False,
            "colours": {}
        }
        self.current_screen = "StartScreen"
        self.screens = {
            "StartScreen": screens.StartScreen(self)
        }

        self.init()
    @property
    def get_screen(self):
        return self.screens[self.current_screen]
    def new_game(self):
        self.game = game.Game(self)
    def changeScreen(self,target):
        self.current_screen = target
    def init(self):
        pygame.init()
        self.screen = pygame.display.set_mode((500,500),pygame.RESIZABLE)
        pygame.display.set_caption("Mastermind")
        self.clock = pygame.time.Clock()
        self.dt = 0 
        self.mouse_pos = (-1,-1)
    def loop(self):
        canva = self.get_screen
        self.mouse_pos = mouse_pos_cal(canva.get_size(),self.screen.get_size(),pygame.mouse.get_pos())
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.MOUSEBUTTONDOWN:
                canva.onClick()
        self.screen.fill("#FFFFFF")
        canva.loop()
        size,pos = resizing(canva.get_size(),self.screen.get_size())
        self.screen.blit(pygame.transform.smoothscale(canva,size),pos)
        pygame.display.flip()
        self.dt = self.clock.tick(60)
        return True
