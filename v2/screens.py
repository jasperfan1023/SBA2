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
        for name,item in self.items.items():
            item.loop(self)
    def onClick(self):
        for name,item in self.items.items():
            item.checkClick(self)





class StartScreen(Screen):
    def onInit(self):
        self.items = {
            "startButton": Button(self.manager.new_game,
                                  (220,980,1000,200),
                                  "Start new game",
                                  fontsize=100
                                  ),
            "ContinueButton": ContinueButton(self.manager.resume_game,
                                             self.manager.have_past_game,
                                  (220,1280,1000,200),
                                  "Continue last game",
                                  fontsize=100
                                  ),
            "SettingButton": Button(lambda:self.manager.changeScreen("SettingScreen"),
                                    (220,1580,1000,200),
                                    "Settings",
                                    fontsize=100
                                    )
            
        }
        self.image = pygame.image.load_sized_svg("images/Start.svg",(1440,2160)).convert_alpha()
    def loop(self):
        self.fill("#87CEEB")
        self.blit(self.image,(0,0,1440,2160))
        super().loop()
class SettingScreen(Screen):
    pass
class GameScreen(Screen):
    def onInit(self):
        self.items = {
            "PauseButton": Button(self.manager.pause_game,
                                  (1250,50,100,100),
                                  "Pause",
                                  image="Pause",
                                  draw=(1,0,0,0)
                                  ),
            "Clock": Clock(self.manager.get_timer_time,(270,20,900,150))
        }
class PausedScreen(Screen):
    def onInit(self):
            self.items = {
                "ContinueButton": Button(self.manager.continue_game,
                                      (220,580,1000,1000),
                                      "Continue",
                                      image="Continue",
                                      draw=(1,0,0,0)
                                      ),
                "SaveButton": Button(self.manager.save_and_quit,
                                  (1250,50,100,100),
                                  "Save",
                                  image=None,
                                  draw=(0,1,1,1)
                                  ),
                "Clock": Clock(self.manager.get_timer_time,(270,20,900,150))
            }