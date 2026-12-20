import pygame
class Screen(pygame.Surface):
    def __init__(self,manager,size=(1440,2160)):
        super().__init__(size,flags=pygame.SRCALPHA)
        self.manager = manager
        self.onInit()
    def onInit(self):
        self.items = []
    def loop(self):
        for item in self.items:
            item.loop(self.manager)
    def onClick(self):
        for item in self.items:
            item.checkClick(self.manager)
class StartScreen(Screen):
    pass
class SettingScreen(Screen):
    pass
class GameScreen(Screen):
    pass