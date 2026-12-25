import pygame
from calculations import *
import math
from datetime import datetime
class Display:
    def __init__(self,rect=(0,0,0,0),text="",colour="#FFFFFF",textColour="#000000",fontsize=20,hoverColour="#D3D3D3",border_radius=-1,width=0,image=None,draw=(0,1,1,1)):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.textColour = textColour
        self.colour = colour
        self.hoverColour = hoverColour
        self.border_radius = border_radius
        self.width = width
        self.font = pygame.font.SysFont("arial",fontsize)
        if image != None: self.image = pygame.image.load_sized_svg(f"images/{image}.svg",self.rect.size).convert_alpha()
        self.drawImage = draw[0]
        self.drawRect = draw[1]
        self.drawText = draw[2]
        self.drawHover = draw[3]
    def draw_text(self,screen):
        text = self.font.render(self.text,True,self.textColour)
        textRect = text.get_rect()
        textRect.center = self.rect.center
        screen.blit(text,textRect)
    def draw(self,screen):
        pygame.draw.rect(screen,self.colour,self.rect,border_radius=self.border_radius)
    def draw_hover(self,screen):
        pygame.draw.rect(screen,self.hoverColour,self.rect,width=self.width,border_radius=self.border_radius)
    def draw_image(self,screen):
        screen.blit(self.image,self.rect)
    def loop(self,screen):
        if self.drawRect:
            self.draw(screen)
        if self.rect.collidepoint(screen.manager.mouse_pos) and self.drawHover:
            self.draw_hover(screen)
        if self.drawImage:
            self.draw_image(screen)
        if self.drawText:
            self.draw_text(screen)
    def checkClick(self,screen):
        pass
        
class Button(Display):
    def __init__(self,onClick,rect=(0,0,0,0),text="",colour="#FFFFFF",textColour="#000000",fontsize=20,hoverColour="#D3D3D3",border_radius=-1,width=0,image=None,disableColour="#E0E0E0",disableTextColour="#9E9E9E",draw=(0,1,1,1)):
        super().__init__(rect,text,colour,textColour,fontsize=fontsize,hoverColour=hoverColour,border_radius=border_radius,width=width,image=image,draw=draw)
        self.onClick = onClick
        self.disable = False
        self.disableColour = disableColour
        self.disableTextColour = disableTextColour
    def draw(self,screen):
        if self.disable:
            colour = self.disableColour
        else:
            colour = self.colour
        pygame.draw.rect(screen,colour,self.rect,border_radius=self.border_radius)
    def draw_text(self,screen):
        if self.disable:
            textColour = self.disableTextColour
        else:
            textColour = self.textColour
        text = self.font.render(self.text,True,textColour)
        textRect = text.get_rect()
        textRect.center = self.rect.center
        screen.blit(text,textRect)
    def checkClick(self,screen):
        mouse_pos = screen.manager.mouse_pos
        if not self.disable and self.rect.collidepoint(mouse_pos):
            self.onClick()
class MagicButton(Button):
    def __init__(self,onClick,get_value,rect=(0,0,0,0),text="",colour="#FFFFFF",textColour="#000000",fontsize=20,hoverColour="#D3D3D3",border_radius=-1,width=0,image=None,disableColour="#D3D3D3",disableTextColour="#9E9E9E",draw=(0,1,1,1)):
        super().__init__(onClick=onClick,rect=rect,text=text,colour=colour,textColour=textColour,fontsize=fontsize,hoverColour=hoverColour,border_radius=border_radius,width=width,image=image,disableColour=disableColour,disableTextColour=disableTextColour,draw=draw)
        self.get_value = get_value
class DisableButton(MagicButton):
    def __init__(self,onClick,get_value,rect=(0,0,0,0),text="",colour="#FFFFFF",textColour="#000000",fontsize=20,hoverColour="#D3D3D3",border_radius=-1,width=0,image=None,disableColour="#D3D3D3",disableTextColour="#9E9E9E",draw=(0,1,1,1)):
        super().__init__(onClick=onClick,get_value=get_value,rect=rect,text=text,colour=colour,textColour=textColour,fontsize=fontsize,hoverColour=hoverColour,border_radius=border_radius,width=width,image=image,disableColour=disableColour,disableTextColour=disableTextColour,draw=draw)
    def loop(self, screen):
        self.disable = not self.get_value()
        super().loop(screen)
