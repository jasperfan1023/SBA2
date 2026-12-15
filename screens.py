import pygame
import objects

class Screen(pygame.Surface):
    def __init__(self,size=(1440,2160)):
        super().__init__(size,flags=pygame.SRCALPHA)
        self.objects = []
    def add_objects(self,*objects):
        for object in objects:
            self.objects.append(object)
    def loop(self,state):
        for object in self.objects:
            object.checkHover(self,state)
            object.draw(self,state)
    def onClick(self,state,mouse_pos):
        for object in self.objects:
            object.checkClick(self,state,mouse_pos)
class StartScreen(Screen):
    def __init__(self):
        super().__init__()
        self.fill((127,127,255))
        self.add_objects(objects.StartButton(screenstate=states))
pygame.init()
states = {"current_screen": "StartScreen"
         }
screens = {"Screen": Screen(),
           "StartScreen": StartScreen()
           }


def currentScreen():
    return screens[states["current_screen"]]