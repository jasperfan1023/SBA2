import pygame
import objects
import state
import game
class Screen(pygame.Surface):
    def __init__(self,size=(1440,2160)):
        super().__init__(size,flags=pygame.SRCALPHA)
        self.objects = []
    def add_objects(self,*objects):
        for object in objects:
            self.objects.append(object)
    def loop(self):
        self.fill((255,255,0))
        for object in self.objects:
            object.checkHover(self)
            object.draw(self)
    def onClick(self,mouse_pos):
        for object in self.objects:
            object.checkClick(self,mouse_pos)
class StartScreen(Screen):
    def __init__(self):
        super().__init__()
        
        self.add_objects(objects.StartButton())
class GameScreen(Screen):
    def __init__(self):
        super().__init__()
        self.new_game()
        board = objects.Board(self.game)
        colourPlate = objects.ColourPlate(self.game)
        self.objects = []
        self.add_objects(board,colourPlate)
    def new_game(self):
        self.game = game.Game(state.row,state.col)
        self.game.generate_random_code(state.allow_duplicates)
class SettingScreen(Screen):
    def __init__(self):
        super().__init__()
pygame.init()
screens = {"Screen": Screen(),
           "StartScreen": StartScreen(),
           "GameScreen": GameScreen()
           }
def get_current_screen():
    return screens[state.current_screen]