class Clock:
    def __init__(self,get_value,rect=(0,0,0,0),colour="#000000",border_radius=-1,value=(0,0)):
        self.rect = pygame.Rect(rect)
        self.colour = colour
        self.border_radius = border_radius
        self.value = value
        self.get_value = get_value
        self.images = {}
        characters = ['0','1','2','3','4','5','6','7','8','9','colon']
        for i in characters:
            self.images[i] = pygame.image.load_sized_svg(f"images/{i}.svg",(self.rect.width/5,self.rect.height)).convert_alpha()
        self.rects = []
        for i in range(5):
            self.rects.append((
                self.rect.x+ 50 + self.rect.width*i/5,
                self.rect.y,
                self.rect.width/5,
                self.rect.height/5
            ))
    def draw(self,screen):
        pygame.draw.rect(screen,self.colour,self.rect)
        text = f"{self.value[0]%100:02d}:{self.value[1]:02d}"
        for i in range(5):
            if text[i] == ":":
                image = self.images["colon"]
            else:
                image = self.images[text[i]]
            screen.blit(image,self.rects[i])
    
    def loop(self,screen):
        self.value = self.get_value()
        self.draw(screen)
    def checkClick(self,screen):
        pass
class Pegs(MagicButton):
    def __init__(self, onClick, get_value,get_value2,index = (0,0), rect=(0, 0, 0, 0), text="", colour="#FFFFFF", textColour="#FFFFFF", fontsize=100, hoverColour="#FFFFFF", width=0, image=None, disableColour="#E0E0E0", disableTextColour="#9E9E9E", draw=(0, 1, 1, 1)):
        super().__init__(onClick, get_value, rect, text, colour, textColour, fontsize, hoverColour, int(rect[2]), width, image, disableColour, disableTextColour, draw)
        self.index = index
        self.get_value2 = get_value2
    def loop(self, screen):
        self.text,self.colour = self.get_value(self.index)  
        super().loop(screen)
        if self is screen.manager.selected_peg and screen.manager.select_state == 1:
                    self.draw_selected(screen)
    def draw_hover(self, screen):
        if self.get_value2(self.index[0]):
            super().draw_hover(screen)
    def draw_selected(self,screen):
        pygame.draw.rect(screen,"#000000",self.rect,width=3,border_radius=self.border_radius)
    def checkClick(self, screen):
        mouse_pos = screen.manager.mouse_pos
        if not self.disable and self.rect.collidepoint(mouse_pos) and self.get_value2(self.index[0]):
            self.onClick(self)
class PlateColours(Button):
    def __init__(self, onClick, get_value,  colourvalue,index=(0,0),rect=(0, 0, 0, 0), text="", colour="#FFFFFF", textColour="#FFFFFF", fontsize=100, hoverColour="#D3D3D3", border_radius=-1, width=0, image=None, disableColour="#E0E0E0", disableTextColour="#9E9E9E", draw=(0, 1, 1, 1)):
        super().__init__(onClick, rect, text, colour, textColour, fontsize, hoverColour, border_radius, width, image, disableColour, disableTextColour, draw)
        self.colour_value = colourvalue
        self.get_value = get_value
        self.index = index
    def draw_text(self, screen):
        if self.get_value():
            self.text = f"{self.colour_value+1}"
        else:
            self.text = ""
        super().draw_text(screen)
    def checkClick(self, screen):
        mouse_pos = screen.manager.mouse_pos
        if not self.disable and self.rect.collidepoint(mouse_pos):
            self.onClick(self.colour_value)
