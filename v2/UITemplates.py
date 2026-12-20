import pygame
class Display:
    def __init__(self,rect=(0,0,0,0),text="",colour="#FFFFFF",textColour="#000000",hoverColour="#D3D3D3",border_radius=-1,width=0):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.textColour = textColour
        self.colour = colour
        self.hoverColour = hoverColour
        self.border_radius = border_radius
        self.width = width
    def draw_text(self,screen):
        text = self.font.render(self.text,True,self.textcolour)
        textRect = text.get_rect()
        textRect.center = self.rect.center
        screen.blit(text,textRect)
    def draw(self,screen):
        pygame.draw.rect(screen,self.colour,self.rect)
    def draw_hover(self,screen):
        pygame.draw.rect(screen,self.hoverColour,self.rect,width=self.width,border_radius=self.border_radius)
        
class Button(Display):
    def __init__(self,onClick,rect=(0,0,0,0),text="",colour="#FFFFFF",textColour="#000000",hoverColour="#D3D3D3",disableColour="#D3D3D3"):
        super().__init__(rect,text,colour,textColour)
        self.onClick = onClick
        self.disable = False
        self.disableColour = disableColour
    def draw(self,screen):
        if self.disable:
            colour = self.disableColour
        else:
            colour = self.colour
        pygame.draw.rect(screen,colour,self.rect)
    def checkClick(self,screen,mouse_pos):
        if not self.disable and self.rect.collidepoint(mouse_pos):
            self.onClick()


