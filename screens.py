import pygame
import UIobjects
import state
import game
class Screen(pygame.Surface):
    def __init__(self,manager,size=(1440,2160)):
        super().__init__(size,flags=pygame.SRCALPHA)
        self.manager = manager
        self.objects = []
        self.prev_screen = None
    def add_objects(self,*objects):
        for object in objects:
            self.objects.append(object)
    def loop(self):
        if self.prev_screen != state.current_screen:
            self.onOpen()
            self.prev_screen = state.current_screen
        self.fill("#87CEEB")
        for object in self.objects:
            object.loop()
            object.checkHover(self)
            object.draw(self)
    def onClick(self,mouse_pos):
        for object in self.objects:
            object.checkClick(self,mouse_pos)
    def onOpen(self):
        pass
class StartScreen(Screen):
    def __init__(self,manager):
        super().__init__(manager)
        self.add_objects(UIobjects.StartButton(onClick=self.manager.new_game))
class GameScreen(Screen):
    def __init__(self,manager):
        super().__init__(manager)
        self.game = state.current_game
        self.board = UIobjects.Board()
        self.colourPlate = UIobjects.ColourPlate()
        self.add_objects(self.board,
                         self.colourPlate,
                         UIobjects.Home(),
                         UIobjects.Enter(),
                         UIobjects.Pause()
                         )
    def new_game(self):
        self.game = state.current_game
        self.board = UIobjects.Board()
        self.colourPlate = UIobjects.ColourPlate()
class GameOverScreen(Screen):
    def __init__(self,manager):
        super().__init__(manager)
        
class GamePausedScreen(Screen):
    def __init__(self,manager):
        super().__init__(manager)
class SettingScreen(Screen):
    def __init__(self,manager):
        super().__init__(manager)


class Screens:
    def __init__(self):
        self.screen_list = {"StartScreen": StartScreen(self),
            "GameScreen": GameScreen(self),
            "GameOverScreen": GameOverScreen(self),
            "GamePausedScreen": GamePausedScreen(self)
            }
    def get_screen(self):
        return self.screen_list[state.current_screen]
    def new_game(self):
        if state.current_screen == "StartScreen":
            state.current_game = game.Game.new_game()
            self.screen_list["GameScreen"].new_game()
            state.current_screen = "GameScreen"