class ColourPlate(Display):
    def __init__(self, manager, get_value,rect=(0, 0, 0, 0), text="", colour="#FFFFFF", textColour="#000000", fontsize=20, hoverColour="#D3D3D3", border_radius=10, width=0, image=None, draw=(0, 1, 0, 0)):
        super().__init__(rect, text, colour, textColour, fontsize, hoverColour, border_radius, width, image, draw)
        self.manager = manager
        self.game = manager.game
        self.colours = self.game.colours
        self.get_value = get_value
        self.row = math.ceil(math.sqrt(len(self.colours)/4))
        self.col = math.ceil(len(self.colours)/self.row)
        self.rect = pygame.Rect(0,0,self.col*(100),self.row*(100))
        self.plateColours = []
        for i,colour in enumerate(self.colours):
            self.plateColours.append(PlateColours(onClick=manager.changeColour,get_value=manager.isPegNumbered,colourvalue=i,index=(i%self.col,i//self.col),colour=colour,rect=(0,0,1,1),width=3))
    def loop(self,screen):
        if (peg:=self.get_value()) != None:
            x,y,w,h = peg.rect
            self.rect = pygame.Rect(x-20,y-self.row*100-20,self.col*(100),self.row*(100))
            for i in self.plateColours:
                i.rect = pygame.Rect(distribute(self.rect.size,self.rect.topleft,i.rect.size,(self.col,self.row),i.index,(20,20),True))
        else:
            self.rect = pygame.Rect(0,0,0,0)
        if self.manager.select_state == 1:
            super().loop(screen)
            for i in self.plateColours:
                i.loop(screen)
    def draw(self, screen):
        super().draw(screen)
        pygame.draw.rect(screen,"#000000",self.rect,3,self.border_radius)
    def checkClick(self, screen):
        mouse_pos = screen.manager.mouse_pos
        if self.manager.select_state == 1:
            for i in self.plateColours:
                i.checkClick(screen)
        if self.manager.select_state == 1 and not self.rect.collidepoint(mouse_pos):
            self.manager.select_state = 0
        





class Board(Display):
    def __init__(self,manager,rect=(220,300,1000,1600), text="", colour="#E39979", textColour="#000000", fontsize=20, hoverColour="#D3D3D3", border_radius=-1, width=0, image=None, draw=(0, 1, 0, 0)):
        super().__init__(rect, text, colour, textColour, fontsize, hoverColour, border_radius, width, image, draw)
        self.game = manager.game
        self.row = self.game.row
        self.col = self.game.col
        self.items = {}
        for i in range(self.row):
            t = distribute((self.rect.width/3,self.rect.height),(self.rect.x+self.rect.width*2/3,self.rect.y),(math.ceil(self.col/2),2),(1,self.row),(0,i),pad=((10,10)),resize=True)
            for j in range(self.col):
                self.items[f"Peg-{i}-{j}"] = Pegs(onClick=manager.select_peg,
                                                  get_value=manager.get_colour,
                                                  get_value2=manager.isCurrentRow,
                                                  index=(i,j),
                                                  rect=distribute((self.rect.width*2/3,self.rect.height),self.rect.topleft,(1,1),(self.col,self.row),(j,i),pad=(self.width/self.col/4,self.rect.height/self.row/4),resize=True),
                                                  width = 10
                                                  )
                
                self.items[f"KeyPeg-{i}-{j}"] = KeyPegs(get_value=manager.get_keyPeg,index=(i,j),
                                                        rect=distribute(t[2:],t[:2],(1,1),(math.ceil(self.col/2),2),(j%math.ceil(self.col/2),j//math.ceil(self.col/2)),pad=(0,0),resize=True))
        self.items["Line"] = Display((877,320,20,1560),colour="#936D15",draw=(0,1,0,0))
    def loop(self, screen):
        super().loop(screen)
        for name,item in self.items.items():
            item.loop(screen)
    def checkClick(self,screen):
        for name,item in self.items.items():
            item.checkClick(screen)


class MagicDisplay(Display):
    def __init__(self, get_value, rect=(0, 0, 0, 0), text="", colour="#FFFFFF", textColour="#000000", fontsize=20, hoverColour="#D3D3D3", border_radius=-1, width=0, image=None, draw=(0, 1, 1, 1)):
        super().__init__(rect, text, colour, textColour, fontsize, hoverColour, border_radius, width, image, draw)
        self.get_value = get_value
    def draw_text(self, screen):
        new_text = self.text + str(self.get_value())
        text = self.font.render(new_text,True,self.textColour)
        textRect = text.get_rect()
        textRect.center = self.rect.center
        screen.blit(text,textRect)
class KeyPegs(Display):
    def __init__(self,get_value,index=(0,0), rect=(0, 0, 0, 0), text="", colour="#FFFFFF", textColour="#000000", fontsize=20, hoverColour="#D3D3D3", width=0, image=None, draw=(0, 1, 0, 0)):
        super().__init__(rect, text, colour, textColour, fontsize, hoverColour, int(rect[2]), width, image, draw)
        self.get_value = get_value
        self.index = index
    def loop(self, screen):
        self.colour = self.get_value(self.index)
        super().loop(screen)

class Toggle(Button):
    def __init__(self, onClick,get_value, rect=(0, 0, 0, 0), text="", colour="#FFFFFF", textColour="#000000", fontsize=20, hoverColour="#D3D3D3", border_radius=-1, width=0, disableColour="#E0E0E0", disableTextColour="#9E9E9E", draw=(1,0,0,0)):
        super().__init__(onClick, rect, text, colour, textColour, fontsize, hoverColour, border_radius, width, None, disableColour, disableTextColour, draw)
        self.get_value = get_value
        self.image_On = pygame.image.load_sized_svg(f"images/toggleOn.svg",self.rect.size).convert_alpha()
        self.image_Off = pygame.image.load_sized_svg(f"images/toggleOff.svg",self.rect.size).convert_alpha()
    def loop(self, screen):
        if self.get_value():
            self.image = self.image_On
        else:
            self.image = self.image_Off
        super().loop(screen)
class Code(Display):
    def __init__(self,colours,rect=(180, 580, 1080, 200), text="", colour="#FFFFFF", textColour="#000000", fontsize=20, hoverColour="#D3D3D3", border_radius=-1, width=0, image=None, draw=(0, 1, 1, 1)):
        super().__init__(rect, text, colour, textColour, fontsize, hoverColour, border_radius, width, image, draw)
        self.colours = colours
        self.items = {}
        for i,colour in enumerate(self.colours):
            rect = distribute(self.rect.size,self.rect.topleft,(1,1),(len(self.colours),1),(i,0),(0,0),True)
            self.items[f"Code-{i}"] = Display(
                rect=rect,
                colour=colour[0],
                text=colour[1],
                border_radius=int(rect[2]),
                draw=(0,1,1,0),
                fontsize=100,
                textColour="#FFFFFF"
            )
    def loop(self, screen):
        super().loop(screen)
        for name,item in self.items.items():
            item.loop(screen)
class LeaderboardDisplay(Display):
    def __init__(self, rect=(0, 300, 1440, 1800), text="", colour="#FFFFFF", textColour="#000000", fontsize=20, hoverColour="#D3D3D3", border_radius=-1, width=0, image=None, draw=(0, 1, 0, 0)):
        super().__init__(rect, text, colour, textColour, fontsize, hoverColour, border_radius, width, image, draw)
        self.textBox = Display((220,300,1000,200),text="There are no records",fontsize=100,draw=(0,0,1,0))
        self.records = {}
        for i in range(1,11):
            self.records[f"record{i}"] = None
    def loop(self, screen):
        super().loop(screen)
        if not self.records['record1']:
            self.textBox.loop(screen)
        for name,record in self.records.items():
            if record:
                record.loop(screen)
    def checkClick(self, screen):
        for name,record in self.records.items():
            if record:
                record.checkClick(screen)
class LeaderboardRecord(Display):
    def __init__(self,rank,ts,date,onClick,id,rect=(0, 300, 1440, 180), text="", colour="#FFFFFF", textColour="#000000", fontsize=20, hoverColour="#D3D3D3", border_radius=-1, width=0, image=None, draw=(0, 1, 0, 0)):
        super().__init__(rect, text, colour, textColour, fontsize, hoverColour, border_radius, width, image, draw)
        if rank <= 3:
            image = f"Rank{rank}"
        else:
            image = f"Medal"
        self.rank = Display(
            rect=(0,self.rect.y,180,180),
            image=image,
            draw=(1,0,0,0)
        )
        if not ts:
            time = "Time: --:--"
        else:
            time = f"Time: {(ts//1000)//60}:{(ts//1000)%60:02d}"
        self.time = Display(
            rect = (180,self.rect.y,1080,150),
            text = time,
            fontsize = 100,
            draw = (0,0,1,0)
        )
        date = datetime.fromisoformat(date).strftime("%d/%m/%Y")
        self.date = Display(
            rect = (720,self.rect.y+150,360,30),
            text = date,
            fontsize = 40,
            draw = (0,0,1,0)
        )
        self.delete = Button(
            onClick = lambda:onClick(id),
            rect = (1260,self.rect.y,180,180),
            image = "Delete",
            draw = (1,0,0,0)
        )
        
    def loop(self, screen):
        super().loop(screen)
        self.rank.loop(screen)
        self.time.loop(screen)
        self.date.loop(screen)
        self.delete.loop(screen)
    def checkClick(self, screen):
        self.delete.checkClick(screen)
