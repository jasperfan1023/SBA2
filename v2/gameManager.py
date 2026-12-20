import game
import screens
import pygame
from calculations import *
from timer import Timer
class GameManager:
    def __init__(self):
        self.game = None
        self.settings = {
            "row": 12,
            "col": 4,
            "allow_duplicates": False,
            "colours": ["#D3D3D3",
                        "#FF0000",
                        "#FFA500",
                        "#FFFF00",
                        "#00FF00",
                        "#87CEEB",
                        "#0000FF",
                        "#8F00FF",
                        "#FFC0CB"]
        }
        self.current_screen = "StartScreen"
        self.screen = pygame.display.set_mode((500,500),pygame.RESIZABLE)
        self.screens = {
                        "StartScreen": screens.StartScreen(self),
                        "GameScreen": screens.GameScreen(self),
                        "SettingScreen": screens.SettingScreen(self),
                        "PausedScreen": screens.PausedScreen(self)
                        }
        pygame.display.set_caption("Mastermind")
        self.clock = pygame.time.Clock()
        self.dt = 0 
        self.mouse_pos = (-1,-1)
        self.timer = Timer()
        self.timer.resume()
    @property
    def get_screen(self):
        return self.screens[self.current_screen]
    def loop(self):
        canva = self.get_screen
        self.mouse_pos = mouse_pos_cal(canva.get_size(),self.screen.get_size(),pygame.mouse.get_pos())
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.MOUSEBUTTONDOWN:
                canva.onClick()
        self.screen.fill("#000000")
        canva.loop()
        size,pos = resizing(canva.get_size(),self.screen.get_size())
        self.screen.blit(pygame.transform.smoothscale(canva,size),pos)
        pygame.display.flip()
        self.dt = self.clock.tick(60)
        self.timer.update(self.dt)
        return True



    def new_game(self):
        self.game = game.Game(self)
        self.changeScreen("GameScreen")
        self.timer.reset()
    def changeScreen(self,target):
        self.current_screen = target
    def pause_game(self):
        self.timer.pause()
        self.changeScreen("PausedScreen")
    def get_timer_time(self):
        return (self.timer.minute,self.timer.second)






