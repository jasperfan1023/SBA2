import pygame
import calculations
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
class ContinueButton(MagicButton):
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
            self.images[i] = pygame.image.load_sized_svg(f"images/{i}.svg",(self.rect.width/6,self.rect.height)).convert_alpha()
        self.rects = []
        for i in range(6):
            self.rects.append((
                self.rect.x + self.rect.width*i/6,
                self.rect.y,
                self.rect.width/6,
                self.rect.height/6
            ))
    def draw(self,screen):
        pygame.draw.rect(screen,self.colour,self.rect)
        text = f"{self.value[0]%1000:03d}:{self.value[1]:02d}"
        for i in range(6):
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
    def __init__(self, onClick, get_value, rect=(0, 0, 0, 0), text="", colour="#FFFFFF", textColour="#000000", fontsize=20, hoverColour="#FFFFFF", width=0, image=None, disableColour="#E0E0E0", disableTextColour="#9E9E9E", draw=(0, 1, 1, 1)):
        super().__init__(onClick, get_value, rect, text, colour, textColour, fontsize, hoverColour, rect[2], width, image, disableColour, disableTextColour, draw)
    def loop(self, screen):
        self.colour = self.get_value()
        super().loop(screen)



class Board(Display):
    def __init__(self,onClick,manager,rect=(0,0,0,0), text="", colour="#FFFFFF", textColour="#000000", fontsize=20, hoverColour="#D3D3D3", border_radius=-1, width=0, image=None, draw=(0, 1, 0, 0)):
        super().__init__(rect, text, colour, textColour, fontsize, hoverColour, border_radius, width, image, draw)
        self.onClick = onClick

