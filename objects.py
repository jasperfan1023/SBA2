import pygame
class Object:
    def __init__(self,size,pos,colour=(255,255,255),text=None):
        self.pos = pos
        self.size = size
        self.colour = colour
        self.text = text
    def draw(self,screen):
        pygame.draw.rect(screen,self.colour,pygame.Rect(self.pos,self.size))
    def checkClick(self,screen):
        
