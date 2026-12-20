import pygame
import state
import math
import random
import functions
import game
class Object:
    def __init__(self,size=(0,0),pos=(0,0),colour="#FFFFFF",text="",textcolour="#000000",fontsize=50,children=[],rel_size=(0,0),rel_pos=(0,0),shape="rect",onClick=None):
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
        self.image = None
        self.on_click = onClick
    def add_child(self,child):
        self.children.append(child)    
    def draw(self,screen):
        if self.image != None:
            screen.blit(self.image,self.rect)
            return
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
        if self.on_click:
            self.on_click()
    def checkHover(self,screen):
        for child in self.children:
            child.checkHover(screen)
    def onHover(self,screen):
        pass
    def renderChild(self):
        for child in self.children:
            child.rect = pygame.Rect(self.rect[0]+self.rect[2]*child.rel_pos[0],self.rect[1]+self.rect[3]*child.rel_pos[1],self.rect[2]*child.rel_size[0],self.rect[3]*child.rel_size[1])
            child.renderChild()
    def loop(self):
        pass

class StartButton(Object):
    def __init__(self,size=(1000,200),pos=(220,980),colour="#FFFFFF",text="New Game",onClick=None):
        super().__init__(size,pos,colour,text,onClick=onClick)
        #self.add_child(Object(colour=(255,0,0),text="Enter",rel_size=(0.2,0.2),rel_pos=(0.9,0.9),fontsize=30,shape="circle"))
        self.renderChild()
class Colours(Object):
    def __init__(self,value):
        super().__init__(colour=state.colours[value],size=(40,40))
        self.value = value
    def onClick(self, screen):
        game = state.current_game
        if game.select_state == 1:
            peg = game.selected
            #self.game.board.update(peg.row,peg.col,self.value)
            game.update_board(peg.row,peg.col,self.value)
            game.select_state = 0

