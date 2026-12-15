import pygame
from functions import mouse_pos_cal
class Object:
    def __init__(self,size=(0,0),pos=(0,0),colour=(255,255,255),text="",textcolour=(0,0,0),fontsize=200,children=[],rel_size=(0,0),rel_pos=(0,0)):
        self.pos = pos
        self.size = size
        self.colour = colour
        self.text = text
        self.children = list(children)
        self.rect = pygame.Rect(self.pos,self.size)
        self.textcolour = textcolour
        self.font = pygame.font.SysFont("arial",fontsize)
    def add_child(self,child):
        self.children.append(child)
    def draw(self,screen,state):
        pygame.draw.rect(screen,self.colour,self.rect)
        text = self.font.render(self.text,True,self.textcolour)
        textRect = text.get_rect()
        textRect.center = self.rect.center
        screen.blit(text,textRect)
    def checkClick(self,screen,state,mouse_pos):
        if self.rect.collidepoint(mouse_pos):
            self.onClick(screen,state)
        for child in self.children:
            child.checkClick(screen,state)
    def onClick(self,screen,state):
        pass
    def checkHover(self,screen,state):
        for child in self.children:
            child.checkClick(screen,state)
    def onHover(self,screen,state):
        pass

class StartButton(Object):
    def __init__(self,size=(1000,200),pos=(220,980),colour=(255,255,255),text="Start",screenstate={}):
        super().__init__(size,pos,colour,text)
        self.screenstate = screenstate
    def onClick(self,screen,state):
        self.screenstate["current_screen"] = "Screen"
