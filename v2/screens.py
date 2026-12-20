import pygame
from UITemplates import *
class Screen(pygame.Surface):
    def __init__(self,manager,size=(1440,2160)):
        super().__init__(size,flags=pygame.SRCALPHA)
        self.manager = manager
        self.onInit()
    def onInit(self):
        self.items = {}
    def loop(self):
        self.fill("#FFFFFF")
        for name,item in self.items.items():
            item.loop(self)
    def onClick(self):
        for name,item in self.items.items():
            item.checkClick(self)





class StartScreen(Screen):
    def onInit(self):
        self.items = {
            "startButton": Button(self.manager.new_game,
                                  (100,100,100,100),
                                  "Start new game"
                                  ),
            "SettingButton": Button(lambda:self.manager.changeScreen("SettingScreen"),
                                    (300,100,100,100),
                                    "Settings"
                                    )
            
        }
class SettingScreen(Screen):
    pass
class GameScreen(Screen):
    def onInit(self):
        self.items = {
            
        }