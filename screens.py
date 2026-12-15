import pygame
class Screen(pygame.Surface):
    def __init__(self,size=(720,1080)):
        super().__init__(size,flags=pygame.SRCALPHA)