class ColourPlate(Object):
    def __init__(self):
        super().__init__()
        colours = state.colours
        self.no_colours = len(colours)-1
        for i in range(self.no_colours):
            self.add_child(Colours(value=i+1))
    def draw(self, screen):
        game = state.current_game
        self.row = math.ceil(math.sqrt(self.no_colours/4))
        self.col = math.ceil(self.no_colours/self.row)
        if game.select_state == 1:
            peg = game.selected
            if peg.selected:
                self.size = (40*(self.col+1),40*(self.row+1))
                pos = (peg.rect[0]-30,peg.rect[1]-30-self.size[1])
                self.rect = pygame.Rect(pos,self.size)
                pygame.draw.rect(screen,self.colour,self.rect)
                self.renderChild()
                self.drawChild(screen)
    def renderChild(self):
        for i,child in enumerate(self.children):
            child.rect = pygame.Rect(functions.distribute(size1=self.rect[2:4],pos1=self.rect[0:2],size2=child.size,total_num=(self.col,self.row),index=(i%self.col,i//self.col)))
class Pegs(Object):
    def __init__(self,row,col,size=(100,100),pos=(0,0),colour=(127,127,127)):
        super().__init__(size,pos,colour)
        self.row = row
        self.col = col
        self.selected = False
    def checkClick(self, screen, mouse_pos):
        if self.rect.collidepoint(mouse_pos):
            self.onClick(screen)
        else:
            self.selected = False
        for child in self.children:
            child.checkClick(screen,mouse_pos)
    def onClick(self,screen):
        game = state.current_game
        if game.current_row == self.row:
            self.selected = True
            if game.select_state in (0,1):
                game.selected = self
                game.select_state = 1
    def draw(self,screen):
        #self.rect.height = self.rect.width
        game = state.current_game
        self.colour = state.colours[game.board.index(self.row,self.col)]
        pygame.draw.rect(screen,self.colour,self.rect,border_radius=self.rect.height)
        if self.selected:
            pygame.draw.rect(screen,"#FFFFFF",self.rect,border_radius=self.rect.height,width=10)
        text = self.font.render(self.text,True,self.textcolour)
        textRect = text.get_rect()
        textRect.center = self.rect.center
        screen.blit(text,textRect)
        self.drawChild(screen)
class Row(Object):
    def __init__(self,row,col,rel_pos,rel_size):
        super().__init__(rel_pos=rel_pos,rel_size=rel_size)
        self.colour = "#BC7E3F"
        self.row = row
        self.col = col
        for j in range(self.col):
            t = Pegs(self.row,j)
            self.add_child(t)
    def renderChild(self):
        for child in self.children:
            child.rect = pygame.Rect(functions.distribute((self.rect[2],self.rect[3]),(self.rect[0],self.rect[1]),child.size,(self.col,1),(child.col,0)))
            child.renderChild()
    def draw(self,screen):
        if self.row == state.current_game.current_row:
            colour = pygame.Color(self.colour).lerp("#FFFFFF",0.5)
        else:
            colour = self.colour
        pygame.draw.rect(screen,colour,self.rect)
        text = self.font.render(self.text,True,self.textcolour)
        textRect = text.get_rect()
        textRect.center = self.rect.center
        screen.blit(text,textRect)
        self.drawChild(screen)
class KeyPeg(Object):
    def __init__(self,row,col):
        super().__init__(size=(50,50))
        self.row = row
        self.col = col
    def draw(self,screen):
        self.rect.height = self.rect.width
        black,white = state.current_game.keyPegs.get_row(self.row)
        if self.col < black:
            self.colour = "#000000"
        elif self.col < black + white:
            self.colour = "#FFFFFF"
        else:
            self.colour = state.colours[-1]
        pygame.draw.rect(screen,self.colour,self.rect,border_radius=self.rect.height)
        text = self.font.render(self.text,True,self.textcolour)
        textRect = text.get_rect()
        textRect.center = self.rect.center
        screen.blit(text,textRect)
        self.drawChild(screen)
class KeyPegRow(Object):
    def __init__(self,row,col,rel_pos,rel_size):
        super().__init__(rel_pos=rel_pos,rel_size=rel_size)
        self.colour = "#BC7E3F"
        self.row = row
        self.col = col
        for j in range(self.col):
            self.add_child(KeyPeg(self.row,j))
    def renderChild(self):
        row = 2
        col = math.ceil(self.col/2)
        for child in self.children:
            child.rect = pygame.Rect(functions.distribute((self.rect[2],self.rect[3]),(self.rect[0],self.rect[1]),child.size,(col,row),(child.col%col,child.col//col)))
            child.renderChild()
class Board(Object):
    def __init__(self):
        super().__init__(pos=(220,300))
        game = state.current_game
        self.row = game.row
        self.col = game.col
        padding_y = 0.1/self.row
        y = (1-padding_y*self.row)/self.row
        padding_x = 0.01
        self.size,new_pos = functions.resizing((self.col*3/2,self.row),(1000,1600))
        print(self.size,new_pos)
        self.pos = (220+new_pos[0],300+new_pos[1])
        self.rect = pygame.Rect(self.pos,self.size)
        for i in range(self.row):
            k = Row(row=i,col=self.col,rel_pos=(0+padding_x,(y+padding_y)*i+padding_y),rel_size=(2/3-padding_x*2,y))
            self.add_child(k)
            t = KeyPegRow(row=i,col=self.col,rel_pos=(2/3+padding_x,(y+padding_y)*i+padding_y),rel_size=(1/3-padding_x*2,y))
            self.add_child(t)
        self.renderChild()
    def checkClick(self,screen,mouse_pos):
        if state.current_game.state != "Playing":
            return False
        if self.rect.collidepoint(mouse_pos):
            self.onClick(screen)
        for child in self.children:
            child.checkClick(screen,mouse_pos)
class Enter(Object):
    def __init__(self):
        super().__init__(size=(400,100),pos=(520,2000))
    def onClick(self, screen):
        if not state.current_game.reveal_score():
            state.current_game.guess_state = "Invaild"
    def draw(self,screen):
        pygame.draw.rect(screen,self.colour,self.rect)
        text = self.font.render(state.current_game.guess_state,True,self.textcolour)
        textRect = text.get_rect()
        textRect.center = self.rect.center
        screen.blit(text,textRect)
class Home(Object):
    def __init__(self):
        super().__init__(size=(200,200),pos=(0,0),text="home")
        self.image = pygame.image.load_sized_svg("images/Home.svg",(self.size)).convert_alpha()
    def onClick(self,screen):
        if state.current_screen == "GameScreen":
            state.current_game.state = "Paused"
        state.current_screen = "StartScreen"
    def load_image(self):
        self.image = pygame.image.load("images/Home.svg").convert_alpha()
class Pause(Object):
    def __init__(self):
        super().__init__(size=(200,200),pos=(1240,0),text="pause")
        self.image = pygame.image.load_sized_svg("images/Pause.svg",(self.size)).convert_alpha()
    def onClick(self,screen):
        if state.current_screen == "GameScreen" and state.current_game.state == "Playing":
            state.current_game.state = "Paused"
        state.current_screen = "GamePausedScreen"
class Continue(Object):
    def __init__(self):
        super().__init__(size=(200,200),pos=(1240,0),text="continue")
    def onClick(self,screen):
        if state.current_screen == "GamePausedScreen" and state.current_game.state == "Paused":
            state.current_game.state = "Playing"
        state.current_screen = "GameScreen"

