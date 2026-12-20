import pygame
import UIobjects
import state
import game
class Screen(pygame.Surface):
    def __init__(self,size=(1440,2160)):
        super().__init__(size,flags=pygame.SRCALPHA)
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
    def __init__(self):
        super().__init__()
        self.add_objects(UIobjects.StartButton())
class GameScreen(Screen):
    def __init__(self):
        super().__init__()
        self.new_game()
        self.board = UIobjects.Board()
        self.colourPlate = UIobjects.ColourPlate()
        self.add_objects(self.board,
                         self.colourPlate,
                         UIobjects.Home(),
                         UIobjects.Enter(),
                         UIobjects.Pause()
                         )
    def new_game(self):
        self.game = game.Game(state.row,state.col)
        state.current_game = self.game
        self.game.generate_random_code(state.allow_duplicates)
class GameOverScreen(Screen):
    def __init__(self):
        super().__init__()
        
class GamePausedScreen(Screen):
    def __init__(self):
        super().__init__()
class SettingScreen(Screen):
    def __init__(self):
        super().__init__()


class Screens:
    def __init__(self):
        self.screen_list = {"StartScreen": StartScreen(),
            "GameScreen": GameScreen(),
            "GameOverScreen": GameOverScreen(),
            "GamePausedScreen": GamePausedScreen()
            }
    def get_screen(self):
        return self.screen_list[state.current_screen]