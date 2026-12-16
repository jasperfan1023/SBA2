import pygame
from functions import mouse_pos_cal
import state
import math
class Object:
    def __init__(self,size=(0,0),pos=(0,0),colour=(255,255,255),text="",textcolour=(0,0,0),fontsize=200,children=[],rel_size=(0,0),rel_pos=(0,0),shape="rect"):
        self.pos = pos
        self.size = size
        self.colour = colour
        self.text = text
        self.children = list(children)
        self.rect = pygame.Rect(self.pos,self.size)
        self.textcolour = textcolour
        self.font = pygame.font.SysFont("arial",fontsize)
        self.rel_pos = rel_pos
        self.rel_size = rel_size
        self.shape = shape
    def add_child(self,child):
        child.rect = pygame.Rect(self.rect[0]+self.rect[2]*child.rel_pos[0],self.rect[1]+self.rect[3]*child.rel_pos[1],self.rect[2]*child.rel_size[0],self.rect[3]*child.rel_size[1])
        self.children.append(child)    
    def draw(self,screen):
        if self.shape == "rect":
            pygame.draw.rect(screen,self.colour,self.rect)
        if self.shape == "circle":
            self.rect.height = self.rect.width
            pygame.draw.rect(screen,self.colour,self.rect,border_radius=self.rect.height)
        text = self.font.render(self.text,True,self.textcolour)
        textRect = text.get_rect()
        textRect.center = self.rect.center
        screen.blit(text,textRect)
        self.drawChild(screen)
    def drawChild(self,screen):
        for child in self.children:
            child.draw(screen)
    def checkClick(self,screen,mouse_pos):
        if self.rect.collidepoint(mouse_pos):
            self.onClick(screen)
        for child in self.children:
            child.checkClick(screen,mouse_pos)
    def onClick(self,screen):
        pass
    def checkHover(self,screen):
        for child in self.children:
            child.checkHover(screen)
    def onHover(self,screen):
        pass

class StartButton(Object):
    def __init__(self,size=(1000,200),pos=(220,980),colour=(255,255,255),text="Start"):
        super().__init__(size,pos,colour,text)
        self.add_child(Object(colour=(255,0,0),text="Enter",rel_size=(0.2,0.2),rel_pos=(0.9,0.9),fontsize=30,shape="circle"))
    def onClick(self,screen):
        state.current_screen = "GameScreen"
    def draw(self,screen):
        if state.game_state == "None":
            self.text = "New Game"
        else:
            self.text = "Continue"
        pygame.draw.rect(screen,self.colour,self.rect)
        text = self.font.render(self.text,True,self.textcolour)
        textRect = text.get_rect()
        textRect.center = self.rect.center
        screen.blit(text,textRect)
        self.drawChild(screen)
class Colours(Object):
    def __init__(self,value,Game):
        super().__init__(colour=state.colours[value])
        self.game = Game
    def onClick(self, screen):
        peg = self.game.selected
        self.game.board[peg.row][peg.col] = self.colour
        self.game.select_state = 0

class ColourPlate(Object):
    def __init__(self,Game):
        super().__init__()
        colours = state.colours
        self.no_colours = len(colours)-1
        self.game = Game
        for i in range(self.no_colours):
            self.add_child(Colours(colour=colours[i+1],Game=Game))
    def draw(self, screen):
        row = math.ceil(math.sqrt(self.no_colours/4))
        col = 4*row
        if self.game.select_state == 1:
            peg = self.game.selected
            if peg.selected:
                size = (peg.rect[2]*(row+1),peg.rect[2]*(col+1))
                pos = (peg.rect[0]+2*peg.rect[2]+size[0],peg.rect[1]-peg.rect-size[1])
                self.rect = pygame.Rect(pos,size)
                pygame.draw.rect(screen,self.colour,self.rect)
class Pegs(Object):
    def __init__(self,row,col,Game,size=(50,50),pos=(0,0),colour=(127,127,127)):
        super().__init__(size,pos,colour)
        self.row = row
        self.col = col
        self.game = Game
    def checkClick(self, screen, mouse_pos):
            if self.rect.collidepoint(mouse_pos):
                self.onClick(screen)
            else:
                self.selected = False
            for child in self.children:
                child.checkClick(screen,mouse_pos)
    def onClick(self,screen):
        self.selected = True
        if self.game.select_state in (0,1):
            self.game.selected = self
            self.game.select_state == 1
    def draw(self,screen):
        self.rect.height = self.rect.width
        self.colour = state.colours[self.game.board[self.row][self.col]]
        pygame.draw.rect(screen,self.colour,self.rect,border_radius=self.rect.height)
        text = self.font.render(self.text,True,self.textcolour)
        textRect = text.get_rect()
        textRect.center = self.rect.center
        screen.blit(text,textRect)
        self.drawChild(screen)
class Row(Object):
    def __int__(self,row,col,rel_pos,rel_size):
        super().__init__(rel_pos=rel_pos,rel_size=rel_size)
        
class Board(Object):
    def __init__(self,Game):
        self.game = Game
        self.row = Game.row
        self.col = Game.col
        self.size = (0,0)
        self.pos = (0,0)
        for i in range(self.row):
            for j in range(self.col):
                pass
