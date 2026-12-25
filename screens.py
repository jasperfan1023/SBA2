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
                                    ),
            "SaveButton": Button(self.manager.save_and_quit,
                                                          (1200,50,200,200),
                                                          "Save",
                                                          image="Quit",
                                                          draw=(1,0,0,0)
                                                          ),
            "Leaderboard": Button(self.manager.open_leaderboard,
                                       (40,50,200,200),
                                       "Leaderboard",
                                       image="Leaderboard",
                                       draw=(1,0,0,0)
                                       ),
            
        }
        self.image = pygame.image.load_sized_svg("images/Start.svg",(1440,2160)).convert_alpha()
    def loop(self):
        self.blit(self.image,(0,0,1440,2160))
        super().loop()
class SettingScreen(Screen):
    def onInit(self):
        self.items = {
            "HomeButton": Button(self.manager.finish_settings,(40,50,200,200),"Home",image="Home",fontsize=100,draw=(1,0,0,0)),
            "SETTING_text": Display((220,50,1000,200),text="Settings",draw=(0,0,1,0),fontsize=100),
            "Box1": Display((220,300,1000,200),draw=(0,1,0,0)),
            "CodeLength": MagicDisplay(self.manager.currentCol,(220,300,800,200),"Code Length: ",draw=(0,0,1,0),fontsize=75),
            "AddCodeLength": DisableButton(self.manager.increaseCol,self.manager.isColMax,(1020,300,200,100),"+",fontsize=100),
            "MinusCodeLength": DisableButton(self.manager.decreaseCol,self.manager.isColMin,(1020,400,200,100),"-",fontsize=100),
            "Box2": Display((220,500,1000,200),draw=(0,1,0,0)),
            "MaxTurn": MagicDisplay(self.manager.currentRow,(220,500,800,200),"No. of Guesses: ",draw=(0,0,1,0),fontsize=75),
            "AddTurn": DisableButton(self.manager.increaseRow,self.manager.isRowMax,(1020,500,200,100),"+",fontsize=100),
            "MinusTurn": DisableButton(self.manager.decreaseRow,self.manager.isRowMin,(1020,600,200,100),"-",fontsize=100),
            "Box3": Display((220,700,1000,200),draw=(0,1,0,0)),
            "Numbered_Pegs": Display((220,700,800,200),"Numbered Pegs: ",draw=(0,0,1,0),fontsize=75),
            "Numbered_Pegs_Toggle": Toggle(self.manager.toggle_numbered_pegs,self.manager.isPegNumbered,(1020,700,200,200)),
            "Box4": Display((220,900,1000,200),draw=(0,1,0,0)),
            "Allow_duplicates": Display((220,900,800,200),"Duplicated Colours: ",draw=(0,0,1,0),fontsize=75),
            "Allow_Duplicates_Toggle": Toggle(self.manager.toggle_allow_duplicates,self.manager.isDuplicateAllowed,(1020,900,200,200))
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
            "Tutorial": Button(self.manager.tutorial,
                           (40,50,200,200),
                           "Tutorial",
                           image="Tutorial",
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
                                   ),
            "Home": Button(self.manager.home,
                                    (1200,50,200,200),
                                    "Home",
                                    image="Home",
                                    draw=(1,0,0,0)
                                    ),
            
        }
    def loop(self):
        self.fill("#AEC6FF")
        for name,item in self.items.items():
            if self.manager.game.state == "Playing" and name == "Home":
                continue
            if self.manager.game.state != "Playing" and name == "PauseButton":
                continue
            item.loop(self)
    def onClick(self):
        if self.manager.game.state == "Playing":
            self.items["PauseButton"].checkClick(self)
        else:
            self.items["Home"].checkClick(self)
        self.items["Tutorial"].checkClick(self)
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
                            (620,50,200,200),
                            "Home",
                            image="Home",
                            draw=(1,0,0,0)
                            ),
            "Back": Button(lambda:self.manager.changeScreen("GameScreen"),
                                        (40,50,200,200),
                                        "Back",
                                        image="Back",
                                        draw=(1,0,0,0)
                                        ),
            "Box1": Display(rect=(120,380,1200,800),draw=(0,1,0,0)),
            "Text1": MagicDisplay(
                            get_value=self.manager.gameover_message,
                            rect=(220,380,1000,200),
                            draw=(0,0,1,0),
                            fontsize=100),
            "Text2": MagicDisplay(
                                        get_value=self.manager.gameover_message2,
                                        rect=(220,780,1000,200),
                                        draw=(0,0,1,0),
                                        fontsize=100),
            "startButton": Button(self.manager.new_game,
                                  (220,1280,1000,200),
                                  "Start new game",
                                  fontsize=100
                                  ),
            "Win_streak": MagicDisplay(self.manager.get_win_streak,
                                  (220,980,1000,200),
                                  "Win streak: ",
                                  fontsize=100,
                                  draw = (0,1,1,0),
                                  ),
            "Code": None,
            "SaveButton": Button(self.manager.save_and_quit,
                                              (1200,50,200,200),
                                              "Save",
                                              image="Quit",
                                              draw=(1,0,0,0)
                                              ),
            "SettingButton": Button(lambda:self.manager.changeScreen("SettingScreen"),
                                                (220,1580,1000,200),
                                                "Settings",
                                                fontsize=100
                                                )
        }
class LeaderboardScreen(Screen):
    def onInit(self):
        self.items = {
            "Home": Button(self.manager.home,
                                        (40,50,200,200),
                                        "Home",
                                        image="Home",
                                        draw=(1,0,0,0)
                                        ),
            "Text1": Display((220,50,1000,200),text="Leaderboard",draw=(0,0,1,0),fontsize=100),
            "Leaderboard": LeaderboardDisplay()
        }
class TutorialScreen(Screen):
    def onInit(self):
        self.items = {
            "Tutorial": Button(self.manager.continue_game,
                            (40,50,200,200),
                            "Tutorial",
                            image="Tutorial",
                            draw=(1,0,0,0)
                            ),
            "ContinueButton": Button(self.manager.continue_game,
                                      (1200,50,200,200),
                                      "Continue",
                                      image="Continue",
                                      draw=(1,0,0,0)
                                      ),
            "Clock": Clock(self.manager.get_timer_time,(270,20,900,150)),
            "Text1": Display(rect=(0,300,1440,1000),
                             text="1. Start from the bottom row\n2. Click on a peg\n3. Select a colour from the colour plate\n4. After choosing color for the whole row,\n    Click the \"Guess\" button to summit\n5. Result will be shown on the right\n    Each BLACK represents one peg with\n    Both correct colour and position\n    Each WHITE represents one peg with\n    Correct colur only\n",
                             fontsize = 75,
                             draw = (0,0,1,0)
                             )

        }