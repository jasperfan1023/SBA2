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
            "ContinueButton": DisableButton(self.manager.resume_game,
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
        self.blit(self.image,(0,0,1440,2160))
        super().loop()
class SettingScreen(Screen):
    def onInit(self):
        self.items = {
            "HomeButton": Button(self.manager.home,(40,50,200,200),"Home",image="Home",fontsize=100,draw=(1,0,0,0))
        }
class GameScreen(Screen):
    def onInit(self):
        self.items = {
            "PauseButton": Button(self.manager.pause_game,
                                  (1200,50,200,200),
                                  "Pause",
                                  image="Pause",
                                  draw=(1,0,0,0)
                                  ),
            "Clock": Clock(self.manager.get_timer_time,(270,20,900,150)),
            "Home": Button(self.manager.home,
                           (40,50,200,200),
                           "Home",
                           image="Home",
                           draw=(1,0,0,0)
                           ),
            
            "Board": None,
            "ColourPlate": None,
            "Enter": DisableButton(self.manager.guess,
                                   self.manager.isGuessValid,
                                   (320,1920,800,160),
                                   "Guess",
                                   fontsize=100,
                                   width=30
                                   )
            
        }
    def loop(self):
        self.fill("#AEC6FF")
        super().loop()
    def onClick(self):
        self.items["PauseButton"].checkClick(self)
        self.items["Home"].checkClick(self)
        self.items["ColourPlate"].checkClick(self)
        self.items["Board"].checkClick(self)
        self.items["Enter"].checkClick(self)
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
                                  (1200,50,200,200),
                                  "Save",
                                  image="Quit",
                                  draw=(1,0,0,0)
                                  ),
                "Home": Button(self.manager.home,
                                    (40,50,200,200),
                                    "Home",
                                    image="Home",
                                    draw=(1,0,0,0)
                                    ),
                "Clock": Clock(self.manager.get_timer_time,(270,20,900,150))
            }
class GameOverScreen(Screen):
    def onInit(self):
        self.items = {
            "Home": Button(self.manager.home,
                            (40,50,200,200),
                            "Home",
                            image="Home",
                            draw=(1,0,0,0)
                            ),
            "startButton": Button(self.manager.new_game,
                                  (220,980,1000,200),
                                  "Start new game",
                                  fontsize=100
                                  ),
            "Win_streak": MagicDisplay(self.manager.get_win_streak,
                                  (220,680,1000,200),
                                  "Win streak: ",
                                  fontsize=100,
                                  draw = (0,1,1,0),
                                  )
        }